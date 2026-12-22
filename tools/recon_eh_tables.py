"""Exception tables of an AArch64 ELF function, from the bytes (#187).

Reads `.eh_frame_hdr` -> FDE -> LSDA (`.gcc_except_table`) for one function
and returns its call-site table: each protected range, its landing pad and the
action chain (catch clauses by C++ typeinfo name, cleanup). Typeinfo pointers
are resolved through the R_AARCH64_RELATIVE relocations of `.rela.dyn`.

This is the data the C++ unwinder uses at run time to send an exception thrown
inside a range to its landing pad. IL2CPP wraps every managed exception in
`Il2CppExceptionWrapper`, so a catch of that type is how managed `catch` and
`finally` blocks are reached.
"""
import struct

import numpy as np

R_AARCH64_RELATIVE = 1027
DW_EH_PE_OMIT = 0xFF
SIZES = {0x00: 8, 0x02: 2, 0x03: 4, 0x04: 8, 0x0A: 2, 0x0B: 4, 0x0C: 8}


class EhReader:
    def __init__(self, binary):
        self.b = binary
        self._relative = None

    # ------------------------------------------------------------ primitives
    def u8(self, a):
        return self.b.read(a, 1)[0]

    def uleb(self, a):
        r = s = 0
        while True:
            x = self.u8(a)
            a += 1
            r |= (x & 0x7F) << s
            s += 7
            if not x & 0x80:
                return r, a

    def sleb(self, a):
        r = s = 0
        while True:
            x = self.u8(a)
            a += 1
            r |= (x & 0x7F) << s
            s += 7
            if not x & 0x80:
                return (r - (1 << s) if x & 0x40 else r), a

    def encoded(self, enc, a):
        """Value of a DW_EH_PE-encoded field at `a` (indirection not applied)."""
        if enc == DW_EH_PE_OMIT:
            return None, a
        fmt, app = enc & 0x0F, enc & 0x70
        if fmt == 0x01:
            v, nxt = self.uleb(a)
        elif fmt == 0x09:
            v, nxt = self.sleb(a)
        elif fmt in SIZES:
            n = SIZES[fmt]
            code = {2: "H", 4: "I", 8: "Q"}[n]
            v = struct.unpack("<" + (code.lower() if fmt & 0x08 else code), self.b.read(a, n))[0]
            nxt = a + n
        else:
            raise ValueError(f"encoding {enc:#x}")
        if app == 0x10:
            if v:  # as libgcc: a zero value stays zero (null type entry)
                v = (v + a) & 0xFFFFFFFFFFFFFFFF
        elif app != 0x00:
            raise ValueError(f"application {enc:#x}")
        return v, nxt

    def cstr(self, a, limit=256):
        out = bytearray()
        while len(out) < limit and self.u8(a):
            out.append(self.u8(a))
            a += 1
        return out.decode(errors="replace")

    # ------------------------------------------------------------ relocations
    def relative(self):
        if self._relative is None:
            lo, hi = self.b.sections[".rela.dyn"]
            raw = self.b.read(lo, (hi - lo) // 24 * 24)
            arr = np.frombuffer(raw, dtype="<u8").reshape(-1, 3)
            mask = (arr[:, 1] & 0xFFFFFFFF) == R_AARCH64_RELATIVE
            self._relative = dict(zip(arr[mask, 0].tolist(), arr[mask, 2].tolist()))
        return self._relative

    def pointer(self, a):
        """The 8-byte pointer stored at `a` after RELATIVE relocation, else None."""
        return self.relative().get(a)

    def typeinfo_name(self, ti):
        """Mangled name of a std::type_info at `ti` (its second word)."""
        if ti == 0:
            return "..."  # catch (...)
        name = self.pointer(ti + 8)
        return self.cstr(name) if name else None

    # ------------------------------------------------------------ tables
    def fde_for(self, va):
        lo, _ = self.b.sections[".eh_frame_hdr"]
        _, eh_ptr_enc, count_enc, table_enc = self.b.read(lo, 4)
        if table_enc != 0x3B:
            raise ValueError(f"table encoding {table_enc:#x}")
        _, a = self.encoded(eh_ptr_enc, lo + 4)
        count, a = self.encoded(count_enc, a)
        left, right = 0, count - 1
        while left < right:
            mid = (left + right + 1) // 2
            if struct.unpack("<i", self.b.read(a + mid * 8, 4))[0] + lo <= va:
                left = mid
            else:
                right = mid - 1
        pc = struct.unpack("<i", self.b.read(a + left * 8, 4))[0] + lo
        fde = struct.unpack("<i", self.b.read(a + left * 8 + 4, 4))[0] + lo
        return pc, fde

    def cie(self, a):
        p = a + 8
        version = self.u8(p)
        p += 1
        aug = self.cstr(p)
        p += len(aug) + 1
        _, p = self.uleb(p)
        _, p = self.sleb(p)
        p = p + 1 if version == 1 else self.uleb(p)[1]
        info = {"augmentation": aug, "lsda_enc": DW_EH_PE_OMIT, "fde_enc": 0}
        if aug.startswith("z"):
            _, p = self.uleb(p)
            for c in aug[1:]:
                if c == "P":
                    enc = self.u8(p)
                    _, p = self.encoded(enc & 0x7F, p + 1)
                elif c == "L":
                    info["lsda_enc"] = self.u8(p)
                    p += 1
                elif c == "R":
                    info["fde_enc"] = self.u8(p)
                    p += 1
        return info

    def function(self, va):
        """(start, end, lsda) of the FDE covering `va`, or None."""
        pc, fde = self.fde_for(va)
        p = fde + 4
        cie = self.cie(p - struct.unpack("<I", self.b.read(p, 4))[0])
        start, p = self.encoded(cie["fde_enc"], p + 4)
        length, p = self.encoded(cie["fde_enc"] & 0x0F, p)
        if not start <= va < start + length:
            return None
        lsda = None
        if cie["augmentation"].startswith("z"):
            _, p = self.uleb(p)
            if "L" in cie["augmentation"]:
                lsda, _ = self.encoded(cie["lsda_enc"], p)
        return start, start + length, lsda

    def call_sites(self, va):
        """The call-site table of the function at `va`: list of dicts with
        start, end, landing_pad (None = not protected) and actions."""
        fn = self.function(va)
        if fn is None or fn[2] is None:
            return fn, []
        start, _, lsda = fn
        p = lsda
        lp_enc = self.u8(p)
        p += 1
        lp_start = start
        if lp_enc != DW_EH_PE_OMIT:
            lp_start, p = self.encoded(lp_enc, p)
        tt_enc = self.u8(p)
        p += 1
        tt_base = None
        if tt_enc != DW_EH_PE_OMIT:
            off, p = self.uleb(p)
            tt_base = p + off
        cs_enc = self.u8(p)
        cs_len, p = self.uleb(p + 1)
        end, actions = p + cs_len, p + cs_len
        out = []
        while p < end:
            s, p = self.encoded(cs_enc, p)
            n, p = self.encoded(cs_enc, p)
            lp, p = self.encoded(cs_enc, p)
            act, p = self.uleb(p)
            out.append({"start": start + s, "end": start + s + n,
                        "landing_pad": lp_start + lp if lp else None,
                        "actions": self.actions(actions, act, tt_enc, tt_base) if lp else []})
        return fn, out

    def actions(self, table, act, tt_enc, tt_base):
        if act == 0:
            return [{"kind": "cleanup", "filter": 0}]
        out, p = [], table + act - 1
        size = SIZES[tt_enc & 0x0F]
        while True:
            f, nxt_field = self.sleb(p)
            nxt, _ = self.sleb(nxt_field)
            if f > 0:
                ea = tt_base - f * size
                ti, _ = self.encoded(tt_enc & 0x7F, ea)
                if tt_enc & 0x80 and ti:
                    ti = self.pointer(ti)
                out.append({"kind": "catch", "filter": f, "type": self.typeinfo_name(ti) if ti is not None else None})
            elif f == 0:
                out.append({"kind": "cleanup", "filter": 0})
            else:
                out.append({"kind": "exception_spec", "filter": f})
            if nxt == 0:
                return out
            p = nxt_field + nxt


def managed_selector(actions):
    """Selector (w1) the personality hands the landing pad for a managed
    exception: the filter of the first catch of Il2CppExceptionWrapper or
    catch(...), else 0 (cleanup)."""
    for a in actions:
        if a["kind"] == "catch" and a["type"] in ("22Il2CppExceptionWrapper", "P22Il2CppExceptionWrapper", "..."):
            return a["filter"]
    return 0


def section_offsets(binary):
    """name -> (file offset, size) from the section headers."""
    d = binary.data
    shoff = struct.unpack_from("<Q", d, 0x28)[0]
    shentsize, shnum, shstrndx = struct.unpack_from("<HHH", d, 0x3A)
    secs = [struct.unpack_from("<IIQQQQIIQQ", d, shoff + k * shentsize) for k in range(shnum)]
    names = secs[shstrndx][4]
    return {d[names + s[0]:d.index(b"\0", names + s[0])].decode(): (s[4], s[5]) for s in secs}


def plt_names(binary):
    """PLT stub address -> imported symbol name (from .rela.plt JUMP_SLOTs and
    the `adrp x16; ldr x17, [x16, #off]` pair of each stub)."""
    from capstone import CS_ARCH_ARM64, CS_MODE_ARM, Cs

    d, secs = binary.data, section_offsets(binary)
    sym_off, _ = secs[".dynsym"]
    str_off, _ = secs[".dynstr"]
    rel_off, rel_size = secs[".rela.plt"]
    slot = {}
    for k in range(rel_size // 24):
        r_off, info, _ = struct.unpack_from("<QQq", d, rel_off + 24 * k)
        name_idx = struct.unpack_from("<I", d, sym_off + 24 * (info >> 32))[0]
        slot[r_off] = d[str_off + name_idx:d.index(b"\0", str_off + name_idx)].decode()
    lo, hi = binary.sections[".plt"]
    md = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
    md.detail = True
    insns = list(md.disasm(binary.read(lo, hi - lo), lo))
    out = {}
    for a, c in zip(insns, insns[1:]):
        if a.mnemonic == "adrp" and c.mnemonic == "ldr" and c.operands[1].type == 3:  # ARM64_OP_MEM
            got = a.operands[1].imm + c.operands[1].mem.disp
            if got in slot:
                out[a.address] = slot[got]
    return out
