#!/usr/bin/env python3
"""T026 lote 27, P3: the indirect calls (BLR) of the 10 QA state machines that
stayed partial (#187).

The batch-27 exclusion review left 10 `PWC.QA.*` machines partial on P3: a
BLR inside the MoveNext window with no resolved target. This tool names each
of those calls from the bytes:

- **interface dispatch** (`klass->interfaceOffsets` loop, then
  `add x0, klass, #0x138` + slot): the interface type comes from the metadata
  usage the loop compares against (GOT entry -> usage slot -> TypeInfo token),
  the method from the interface slot passed to the runtime fallback
  (`GetInterfaceInvokeData(obj, interface, slot)`).
- **virtual call** (`ldr k, [obj]`, `ldr/ldp t, .., [k, #off]`, off >= 0x138):
  slot (off - 0x138) / 16 of the receiver's static type, when a linear
  backward slice finds the receiver: a field of the machine (T023 dictionary)
  or the return of a named call (metadata return type).
- **delegate invoke** (`ldr t, [d, #0x18]`, `ldr x0, [d, #0x40]`): the
  delegate field of the machine and its declared type; the bound method is
  whatever the caller passed, so the tool lists who starts the owner method.

The dispatched method is named at the declaration level; the class at run time
may override it. Nothing here changes the queue.
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import struct
import sys

from capstone import CS_ARCH_ARM64, CS_MODE_ARM, Cs
from capstone import arm64_const as A

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t024_generics_identity as gi  # noqa: E402
import recon_t024_il2cpp_tables as tt  # noqa: E402
import recon_t026_exclusion_review as ex  # noqa: E402

ROOT = ex.ROOT
SUMMARY = "reports/recon/t026_batch27_exclusion_review.json"
DICTIONARY = "out/recon/tasks/T023/FIELD_OFFSETS/dictionary/field_offsets.jsonl"
METHODS = "out/recon/tasks/T022/METHODS-JSONL/methods.jsonl"
REPORT = "reports/recon/t026_qa_indirect_calls_187.json"
DOC_NAME = "indirect_calls_187"
VTABLE_FIRST_SLOT = 0x138
DELEGATE_INVOKE_IMPL, DELEGATE_METHOD, DELEGATE_TARGET = 0x18, 0x28, 0x40
TAG_TYPE_INFO, TAG_METHOD_DEF, TAG_METHOD_REF = 1, 3, 6
SLICE_LIMIT = 80
CLOBBERED = {f"x{i}" for i in range(19)} | {"x30"}


def reg_name(r):
    if r is None:
        return None
    n = Cs(CS_ARCH_ARM64, CS_MODE_ARM).reg_name(r)
    return "x" + n[1:] if n.startswith("w") else n


class Window:
    def __init__(self, binary, lo, hi):
        md = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
        md.detail = True
        self.insns = list(md.disasm(binary.read(lo, hi - lo), lo))
        self.at = {i.address: k for k, i in enumerate(self.insns)}

    def writes(self, i):
        """Registers written by instruction i (64-bit names)."""
        if i.mnemonic in ("bl", "blr"):
            return CLOBBERED
        if i.mnemonic.startswith(("str", "stp", "stur", "cmp", "cbz", "cbnz", "tbz", "tbnz", "b", "ret", "fcmp")):
            return set()
        if i.mnemonic in ("ldp",):
            return {reg_name(i.operands[0].reg), reg_name(i.operands[1].reg)}
        if i.operands and i.operands[0].type == A.ARM64_OP_REG:
            return {reg_name(i.operands[0].reg)}
        return set()


def this_register(window):
    """Callee-saved register that holds the machine (`mov xN, x0` in the prologue)."""
    for i in window.insns[:24]:
        if i.mnemonic == "mov" and len(i.operands) == 2 and reg_name(i.operands[1].reg) == "x0":
            return reg_name(i.operands[0].reg)
    return None


def slice_origin(window, k, reg, this_reg, depth=0):
    """Linear backward slice of `reg` before instruction index k (no branch
    following): field of the machine, return of a named call, GOT load, or None.
    A callee-saved register (x19-x28) is followed to its last write in the
    whole window, since calls do not clobber it."""
    limit = k if reg not in CLOBBERED else SLICE_LIMIT
    for j in range(k - 1, max(-1, k - 1 - limit), -1):
        i = window.insns[j]
        if reg not in window.writes(i):
            continue
        if i.mnemonic == "bl":
            if reg == "x0":
                return {"kind": "call_return", "call": hex(i.operands[0].imm), "site": hex(i.address)}
            return {"kind": "clobbered_by_call", "site": hex(i.address)}
        if i.mnemonic == "blr":
            return {"kind": "indirect_call_return", "site": hex(i.address)} if reg == "x0" else None
        if i.mnemonic == "mov" and len(i.operands) == 2 and i.operands[1].type == A.ARM64_OP_REG:
            src = reg_name(i.operands[1].reg)
            if src == this_reg:
                return {"kind": "machine"}
            return slice_origin(window, j, src, this_reg, depth + 1) if depth < 6 else None
        if i.mnemonic in ("ldr", "ldur") and i.operands[1].type == A.ARM64_OP_MEM:
            base, disp = reg_name(i.operands[1].mem.base), i.operands[1].mem.disp
            if base == this_reg:
                return {"kind": "machine_field", "offset": disp}
            if base == "sp":
                for m in range(j - 1, -1, -1):
                    s = window.insns[m]
                    if s.mnemonic in ("str", "stur") and s.operands[1].type == A.ARM64_OP_MEM \
                            and reg_name(s.operands[1].mem.base) == "sp" and s.operands[1].mem.disp == disp:
                        return slice_origin(window, m, reg_name(s.operands[0].reg), this_reg, depth + 1) \
                            if depth < 6 else None
                return {"kind": "stack_slot_unresolved", "offset": disp}
            if depth < 6:
                inner = slice_origin(window, j, base, this_reg, depth + 1)
                if inner and inner["kind"] in ("machine_field", "call_return"):
                    return {"kind": "field_of", "offset": disp, "of": inner}
                if inner and inner["kind"] == "page":
                    return {"kind": "got_entry", "address": inner["page"] + disp}
                if inner and inner["kind"] == "got_entry":
                    return {"kind": "got_value", "got": inner["address"]}
            return None
        if i.mnemonic == "adrp":
            return {"kind": "page", "page": i.operands[1].imm}
        return None
    return None


class Resolver:
    def __init__(self, root):
        self.root = root
        self.binary = ex.Binary(root / ex.SO)
        self.md = tt.Metadata(root / "out/recon/il2cpp/global-metadata.dat")
        self.names = self.md.type_names()
        self.reg = tt.Registration(self.binary, gi.REGISTRATION_COUNTS)
        self.rel = self.reg.rel
        self.types_arr = self.reg.pointer_array("types")
        self.types = gi.Types(self.binary, self.rel, self.names, self.reg.pointer_array("genericInsts"))
        self.specs = self.reg.method_specs()
        self.vtable_methods = self.md.uint32_table("vtableMethods")
        self.by_vaddr = collections.defaultdict(list)
        with open(root / METHODS, encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                if r["pointer_status"] in ("start", "alias"):
                    self.by_vaddr[int(r["vaddr"], 16)].append(r)
        self.fields = collections.defaultdict(dict)
        with open(root / DICTIONARY, encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                if r["offset_kind"] == "instance":
                    self.fields[r["type"]][int(r["offset_hex"], 16)] = (r["field"], r["field_type"])
        self.type_index = {n: k for k, n in enumerate(self.names)}

    # ------------------------------------------------------------ metadata
    def usage_at_got(self, got):
        slot = self.rel.get(got)
        if slot is None:
            return None
        return tt.decode_usage(struct.unpack("<Q", self.binary.read(slot, 8))[0])

    def type_of_type_index(self, idx):
        """Il2CppType index -> (name, typedef index or None)."""
        addr = self.types_arr[idx]
        t = self.types.read(addr)
        name = self.types.name(addr)
        typedef = t["data_raw"] if t["type"] in (gi.CLASS, gi.VALUETYPE) else None
        if t["type"] == gi.GENERICINST and t["data_ptr"]:
            d = self.rel.get(t["data_ptr"])
            if d:
                typedef = self.types.read(d)["data_raw"]
        return name, typedef

    def method_def(self, m):
        row = self.md.method(m)
        b = self.md.tables["methods"][0] + m * tt.METHODDEF_SIZE
        return_type = struct.unpack_from("<i", self.md.data, b + 8)[0]
        return {"name": row["name"], "declaring_type": self.names[row["declaring_type"]],
                "return_type_index": return_type}

    def method_of_usage(self, tag, idx):
        if tag == TAG_METHOD_DEF:
            return idx
        if tag == TAG_METHOD_REF:
            return int(self.specs[idx][0])
        return None

    def vtable_slot(self, typedef, slot):
        td = self.md.typedef(typedef)
        if slot >= td["vtable_count"]:
            return None
        tag, idx = tt.decode_usage(self.vtable_methods[td["vtable_start"] + slot])
        m = self.method_of_usage(tag, idx)
        return self.method_def(m) if m is not None else None

    def interface_method(self, typedef, slot):
        td = self.md.typedef(typedef)
        if slot >= td["method_count"]:
            return None
        return self.method_def(td["method_start"] + slot)

    def call_names(self, va):
        return [f"{r['image']}|{r['declaring_type']}.{r['name']}" for r in self.by_vaddr.get(va, [])]

    def call_return(self, va):
        rows = self.by_vaddr.get(va, [])
        if not rows:
            return None, None
        m = rows[0]["method_definition_index"]
        rt = self.method_def(m)["return_type_index"]
        return self.type_of_type_index(rt)


def static_type(res, machine_type, origin):
    """(type name, typedef index, how) of a slice origin, or (None, None, why)."""
    if origin is None:
        return None, None, "origem não achada pela fatia linear"
    kind = origin["kind"]
    if kind == "machine_field":
        f = res.fields.get(machine_type, {}).get(origin["offset"])
        if not f:
            return None, None, f"campo da máquina em {origin['offset']:#x} sem entrada no dicionário"
        name, declared = f
        typedef = full_typedef(res, declared, machine_type)
        return declared, typedef, f"campo `{name}` da máquina"
    if kind == "call_return":
        va = int(origin["call"], 16)
        name, typedef = res.call_return(va)
        names = res.call_names(va)
        if name is None:
            return None, None, f"retorno de {origin['call']} (sem nome no índice)"
        return name, typedef, f"retorno de {names[0].split('|', 1)[1] if names else origin['call']}"
    if kind == "field_of":
        inner = origin["of"]
        outer_type, _, how = static_type(res, machine_type, inner)
        if outer_type is None:
            return None, None, how
        owner = full_name(res, outer_type, machine_type)
        f = res.fields.get(owner, {}).get(origin["offset"]) if owner else None
        if not f:
            return None, None, f"campo em {origin['offset']:#x} de {outer_type} sem entrada no dicionário"
        return f[1], full_typedef(res, f[1], owner), f"campo `{f[0]}` de {outer_type} ({how})"
    reasons = {"stack_slot_unresolved": "receptor guardado na pilha sem escrita direta achada (struct local)",
               "clobbered_by_call": "registro sobrescrito por uma chamada antes do uso",
               "indirect_call_return": "retorno de outra chamada indireta",
               "machine": "a própria máquina"}
    return None, None, reasons.get(kind, f"origem {kind}")


def full_name(res, declared, context):
    """The metadata full name for a short C# type name, preferring the outer
    type, then the namespace, of `context`."""
    if declared in res.type_index:
        return declared
    base = declared.split("<", 1)[0]
    arity = 0
    if "<" in declared and not declared.startswith("<"):
        inner, depth = declared[declared.index("<") + 1:-1], 0
        arity = 1
        for ch in inner:
            depth += ch == "<"
            depth -= ch == ">"
            arity += ch == "," and depth == 0
    wanted = f"{base}`{arity}" if arity else (declared if declared.startswith("<") else base)
    hits = [n for n in res.names if n == wanted or n.endswith("." + wanted) or n.endswith("+" + wanted)]
    outer = context.split("+", 1)[0]
    ns = outer.rsplit(".", 1)[0]
    pick = [h for h in hits if h.startswith(outer + "+")] or [h for h in hits if h.startswith(ns + ".")] or hits
    return pick[0] if len(set(pick)) == 1 else None


def full_typedef(res, declared, context):
    n = full_name(res, declared, context)
    return res.type_index.get(n) if n else None


def classify_blr(res, window, k, this_reg, machine_type):
    i = window.insns[k]
    target = reg_name(i.operands[0].reg)
    row = {"site": hex(i.address)}
    # find the instruction that defined the target register
    for j in range(k - 1, max(-1, k - 1 - 12), -1):
        d = window.insns[j]
        if target not in window.writes(d):
            continue
        mem = d.operands[-1] if d.operands and d.operands[-1].type == A.ARM64_OP_MEM else None
        if mem is None:
            break
        base, disp = reg_name(mem.mem.base), mem.mem.disp
        if disp == DELEGATE_INVOKE_IMPL:
            origin = slice_origin(window, j, base, this_reg)
            declared, _, how = static_type(res, machine_type, origin)
            row.update(kind="delegate_invoke", delegate=how, declared_type=declared,
                       resolved=declared is not None,
                       note="o método ligado ao delegate vem de quem cria a máquina")
            return row
        if disp == 0 and d.mnemonic == "ldp":
            return interface_call(res, window, j, base, row)
        if disp >= VTABLE_FIRST_SLOT:
            slot = (disp - VTABLE_FIRST_SLOT) // 16
            klass_def = slice_origin(window, j, base, this_reg)
            receiver = None
            if klass_def is None:
                for m in range(j - 1, max(-1, j - 1 - 12), -1):
                    e = window.insns[m]
                    if base in window.writes(e) and e.mnemonic == "ldr" and e.operands[1].mem.disp == 0:
                        receiver = slice_origin(window, m, reg_name(e.operands[1].mem.base), this_reg)
                        break
            declared, typedef, how = static_type(res, machine_type, receiver)
            method = res.vtable_slot(typedef, slot) if typedef is not None else None
            row.update(kind="virtual_call", slot=slot, receiver=how, declared_type=declared,
                       method=f"{method['declaring_type']}.{method['name']}" if method else None,
                       resolved=method is not None)
            return row
        break
    row.update(kind="unclassified", resolved=False)
    return row


def interface_call(res, window, j, base, row):
    """`ldp t, m, [x0]` with x0 = klass + 16*(offset + slot) + 0x138: the slot is
    the `add wN, wN, #slot` of the hit path (0 when absent); the interface is
    the TypeInfo compared in the offsets loop that branches to that path."""
    slot, tail = 0, j
    for m in range(j - 1, max(-1, j - 6), -1):
        e = window.insns[m]
        if e.mnemonic == "add" and len(e.operands) == 3 and e.operands[2].type == A.ARM64_OP_IMM \
                and reg_name(e.operands[0].reg) == reg_name(e.operands[1].reg) and e.operands[2].imm != 0x138:
            slot = e.operands[2].imm
        if e.mnemonic in ("ldr", "ldrsw") and e.operands[1].type == A.ARM64_OP_MEM:
            tail = m
            break
    start = tail
    tail_va = window.insns[tail].address
    for m, e in enumerate(window.insns):
        if e.mnemonic.startswith("b.") and e.operands and e.operands[0].type == A.ARM64_OP_IMM \
                and e.operands[0].imm == tail_va:
            start = m
            break
    interface = None
    for m in range(start, max(-1, start - 40), -1):
        e = window.insns[m]
        if e.mnemonic == "cmp" and e.operands[1].type == A.ARM64_OP_REG:
            cmp_reg = reg_name(e.operands[1].reg)
            origin = slice_origin(window, m, cmp_reg, None)
            if origin and origin["kind"] == "got_value":
                usage = res.usage_at_got(origin["got"])
                if usage and usage[0] == TAG_TYPE_INFO:
                    interface = res.type_of_type_index(usage[1])
                    break
    method = res.interface_method(interface[1], slot) if interface and interface[1] is not None else None
    row.update(kind="interface_call", interface=interface[0] if interface else None, slot=slot,
               method=f"{method['declaring_type']}.{method['name']}" if method else None,
               resolved=method is not None)
    return row


def review(root):
    for p, h in ex.PINNED.items():
        if ex.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    summary = json.loads((root / SUMMARY).read_text(encoding="utf-8"))
    targets = [r for r in summary["rows"] if "P3_no_unbound_indirect_call" in r.get("blocking", [])]
    res = Resolver(root)
    out = []
    for r in targets:
        token = r["task"].rsplit("/", 1)[1]
        census = json.loads((root / ex.CENSUS / f"{token}.json").read_text(encoding="utf-8"))
        insp = census["inspection"]
        lo, hi = int(insp["start"], 16), int(insp["exclusive_stop"], 16)
        window = Window(res.binary, lo, hi)
        if hashlib.sha256(res.binary.read(lo, hi - lo)).hexdigest() != insp["sha256"]:
            raise SystemExit(f"{token}: window bytes differ from the census")
        machine_type = f"{r['owner']}+{r['machine']}"
        if machine_type not in res.fields:
            nested = [t for t in res.fields if t.startswith(r["owner"] + "+") and t.endswith("+" + r["machine"])]
            machine_type = nested[0] if len(nested) == 1 else machine_type
        this_reg = this_register(window)
        calls = [classify_blr(res, window, k, this_reg, machine_type)
                 for k, i in enumerate(window.insns) if i.mnemonic == "blr"]
        for c in calls:
            m = c.get("method") or ""
            c["dispatched_in_game_qa"] = m.startswith("PWC.QA.")
        named = sum(1 for c in calls if c["resolved"])
        out.append({"task": r["task"], "owner": r["owner"], "machine": r["machine"], "window": [insp["start"],
                    insp["exclusive_stop"]], "this_register": this_reg, "blr": calls,
                    "blr_count": len(calls), "named": named, "all_named": named == len(calls)})
    return out


def summarize(rows):
    kinds = collections.Counter(c["kind"] for r in rows for c in r["blr"])
    named = collections.Counter(c["kind"] for r in rows for c in r["blr"] if c["resolved"])
    methods = collections.Counter(c.get("method") or c.get("declared_type") or "?" for r in rows for c in r["blr"])
    return {"machines": len(rows), "machines_all_named": sorted(r["task"].rsplit("/", 1)[1] for r in rows
                                                                if r["all_named"]),
            "blr": sum(r["blr_count"] for r in rows),
            "named": sum(r["named"] for r in rows), "by_kind": dict(sorted(kinds.items())),
            "named_by_kind": dict(sorted(named.items())), "targets": dict(methods.most_common())}


def notes(r):
    lines = [f"# Chamadas indiretas de {r['owner']}::{r['machine']} (#187)", "",
             f"Janela `{r['window'][0]}`–`{r['window'][1]}`; {r['blr_count']} BLR, {r['named']} com alvo nomeado.",
             "", "| Site | Tipo | Alvo | Origem |", "|---|---|---|---|"]
    for c in r["blr"]:
        target = c.get("method") or c.get("declared_type") or "não resolvido"
        origin = c.get("receiver") or c.get("delegate") or (f"interface {c['interface']}" if c.get("interface") else "")
        lines.append(f"| `{c['site']}` | {c['kind']} | {target} | {origin} |")
    lines += ["", "O método despachado é o da declaração; a classe em tempo de execução pode sobrescrevê-lo. "
              "Evidência STATIC, `game_executed=false`. A fila não muda.", ""]
    return "\n".join(lines)


def files(root):
    rows = review(root)
    report = {"schema_version": 1, "issue": 187, "batch": "T026 lote 27, P3", "summary": summarize(rows),
              "machines": rows, "evidence": "STATIC", "game_executed": False, "queue_modified": False}
    out = {root / REPORT: json.dumps(report, ensure_ascii=False, indent=1, sort_keys=True) + "\n"}
    for r in rows:
        d = root / "out/recon/tasks" / r["task"]
        out[d / f"{DOC_NAME}.json"] = json.dumps(r, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
        out[d / f"{DOC_NAME}.md"] = notes(r)
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    out = files(args.root)
    if args.check:
        stale = [str(p) for p, t in out.items() if not p.is_file() or p.read_text(encoding="utf-8") != t]
        print("\n".join(stale), file=sys.stderr)
        return 1 if stale else 0
    for p, t in out.items():
        p.write_text(t, encoding="utf-8")
    print(json.dumps(json.loads(out[args.root / REPORT])["summary"], ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
