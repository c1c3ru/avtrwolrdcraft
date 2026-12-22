#!/usr/bin/env python3
"""Per-state path summary of a T026 MoveNext, from the bytes (#187).

For one state machine, this runs a small symbolic walk of the MoveNext window
(AArch64, via capstone) once for each concrete starting value of `<>1__state`.
It follows only what the bytes decide: branches on the state value, on
constants and on jump tables in .rodata are resolved; every other condition
forks both ways and is recorded as an open condition. Each path ends at RET, at
a tail call, at an unresolved indirect branch, when it leaves the window, or at
the step/visit bounds, and records:

- the state stored back (`<>1__state`), or "unchanged";
- the value returned in w0 (true = yielded/suspended, false = finished);
- writes to `<>2__current` (enumerators);
- the calls on the path, by name where the method index names them.

Field offsets come from the versioned T023 dictionary. Exception edges are not
modeled (landing pads are only reached through calls). This is evidence of the
measured cut, not a certified lifecycle.
"""
import collections
import json
import struct

from capstone import Cs, CS_ARCH_ARM64, CS_MODE_ARM
from capstone import arm64_const as A

DICTIONARY = "out/recon/tasks/T023/FIELD_OFFSETS/dictionary/field_offsets.jsonl"
MAX_STEPS = 4000
MAX_PATHS = 256
MAX_VISITS = 3
MASK64 = (1 << 64) - 1

THIS = ("this", 0)
STATE = ("S",)


def unknown(tag="?"):
    return ("unk", tag)


def is_const(v):
    return isinstance(v, int)


def as_w(v):
    """32-bit view of a value, sign-extended (state is an int32)."""
    if not is_const(v):
        return v
    v &= 0xFFFFFFFF
    return v - (1 << 32) if v & 0x80000000 else v


def field_offsets(root, types):
    want = set(types)
    out = collections.defaultdict(dict)
    with open(root / DICTIONARY, encoding="utf-8") as f:
        for line in f:
            if not any(t in line for t in want):
                continue
            r = json.loads(line)
            if r["type"] in want:
                out[r["type"]][r["field"]] = (int(r["offset_hex"], 16), r["type_kind"])
    return out


class Machine:
    def __init__(self, binary, index, start, stop, state_off, current_off, eh_sites=None, max_paths=None,
                 plt=None, eh_once="path", merge_loops=False, switches=False):
        """switches: a BR whose index is not a constant but that matches the
        compiler's bounded switch (`cmp wI, #N; b.hi`, table in .rodata read by
        `ldrb/ldrh`, `adr` base, `add base, base, wN, lsl #k`) forks to every
        distinct target of entries 0..N, one open condition; and on the side
        of a CBZ/CBNZ where the tested register is zero, the walk keeps that
        register as 0.

        eh_sites: optional call-site table (recon_eh_tables): a call inside a
        protected range also forks to its landing pad, as the unwinder would
        for a managed exception, with x1 = the selector of that range."""
        self.binary, self.index = binary, index
        self.eh_sites = [s for s in (eh_sites or []) if s["landing_pad"]]
        self.max_paths = max_paths or MAX_PATHS
        # "path": an exception edge to a landing pad is taken once per path;
        # "run": once per landing pad in each run (one starting state), which
        # keeps loops with protected calls from multiplying the paths.
        self.eh_once = eh_once
        self.eh_taken_run = set()
        self.plt = plt or {}  # PLT stub -> imported symbol, to name `import:` calls
        self.start, self.stop = start, stop
        self.state_off, self.current_off = state_off, current_off
        md = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
        md.detail = True
        self.insns = {i.address: i for i in md.disasm(binary.read(start, stop - start), start)}
        self.seen = set()  # every address any walked path executed
        # merge_loops: at a branch target (a join point or a loop head), a path
        # in exactly the configuration of a path already walked from there
        # (visit count, state, last state and current writes, landing pads
        # taken, registers, stack slots and flags) would only repeat that
        # path's continuation; it stops there and is counted as merged instead
        # of reported. Outcomes keep their classes; path counts and the calls
        # made before the join only count the first path.
        self.merge_loops = merge_loops
        self.switches = switches
        self.merge_seen = set()
        self.merged = 0
        self.join_points = self.branch_targets() if merge_loops else set()

    def branch_targets(self):
        """Addresses inside the window that a direct branch can reach."""
        out = set()
        for i in self.insns.values():
            if i.mnemonic in ("b", "cbz", "cbnz", "tbz", "tbnz") or i.mnemonic.startswith("b."):
                for op in i.operands:
                    if op.type == A.ARM64_OP_IMM and self.start <= op.imm < self.stop and op.imm % 4 == 0 \
                            and op.imm in self.insns:
                        out.add(op.imm)
        return out

    def switch_table(self, br_pc):
        """(index register, [(entry, target)]) of the bounded switch ending at
        the BR at `br_pc`, or None when the bytes do not show that pattern."""
        add, load = self.insns.get(br_pc - 4), self.insns.get(br_pc - 8)
        br = self.insns.get(br_pc)
        if add is None or load is None or br is None or add.mnemonic != "add" or load.mnemonic not in ("ldrb", "ldrh"):
            return None
        target_reg = br.operands[0].reg
        aops, lops = add.operands, load.operands
        if len(aops) != 3 or aops[0].reg != target_reg or aops[1].reg != target_reg or aops[2].type != A.ARM64_OP_REG:
            return None
        shift = aops[2].shift.value if aops[2].shift.type else 0
        if self.reg_index(lops[0].reg) != self.reg_index(aops[2].reg) or lops[1].type != A.ARM64_OP_MEM or not lops[1].mem.index:
            return None
        table_reg, index_reg = lops[1].mem.base, lops[1].mem.index
        width = 1 if load.mnemonic == "ldrb" else 2
        base = table = page = bound = None
        pc = br_pc - 12
        while pc >= max(self.start, br_pc - 4 * 16) and None in (base, table, bound):
            i = self.insns.get(pc)
            pc -= 4
            if i is None:
                continue
            ops = i.operands
            if i.mnemonic == "adr" and ops[0].reg == target_reg and base is None:
                base = ops[1].imm
            elif i.mnemonic == "add" and len(ops) == 3 and ops[0].reg == table_reg and ops[1].reg == table_reg \
                    and ops[2].type == A.ARM64_OP_IMM and table is None:
                table = ops[2].imm
            elif i.mnemonic == "adrp" and ops[0].reg == table_reg and table is not None and page is None:
                page = ops[1].imm
            elif i.mnemonic == "cmp" and ops[1].type == A.ARM64_OP_IMM and bound is None \
                    and self.reg_index(ops[0].reg) == self.reg_index(index_reg):
                nxt = self.insns.get(i.address + 4)
                if nxt is not None and nxt.mnemonic == "b.hi":
                    bound = ops[1].imm
        if None in (base, table, page, bound):
            return None
        addr = page + table
        raw = self.binary.read(addr, width * (bound + 1))
        values = struct.unpack(f"<{bound + 1}{'B' if width == 1 else 'H'}", raw)
        return index_reg, [(k, base + (v << shift)) for k, v in enumerate(values)], addr

    # ------------------------------------------------------------ registers
    @staticmethod
    def reg_index(reg):
        if A.ARM64_REG_X0 <= reg <= A.ARM64_REG_X28:
            return reg - A.ARM64_REG_X0
        if A.ARM64_REG_W0 <= reg <= A.ARM64_REG_W30:
            return reg - A.ARM64_REG_W0
        if reg in (A.ARM64_REG_X29, A.ARM64_REG_FP):
            return 29
        if reg in (A.ARM64_REG_X30, A.ARM64_REG_LR):
            return 30
        if reg in (A.ARM64_REG_XZR, A.ARM64_REG_WZR):
            return "zr"
        if reg in (A.ARM64_REG_SP, A.ARM64_REG_WSP):
            return "sp"
        return None

    def get(self, regs, reg):
        k = self.reg_index(reg)
        if k == "zr":
            return 0
        if k is None:
            return unknown()
        return regs.get(k, unknown(f"r{k}"))

    def put(self, regs, reg, value):
        k = self.reg_index(reg)
        if k not in (None, "zr"):
            regs[k] = value

    def label(self, target):
        section = self.binary.section_of(target)
        kind = {".text": "native", ".plt": "import", "il2cpp": "managed"}.get(section, section or "?")
        if kind == "import" and target in self.plt:
            return f"import:{self.plt[target]}"
        return f"{kind}:{target:#x}"

    # ------------------------------------------------------------ memory
    def read_mem(self, addr, size, signed=False):
        try:
            raw = self.binary.read(addr, size)
        except ValueError:
            return unknown("mem")
        fmt = {1: "b", 2: "h", 4: "i", 8: "q"}[size]
        return struct.unpack("<" + (fmt if signed else fmt.upper()), raw)[0]

    @staticmethod
    def this_offset(v):
        return v[1] if isinstance(v, tuple) and v[0] == "this" else None

    @staticmethod
    def sp_offset(v):
        return v[1] if isinstance(v, tuple) and v[0] == "sp" else None

    @staticmethod
    def post_index_imm(i):
        """Immediate of a post-indexed access (`[base], #imm`), else None."""
        ops = i.operands
        if i.writeback and ops and ops[-1].type == A.ARM64_OP_IMM and any(o.type == A.ARM64_OP_MEM for o in ops):
            return ops[-1].imm
        return None

    # ------------------------------------------------------------ walk
    def run(self, initial_state):
        paths = []
        self.eh_taken_run = set()
        self.merge_seen = set()
        self.merged = 0
        stack = [{"pc": self.start, "regs": {0: THIS, "sp": ("sp", 0)}, "state": initial_state, "writes": [],
                  "current": [], "calls": [], "conds": 0, "flags": None, "visits": collections.Counter(),
                  "steps": 0, "frame": {}, "eh_taken": [], "exceptions": []}]
        while stack and len(paths) < self.max_paths:
            p = stack.pop()
            end = self.step_path(p, stack)
            if end["end"] == "merged":
                self.merged += 1
                continue
            paths.append(end)
        truncated = bool(stack)
        return paths, truncated

    def finish(self, p, kind, ret=None):
        return {"end": kind, "state_after": p["writes"][-1] if p["writes"] else "unchanged",
                "returns": ret, "current_writes": p["current"], "calls": p["calls"],
                "open_conditions": p["conds"], "exceptions": p["exceptions"]}

    def fork(self, p, stack, taken_pc, fall_pc):
        other = {**p, "regs": dict(p["regs"]), "frame": dict(p["frame"]), "writes": list(p["writes"]),
                 "eh_taken": list(p["eh_taken"]), "exceptions": list(p["exceptions"]),
                 "current": list(p["current"]),
                 "calls": list(p["calls"]), "visits": collections.Counter(p["visits"]), "conds": p["conds"] + 1}
        other["pc"] = taken_pc
        stack.append(other)
        p["conds"] += 1
        p["pc"] = fall_pc

    def exception_edge(self, p, stack, pc):
        """Fork to the landing pad of the protected range holding the call at
        `pc` (once per landing pad per path): the callee may throw."""
        if not self.eh_sites:
            return
        for site in self.eh_sites:
            if site["start"] <= pc < site["end"]:
                break
        else:
            return
        lp = site["landing_pad"]
        if lp in p["eh_taken"] or (self.eh_once == "run" and lp in self.eh_taken_run):
            return
        p["eh_taken"].append(lp)
        self.eh_taken_run.add(lp)
        other = {**p, "regs": {k: v for k, v in p["regs"].items() if k == "sp" or not isinstance(k, int) or k >= 19},
                 "frame": dict(p["frame"]), "writes": list(p["writes"]), "current": list(p["current"]),
                 "calls": list(p["calls"]), "visits": collections.Counter(p["visits"]), "conds": p["conds"] + 1,
                 "eh_taken": list(p["eh_taken"]), "exceptions": p["exceptions"] + [[hex(pc), hex(lp)]],
                 "flags": None, "pc": lp}
        other["regs"][0] = unknown("exception")
        other["regs"][1] = site["selector"]
        stack.append(other)

    def cond_value(self, cc, flags):
        if flags is None:
            return None
        op, a, b = flags
        a, b = as_w(a), as_w(b)
        if not (is_const(a) and is_const(b)):
            return None
        if op == "tst":
            z = (a & b) == 0
            return {A.ARM64_CC_EQ: z, A.ARM64_CC_NE: not z}.get(cc)
        signed = {A.ARM64_CC_EQ: a == b, A.ARM64_CC_NE: a != b, A.ARM64_CC_LT: a < b, A.ARM64_CC_LE: a <= b,
                  A.ARM64_CC_GT: a > b, A.ARM64_CC_GE: a >= b}
        if cc in signed:
            return signed[cc]
        ua, ub = a & 0xFFFFFFFF, b & 0xFFFFFFFF
        return {A.ARM64_CC_HI: ua > ub, A.ARM64_CC_LS: ua <= ub, A.ARM64_CC_HS: ua >= ub,
                A.ARM64_CC_LO: ua < ub}.get(cc)

    def step_path(self, p, stack):
        while True:
            pc = p["pc"]
            if not self.start <= pc < self.stop or pc not in self.insns:
                prev = self.insns.get(pc - 4)
                return self.finish(p, "noreturn_call" if prev is not None and prev.mnemonic == "bl"
                                   else "leaves_window")
            p["visits"][pc] += 1
            p["steps"] += 1
            self.seen.add(pc)
            if p["visits"][pc] > MAX_VISITS or p["steps"] > MAX_STEPS:
                return self.finish(p, "loop_bound")
            if self.merge_loops and pc in self.join_points:
                key = (pc, p["visits"][pc], repr(p["state"]), repr(p["writes"][-1:]), repr(p["current"][-1:]),
                       tuple(p["eh_taken"]), repr(sorted(p["regs"].items(), key=lambda kv: str(kv[0]))),
                       repr(sorted(p["frame"].items())), repr(p["flags"]))
                if key in self.merge_seen:
                    return self.finish(p, "merged")
                self.merge_seen.add(key)
            i = self.insns[pc]
            m, ops, regs = i.mnemonic, i.operands, p["regs"]
            nxt = pc + 4
            if m == "ret":
                return self.finish(p, "ret", as_w(regs.get(0, unknown())) if is_const(regs.get(0)) else
                                   ("unknown" if not is_const(regs.get(0)) else regs.get(0)))
            if m in ("bl", "blr"):
                self.exception_edge(p, stack, pc)
            if m in ("bl",):
                target = ops[0].imm
                names = self.index.names(target)
                p["calls"].append(names[0].split("|", 1)[1] if names else self.label(target))
                ret = ("ret", names[0] if names else hex(target))
                for k in range(19):
                    regs.pop(k, None)
                regs[0] = ret
                p["flags"] = None
                p["pc"] = nxt
                continue
            if m == "blr":
                p["calls"].append("BLR (indirect)")
                for k in range(19):
                    regs.pop(k, None)
                regs[0] = unknown("blr")
                p["flags"] = None
                p["pc"] = nxt
                continue
            if m == "b":
                target = ops[0].imm
                if self.start <= target < self.stop:
                    p["pc"] = target
                    continue
                names = self.index.names(target)
                p["calls"].append("tail:" + (names[0].split("|", 1)[1] if names else self.label(target)))
                return self.finish(p, "tail_call")
            if m.startswith("b.") or (m == "b" and i.cc):
                taken = self.cond_value(i.cc, p["flags"])
                target = ops[0].imm
                if taken is None:
                    self.fork(p, stack, target, nxt)
                else:
                    p["pc"] = target if taken else nxt
                continue
            if m in ("cbz", "cbnz"):
                v = self.get(regs, ops[0].reg)
                target = ops[1].imm
                if is_const(v):
                    zero = (as_w(v) if ops[0].reg >= A.ARM64_REG_W0 and ops[0].reg <= A.ARM64_REG_W30 else v) == 0
                    p["pc"] = target if (zero == (m == "cbz")) else nxt
                elif v == THIS:
                    p["pc"] = nxt if m == "cbz" else target  # `this` is never null inside MoveNext
                else:
                    self.fork(p, stack, target, nxt)
                    if self.switches:  # the side where the register tested zero knows it is zero
                        zero_side = stack[-1] if m == "cbz" else p
                        self.put(zero_side["regs"], ops[0].reg, 0)
                continue
            if m in ("tbz", "tbnz"):
                v = self.get(regs, ops[0].reg)
                bit, target = ops[1].imm, ops[2].imm
                if is_const(v):
                    set_ = bool((v >> bit) & 1)
                    p["pc"] = target if (set_ == (m == "tbnz")) else nxt
                else:
                    self.fork(p, stack, target, nxt)
                continue
            if m == "br":
                v = self.get(regs, ops[0].reg)
                if is_const(v) and self.start <= v < self.stop:
                    p["pc"] = v
                    continue
                table = self.switch_table(pc) if self.switches else None
                if table is not None:
                    targets = sorted({t for _, t in table[1]})
                    p["switches"] = p.get("switches", 0) + 1
                    for t in targets[1:]:
                        other = {**p, "regs": dict(p["regs"]), "frame": dict(p["frame"]), "writes": list(p["writes"]),
                                 "eh_taken": list(p["eh_taken"]), "exceptions": list(p["exceptions"]),
                                 "current": list(p["current"]), "calls": list(p["calls"]),
                                 "visits": collections.Counter(p["visits"]), "conds": p["conds"] + 1, "pc": t}
                        stack.append(other)
                    p["conds"] += 1
                    p["pc"] = targets[0]
                    continue
                return self.finish(p, "unresolved_br")
            self.exec_data(i, p)
            p["pc"] = nxt

    def exec_data(self, i, p):
        m, ops, regs = i.mnemonic, i.operands, p["regs"]
        if m in ("cmp", "cmn", "tst") and len(ops) == 2:
            a = self.get(regs, ops[0].reg)
            b = ops[1].imm if ops[1].type == A.ARM64_OP_IMM else self.get(regs, ops[1].reg)
            if m == "cmn" and is_const(b):
                b = -b
            p["flags"] = ("tst" if m == "tst" else "cmp", a, b)
            return
        if m in ("mov", "movz", "movn") and len(ops) == 2:
            v = ops[1].imm if ops[1].type == A.ARM64_OP_IMM else self.get(regs, ops[1].reg)
            if m == "movn" and is_const(v):
                v = ~v
            self.put(regs, ops[0].reg, v & MASK64 if is_const(v) else v)
            return
        if m in ("cset", "csetm") and len(ops) in (1, 2):
            # cset wd, cc: 1 (csetm: all ones) when the condition holds, else 0
            taken = self.cond_value(i.cc, p["flags"])
            value = unknown(m) if taken is None else ((1 if m == "cset" else MASK64) if taken else 0)
            self.put(regs, ops[0].reg, value)
            return
        if m in ("adrp", "adr"):
            self.put(regs, ops[0].reg, ops[1].imm)
            return
        if m in ("add", "sub") and len(ops) >= 3:
            a = self.get(regs, ops[1].reg)
            if ops[2].type == A.ARM64_OP_IMM:
                b = ops[2].imm
                if ops[2].shift.type == A.ARM64_SFT_LSL:
                    b <<= ops[2].shift.value
            else:
                b = self.get(regs, ops[2].reg)
                if is_const(b) and ops[2].shift.type == A.ARM64_SFT_LSL:
                    b <<= ops[2].shift.value
            if m == "sub" and is_const(b):
                b = -b
            if is_const(a) and is_const(b):
                self.put(regs, ops[0].reg, (a + b) & MASK64)
            elif self.this_offset(a) is not None and is_const(b):
                self.put(regs, ops[0].reg, ("this", a[1] + b))
            elif self.sp_offset(a) is not None and is_const(b):
                self.put(regs, ops[0].reg, ("sp", a[1] + b))
            else:
                self.put(regs, ops[0].reg, unknown(m))
            return
        if m.startswith(("ldr", "ldur")):
            self.exec_load(i, p)
            return
        if m.startswith(("str", "stur")):
            self.exec_store(i, p)
            return
        if m in ("ldp", "stp"):
            addr = self.mem_address(i, p)
            slot = self.sp_offset(addr)
            width = 4 if A.ARM64_REG_W0 <= ops[0].reg <= A.ARM64_REG_W30 else 8
            for k, op in enumerate(ops[:2]):
                if m == "ldp":
                    v = p["frame"].get(slot + k * width, unknown("ldp")) if slot is not None else unknown("ldp")
                    self.put(regs, op.reg, v)
                elif slot is not None:
                    p["frame"][slot + k * width] = self.get(regs, op.reg)
            self.writeback(i, p)
            return
        # anything else: clobber written registers
        try:
            _, written = i.regs_access()
        except Exception:
            written = []
        for reg in written:
            self.put(regs, reg, unknown(m))
        p["flags"] = None if m.startswith(("adds", "subs", "ands", "fcmp", "ccmp")) else p["flags"]

    def mem_address(self, i, p):
        mem = next(op for op in i.operands if op.type == A.ARM64_OP_MEM)
        base_v = self.get(p["regs"], mem.mem.base)
        disp = mem.mem.disp
        if mem.mem.index:
            idx = self.get(p["regs"], mem.mem.index)
            if not (is_const(base_v) and is_const(idx)):
                return unknown("idx")
            shift = 0
            for op in i.operands:
                if op.type == A.ARM64_OP_MEM and op.shift.type == A.ARM64_SFT_LSL:
                    shift = op.shift.value
            return (base_v + (idx << shift) + disp) & MASK64
        post = self.post_index_imm(i) is not None  # post-index: address is the base
        if is_const(base_v):
            return base_v if post else (base_v + disp) & MASK64
        for tag, off in (("this", self.this_offset(base_v)), ("sp", self.sp_offset(base_v))):
            if off is not None:
                return (tag, off if post else off + disp)
        return unknown("base")

    def writeback(self, i, p):
        if not i.writeback:
            return
        mem = next(op for op in i.operands if op.type == A.ARM64_OP_MEM)
        base_v = self.get(p["regs"], mem.mem.base)
        post = self.post_index_imm(i)
        disp = mem.mem.disp if post is None else post
        if is_const(base_v):
            self.put(p["regs"], mem.mem.base, (base_v + disp) & MASK64)
        elif self.this_offset(base_v) is not None:
            self.put(p["regs"], mem.mem.base, ("this", base_v[1] + disp))
        elif self.sp_offset(base_v) is not None:
            self.put(p["regs"], mem.mem.base, ("sp", base_v[1] + disp))
        else:
            self.put(p["regs"], mem.mem.base, unknown("wb"))

    def exec_load(self, i, p):
        m = i.mnemonic
        dst = i.operands[0].reg
        addr = self.mem_address(i, p)
        size = 1 if m.endswith("b") else 2 if m.endswith("h") else 4 if (m.endswith("sw") or
                                                                           A.ARM64_REG_W0 <= dst <= A.ARM64_REG_W30) else 8
        signed = m.startswith("ldrs")
        if self.this_offset(addr) == self.state_off and size == 4:
            value = p["state"]
        elif self.sp_offset(addr) is not None:
            value = p["frame"].get(self.sp_offset(addr), unknown("frame"))
        elif is_const(addr):
            value = self.read_mem(addr, size, signed)
        else:
            value = unknown("load")
        self.writeback(i, p)
        self.put(p["regs"], dst, value)

    def exec_store(self, i, p):
        src = self.get(p["regs"], i.operands[0].reg)
        addr = self.mem_address(i, p)
        off = self.this_offset(addr)
        if self.sp_offset(addr) is not None:
            p["frame"][self.sp_offset(addr)] = src
        if off == self.state_off:
            v = as_w(src) if is_const(src) else "unknown"
            p["writes"].append(v)
            p["state"] = v if is_const(v) else unknown("state")
        elif self.current_off is not None and off == self.current_off:
            p["current"].append("null" if src == 0 else ("call:" + src[1].split("|", 1)[-1]
                                                          if isinstance(src, tuple) and src[0] == "ret"
                                                          else "value"))
        self.writeback(i, p)


def state_candidates(machine):
    """Concrete starting values: every immediate stored to the state field, plus 0, -1, -2 and one above max."""
    values = {0, -1, -2}
    insns = sorted(machine.insns.items())
    for k, (_, i) in enumerate(insns):
        if i.mnemonic.startswith("str"):
            for op in i.operands:
                if op.type == A.ARM64_OP_MEM and op.mem.disp == machine.state_off:
                    src = i.operands[0].reg
                    for _, j in reversed(insns[max(0, k - 8):k]):
                        if j.mnemonic in ("mov", "movz", "movn") and j.operands[0].reg == src \
                                and j.operands[1].type == A.ARM64_OP_IMM:
                            v = j.operands[1].imm
                            values.add(as_w(~v if j.mnemonic == "movn" else v))
                            break
    values.add(max(values) + 1)
    return sorted(values)


def summarize(paths, classify=None):
    out = collections.OrderedDict()
    for path in paths:
        kind = classify(path) if classify else None
        via = bool(path.get("exceptions"))
        key = (kind, via, path["end"], str(path["state_after"]), str(path["returns"]))
        row = out.setdefault(key, {"end": path["end"], "state_after": path["state_after"],
                                   "returns": path["returns"], "paths": 0, "current_writes": set(),
                                   "calls": collections.Counter(), "max_open_conditions": 0})
        if via:
            row["via_exception"] = True
            row.setdefault("landing_pads", set()).update(lp for _, lp in path["exceptions"])
        if classify:
            row["kind"] = kind
        row["paths"] += 1
        row["current_writes"].update(path["current_writes"])
        row["calls"].update(dict.fromkeys(path["calls"], 1))
        row["max_open_conditions"] = max(row["max_open_conditions"], path["open_conditions"])
    return [{**r, "current_writes": sorted(r["current_writes"]),
             **({"landing_pads": sorted(r["landing_pads"])} if "landing_pads" in r else {}),
             "calls": [c for c, _ in r["calls"].most_common()]} for r in out.values()]


def analyze(binary, index, start, stop, state_off, current_off, classify=None, seeds=(-2, -1, 0),
            eh_sites=None, max_paths=None, plt=None, eh_once="path", merge_loops=False, switches=False):
    """Run every starting state reachable from `seeds` ({-2, -1, 0}), to a fixpoint over
    the states the walked paths store back; then one value above the largest,
    as 'other'. Returns (states, lexical-only immediates, executed addresses).
    Immediates that the lexical scan finds stored at the state
    offset but no walked path stores are listed apart, not run (the scan does
    not know the base register, so it can pick up stores to other objects)."""
    machine = Machine(binary, index, start, stop, state_off, current_off, eh_sites, max_paths, plt, eh_once,
                      merge_loops, switches)
    result, todo = {}, set(seeds)
    while todo:
        s = min(todo)
        todo.discard(s)
        paths, truncated = machine.run(s)
        result[s] = {"outcomes": summarize(paths, classify), "paths": len(paths), "truncated": truncated}
        if merge_loops:
            result[s]["merged_paths"] = machine.merged
        for path in paths:
            after = path["state_after"]
            if isinstance(after, int) and after not in result:
                todo.add(after)
    other = max(result) + 1
    paths, truncated = machine.run(other)
    result[other] = {"outcomes": summarize(paths, classify), "paths": len(paths), "truncated": truncated,
                     "probe": "other"}
    if merge_loops:
        result[other]["merged_paths"] = machine.merged
    lexical = sorted(set(state_candidates(machine)[:-1]) - set(result))
    out = {str(k): result[k] for k in sorted(result)}
    return out, lexical, machine.seen
