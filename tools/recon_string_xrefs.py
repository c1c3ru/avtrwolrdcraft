"""Static cross-references of IL2CPP metadata usages (string literals, typeof) in libil2cpp.so.

Lightweight replacement for the Ghidra/Hopper pass that ran out of memory (T034): it decodes only
ADRP + LDR (64-bit, unsigned offset) pairs straight from the instruction words, follows each GOT slot
to its encoded metadata usage and resolves it. No full-binary analysis, a few hundred MB of RAM.

Limits: a register's ADRP page is forgotten only when an LDR overwrites it, so an unrelated write to
the same register between ADRP and LDR is not tracked. A hit is only reported when the slot decodes to
a valid usage, which keeps false positives rare, but this is still static evidence, not execution.
Method bodies end at the next known method start (all *_methods.jsonl), capped at --cap bytes.

uso:
  python3 tools/recon_string_xrefs.py strings --regex '(?i)_st$'
  python3 tools/recon_string_xrefs.py dict 0x223ed50       # (key, typeof) pairs of a static map
"""
from __future__ import annotations

import argparse
import bisect
import json
import re
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import recon_il2cpp as r  # noqa: E402

DEFAULT_DATA = HERE.parent / "out" / "recon" / "il2cpp"
KIND_TYPEINFO, KIND_IL2CPPTYPE, KIND_STRING = 1, 2, 5
# il2cpp_codegen_initialize_runtime_metadata in this build: `ldr x0, slot; bl INIT` only warms the slot up
INIT_METADATA = 0x1B886E8


class Context:
    def __init__(self, elf, meta, rows, cap=0x10000):
        self.elf, self.meta, self.cap = elf, meta, cap
        self.lt, _ = struct.unpack_from("<II", meta.data, 8)
        self.so, _ = struct.unpack_from("<II", meta.data, 16)
        self.names = {}
        for x in rows:
            self.names.setdefault(int(x["vaddr"], 16), x["declaring_type"] + "." + x["name"])
        self.starts = sorted(self.names)
        table = meta.tables["types"]
        self.type_names = {}
        for idx, typ in enumerate(meta.types):
            byval = struct.unpack_from("<I", meta.data, table["offset"] + idx * 88 + 8)[0]
            self.type_names.setdefault(byval, (typ["namespace"] + "." if typ["namespace"] else "") + typ["name"])
        self._slot_cache = {}
        self._index = None

    @classmethod
    def load(cls, data: Path = DEFAULT_DATA, cap=0x10000):
        meta = r.Metadata((data / "global-metadata.dat").read_bytes())
        elf = r.Elf((data / "libil2cpp.so").read_bytes())
        rows = []
        for path in sorted(data.glob("*_methods.jsonl")):
            if path.name == "metadata_methods.jsonl":
                continue
            rows += [x for x in map(json.loads, path.open()) if x.get("vaddr")]
        return cls(elf, meta, rows, cap)

    # --- usage decoding -------------------------------------------------------------------------
    def decode_slot(self, got):
        if got in self._slot_cache:
            return self._slot_cache[got]
        value = None
        try:
            enc = struct.unpack_from("<Q", self.elf.data, self.elf.offset(self.elf.pointer(got), 8))[0]
            kind, idx = enc >> 29, (enc & 0x1FFFFFFF) >> 1
            if enc & 1 and kind in (KIND_TYPEINFO, KIND_IL2CPPTYPE) and idx in self.type_names:
                value = ("type", self.type_names[idx])
            elif enc & 1 and kind == KIND_STRING:
                ln, di = struct.unpack_from("<II", self.meta.data, self.lt + idx * 8)
                value = ("string", self.meta.data[self.so + di:self.so + di + ln].decode("utf-8", "replace"))
        except Exception:
            value = None
        self._slot_cache[got] = value
        return value

    def body(self, va):
        i = bisect.bisect_right(self.starts, va)
        end = min(self.starts[i] if i < len(self.starts) else va + self.cap, va + self.cap)
        return self.elf.data[self.elf.offset(va, end - va):][: end - va]

    def slot_loads(self, va, skip_init=True):
        """Yield (pc, got) for every ADRP+LDR GOT load in the body starting at va, in order.

        With skip_init, loads into x0 directly followed by `bl INIT_METADATA` (lazy metadata warm-up,
        not a use of the value) are left out.
        """
        code = self.body(va)
        pages = {}
        for off in range(0, len(code) - 3, 4):
            ins = struct.unpack_from("<I", code, off)[0]
            pc = va + off
            if ins & 0x9F000000 == 0x90000000:  # ADRP
                imm = (((ins >> 5) & 0x7FFFF) << 2) | ((ins >> 29) & 3)
                if imm & (1 << 20):
                    imm -= 1 << 21
                pages[ins & 31] = (pc & ~0xFFF) + (imm << 12)
            elif ins & 0xFFC00000 == 0xF9400000:  # LDR Xt, [Xn, #imm]
                rt, rn = ins & 31, (ins >> 5) & 31
                if rn in pages and not (skip_init and rt == 0 and self._calls(code, off + 4, va) == INIT_METADATA):
                    yield pc, pages[rn] + ((ins >> 10) & 0xFFF) * 8
                pages.pop(rt, None)

    @staticmethod
    def _calls(code, off, va):
        if off + 4 > len(code):
            return None
        ins = struct.unpack_from("<I", code, off)[0]
        if ins & 0xFC000000 != 0x94000000:  # BL
            return None
        imm = ins & 0x3FFFFFF
        if imm & (1 << 25):
            imm -= 1 << 26
        return va + off + imm * 4

    # --- queries ---------------------------------------------------------------------------------
    def owner(self, pc):
        """Start of the method whose body (as bounded by body()) contains pc, or None."""
        i = bisect.bisect_right(self.starts, pc) - 1
        if i < 0 or pc >= self.starts[i] + self.cap:
            return None
        return self.starts[i]

    def index(self):
        """{got: [(method, pc)]} for every decodable usage load across all known methods.

        Vectorized (numpy) version of slot_loads() over the whole executable segment, one register at
        a time to keep memory low; test_vectorized_index_matches_sequential_walk checks they agree.
        """
        if self._index is not None:
            return self._index
        import numpy as np
        seg = next(p for p in self.elf.loads if p["flags"] & 1 and p["vaddr"] <= self.starts[0] < p["vaddr"] + p["file_size"])
        base = seg["vaddr"]
        n = seg["file_size"] // 4
        w = np.frombuffer(bytes(self.elf.data[seg["file_offset"]:seg["file_offset"] + n * 4]), dtype="<u4").astype(np.int64)
        pos = np.arange(n, dtype=np.int64)
        pcs = base + pos * 4
        starts = np.asarray(self.starts, dtype=np.int64)
        owner = np.searchsorted(starts, pcs, side="right") - 1
        inside = (owner >= 0) & (pcs < starts[np.clip(owner, 0, None)] + self.cap)
        owner = np.where(inside, owner, -1)
        is_adrp = (w & 0x9F000000) == 0x90000000
        imm = (((w >> 5) & 0x7FFFF) << 2) | ((w >> 29) & 3)
        imm = np.where(imm & (1 << 20), imm - (1 << 21), imm)
        page = (pcs & ~0xFFF) + (imm << 12)
        is_ldr = (w & 0xFFC00000) == 0xF9400000
        rt, rn = w & 31, (w >> 5) & 31
        off = ((w >> 10) & 0xFFF) * 8
        nxt = np.empty_like(w)
        nxt[:-1], nxt[-1] = w[1:], 0
        bl_imm = nxt & 0x3FFFFFF
        bl_imm = np.where(bl_imm & (1 << 25), bl_imm - (1 << 26), bl_imm)
        warm = (rt == 0) & ((nxt & 0xFC000000) == 0x94000000) & (pcs + 4 + bl_imm * 4 == INIT_METADATA)
        found_pc, found_got = [], []
        for reg in range(31):
            last_adrp = np.maximum.accumulate(np.where(is_adrp & ((w & 31) == reg), pos, -1))
            kill = np.maximum.accumulate(np.where(is_ldr & (rt == reg), pos, -1))
            kill_before = np.empty_like(kill)
            kill_before[0], kill_before[1:] = -1, kill[:-1]
            sel = is_ldr & (rn == reg) & ~warm & (owner >= 0)
            i = np.nonzero(sel)[0]
            j = last_adrp[i]
            ok = (j >= 0) & (kill_before[i] < j)
            i, j = i[ok], j[ok]
            same = owner[j] == owner[i]
            i, j = i[same], j[same]
            found_pc.append(pcs[i])
            found_got.append(page[j] + off[i])
        found_pc = np.concatenate(found_pc)
        found_got = np.concatenate(found_got)
        idx = {}
        for pc, got in zip(found_pc.tolist(), found_got.tolist()):
            if self.decode_slot(got):
                idx.setdefault(got, []).append((self.names[self.owner(pc)], pc))
        for hits in idx.values():
            hits.sort(key=lambda h: h[1])
        self._index = idx
        return idx

    def callers(self, target):
        """Direct B/BL sites (inside known method bodies) whose destination is target."""
        import numpy as np
        if not hasattr(self, "_branches"):
            seg = next(p for p in self.elf.loads if p["flags"] & 1 and p["vaddr"] <= self.starts[0] < p["vaddr"] + p["file_size"])
            n = seg["file_size"] // 4
            w = np.frombuffer(bytes(self.elf.data[seg["file_offset"]:seg["file_offset"] + n * 4]), dtype="<u4").astype(np.int64)
            pcs = seg["vaddr"] + np.arange(n, dtype=np.int64) * 4
            br = ((w & 0xFC000000) == 0x94000000) | ((w & 0xFC000000) == 0x14000000)
            imm = w & 0x3FFFFFF
            imm = np.where(imm & (1 << 25), imm - (1 << 26), imm)
            i = np.nonzero(br)[0]
            self._branches = (pcs[i], pcs[i] + imm[i] * 4, (w[i] & 0xFC000000) == 0x94000000)
        pcs, dests, is_bl = self._branches
        out = []
        for k in np.nonzero(dests == target)[0].tolist():
            pc = int(pcs[k])
            start = self.owner(pc)
            if start is not None and start != target:
                out.append({"method": self.names[start], "pc": hex(pc), "kind": "bl" if is_bl[k] else "b"})
        return out

    def string_slots(self, predicate):
        out = {}
        for got in self.index():
            v = self.decode_slot(got)
            if v and v[0] == "string" and predicate(v[1]):
                out[got] = v[1]
        return out

    def xrefs(self, slots):
        hits = []
        for got, literal in slots.items():
            for method, pc in self.index().get(got, []):
                hits.append({"literal": literal, "method": method, "pc": hex(pc), "slot": hex(got)})
        return sorted(hits, key=lambda h: (h["literal"], h["method"], h["pc"]))

    def dictionary_pairs(self, va):
        """(key, typeof name) for a static map built as `typeof(T)` -> GetTypeFromHandle -> Add(key, type).

        Each string key is paired with the last type usage loaded after the previous key.
        """
        pairs, last_type = [], None
        for _, got in self.slot_loads(va):
            v = self.decode_slot(got)
            if not v:
                continue
            if v[0] == "type":
                last_type = v[1]
            else:
                pairs.append((v[1], last_type))
                last_type = None
        return pairs


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", type=Path, default=DEFAULT_DATA)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("strings")
    s.add_argument("--regex", required=True)
    d = sub.add_parser("dict")
    d.add_argument("vaddr")
    c = sub.add_parser("callers")
    c.add_argument("vaddr")
    a = ap.parse_args(argv)
    ctx = Context.load(a.data)
    if a.cmd == "strings":
        rx = re.compile(a.regex)
        out = ctx.xrefs(ctx.string_slots(lambda t: bool(rx.search(t))))
    elif a.cmd == "callers":
        out = ctx.callers(int(a.vaddr, 16))
    else:
        out = [{"key": k, "type": t} for k, t in ctx.dictionary_pairs(int(a.vaddr, 16))]
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == "__main__":
    main()
