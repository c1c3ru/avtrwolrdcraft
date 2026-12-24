#!/usr/bin/env python3
"""T022/UNKNOWN/EXEC-INTERVALS: partition the executable bytes of
libil2cpp.so (#187).

The two R-X LOADs (40,378,388 bytes) are cut into intervals with no gap and
no overlap, from the pinned binary only:

- **fde**: a function range from the .eh_frame unwind table (the FDE gives
  start and end; nothing is inferred from the next pointer). Each FDE range
  records which registration tables start a function exactly there:
  `method` (a MethodDef start, from the canonical methods.jsonl),
  `generic_method` (CodeRegistration.genericMethodPointers), `invoker`
  (invokerPointers), `adjustor_thunk` (genericAdjustorThunks and the module
  tables), `reverse_pinvoke` (reversePInvokeWrappers), `unresolved_call`
  (the three unresolved indirect call tables). An FDE range in the `il2cpp`
  section that no table names is `il2cpp_unreferenced`; one in `.text` is
  `native`.
- **plt**: the .plt section (the 32-byte header and 16-byte import stubs).
- **gap**: bytes between FDE ranges; `padding` when every byte is zero,
  `unknown` otherwise, with its own record.
- **init**: the second R-X LOAD, which holds the DT_INIT code; its non-zero
  bytes and the zero padding after them.

The interval file says where each byte belongs and what names its start; it
does not claim a method body beyond what the unwind table states.
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capstone import CS_ARCH_ARM64, CS_MODE_ARM, Cs

import recon_eh_tables as eh  # noqa: E402
import recon_t022_methods_jsonl as mj  # noqa: E402
import recon_t024_generics_identity as gi  # noqa: E402
import recon_t024_il2cpp_tables as tt  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = base.ROOT
OUT = "out/recon/tasks/T022/UNKNOWN/EXEC-INTERVALS"
METHODS = mj.OUT + "/methods.jsonl"
EXPECTED = {"rx_bytes_total": 40378388, "rx_loads": 2}
DT_INIT = 12


def fde_table(reader, binary):
    """Every (start, end) of the .eh_frame_hdr search table, via its FDE."""
    lo, _ = binary.sections[".eh_frame_hdr"]
    _, eh_ptr_enc, count_enc, _ = binary.read(lo, 4)
    _, a = reader.encoded(eh_ptr_enc, lo + 4)
    count, a = reader.encoded(count_enc, a)
    raw = struct.unpack(f"<{2 * count}i", binary.read(a, 8 * count))
    out = []
    for k in range(count):
        pc = raw[2 * k] + lo
        fn = reader.function(pc)
        if fn is not None:
            out.append((fn[0], fn[1]))
    return out


def dynamic_tag(binary, tag):
    lo, hi = binary.sections[".dynamic"]
    for a in range(lo, hi, 16):
        t, v = struct.unpack("<qQ", binary.read(a, 16))
        if t == tag:
            return v
    return None


def role_starts(root, binary, reg, rel, code):
    """start address -> sorted roles, from the registration tables."""
    roles = collections.defaultdict(set)
    with open(root / METHODS, encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if r["pointer_status"] == "start":
                roles[int(r["vaddr"], 16)].add("method")
    at = code["genericMethodPointersCount_at"]
    word = lambda a: struct.unpack("<Q", binary.read(a, 8))[0]  # noqa: E731
    table = reg.metadata["genericMethodTable"]
    gmf = struct.unpack(f"<{4 * table['count']}i", binary.read(table["pointer"], 16 * table["count"]))
    for k in range(word(at)):
        p = rel.get(code["genericMethodPointers"] + 8 * k)
        if p:
            roles[p].add("generic_method")
    thunks = max(gmf[3::4]) + 1
    for k in range(thunks):
        p = rel.get(code["genericAdjustorThunks"] + 8 * k)
        if p:
            roles[p].add("adjustor_thunk")
    for k in range(word(at + 24)):
        p = rel.get(code["invokerPointers"] + 8 * k)
        if p:
            roles[p].add("invoker")
    for k in range(word(at - 16)):  # reversePInvokeWrapperCount / reversePInvokeWrappers
        p = rel.get(rel.get(at - 8) + 8 * k)
        if p:
            roles[p].add("reverse_pinvoke")
    unresolved = word(at + 40)
    for field in (at + 48, at + 56, at + 64):
        arr = rel.get(field)
        for k in range(unresolved):
            p = rel.get(arr + 8 * k)
            if p:
                roles[p].add("unresolved_call")
    modules = rel.get(at + 112)
    for slot in range(word(at + 104)):
        module = rel.get(modules + 8 * slot)
        n, arr = struct.unpack("<I", binary.read(module + 24, 4))[0], rel.get(module + 32)
        for k in range(n):
            p = rel.get(arr + 8 * k)
            if p:
                roles[p].add("adjustor_thunk")
    return {a: sorted(r) for a, r in roles.items()}


def code_shape(va, data):
    """How the bytes of an unexplained interval decode as AArch64: a
    description for the unknown record, not a classification."""
    ins = list(Cs(CS_ARCH_ARM64, CS_MODE_ARM).disasm(data, va))
    mn = [i.mnemonic for i in ins]
    pairs = sum(1 for a, b in zip(mn[::2], mn[1::2]) if a == "ldr" and b == "b")
    return {"decoded_instructions": len(ins), "words": len(data) // 4,
            "first_instruction": f"{ins[0].mnemonic} {ins[0].op_str}" if ins else None,
            "rets": mn.count("ret"), "ldr_b_pairs": pairs}


def build(root):
    for p, h in base.PINNED.items():
        if base.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    binary = base.Binary(root / base.SO)
    reader = eh.EhReader(binary)
    reg = tt.Registration(binary, gi.REGISTRATION_COUNTS)
    rel = reg.rel
    code = gi.find_code_registration(binary, rel)
    roles = role_starts(root, binary, reg, rel, code)
    loads = [(v, o, s) for v, o, s, exe in binary.segs if exe]
    plt_lo, plt_hi = binary.sections[".plt"]
    text_lo, text_hi = binary.sections[".text"]
    il_lo, il_hi = binary.sections["il2cpp"]
    fdes = sorted(set(fde_table(reader, binary)))
    overlaps = sum(1 for (a, b), (c, _) in zip(fdes, fdes[1:]) if c < b)
    rows = []

    def add(lo, hi, cls, **extra):
        if hi > lo:
            rows.append({"start": hex(lo), "end": hex(hi), "bytes": hi - lo,
                         "file_offset": hex(binary_offset(lo)), "class": cls, **extra})

    def binary_offset(va):
        for v, o, s in loads:
            if v <= va < v + s:
                return va - v + o
        return None

    def gap(lo, hi):
        if hi <= lo:
            return
        data = binary.read(lo, hi - lo)
        if not any(data):
            add(lo, hi, "padding")
        else:
            add(lo, hi, "unknown", non_zero_bytes=sum(1 for b in data if b), first_bytes=data[:16].hex(),
                **code_shape(lo, data))

    first = loads[0]
    cursor = first[0]
    fde_in_load = [(a, b) for a, b in fdes if first[0] <= a < first[0] + first[2] and not plt_lo <= a < plt_hi]
    for a, b in fde_in_load:
        if a < cursor:  # overlapping FDE: keep the earlier one, count it
            continue
        gap(cursor, min(a, plt_lo) if cursor < plt_lo else a)
        section = "il2cpp" if il_lo <= a < il_hi else ".text" if text_lo <= a < text_hi else "other"
        r = roles.get(a, [])
        cls = "fde" if r else ("il2cpp_unreferenced" if section == "il2cpp" else "native")
        add(a, b, cls, section=section, **({"starts": r} if r else {}))
        cursor = b
    gap(cursor, plt_lo)
    add(plt_lo, plt_hi, "plt", stubs=(plt_hi - plt_lo - 32) // 16)
    gap(plt_hi, first[0] + first[2])
    init_va, _, init_size = loads[1]
    data = binary.read(init_va, init_size)
    last = max(i for i, b in enumerate(data) if b) + 1
    add(init_va, init_va + last, "init", non_zero_bytes=sum(1 for b in data if b),
        dt_init=hex(dynamic_tag(binary, DT_INIT) or 0))
    add(init_va + last, init_va + init_size, "padding")
    return rows, loads, overlaps, roles, fdes


def summarize(rows, loads, overlaps, roles, fdes):
    by_class = collections.Counter()
    bytes_by_class = collections.Counter()
    starts_by_role = collections.Counter()
    for r in rows:
        by_class[r["class"]] += 1
        bytes_by_class[r["class"]] += r["bytes"]
        for role in r.get("starts", []):
            starts_by_role[role] += 1
    total = sum(r["bytes"] for r in rows)
    covered = sorted((int(r["start"], 16), int(r["end"], 16)) for r in rows)
    contiguous = True
    for v, _, s in loads:
        inside = [(a, b) for a, b in covered if v <= a < v + s]
        contiguous &= bool(inside) and inside[0][0] == v and inside[-1][1] == v + s \
            and all(b == c for (_, b), (c, _) in zip(inside, inside[1:]))
    method_starts = [a for a, r in roles.items() if "method" in r]
    fde_starts = {a for a, _ in fdes}
    in_fde = {int(r["start"], 16) for r in rows if r.get("starts")}
    counts = {"rx_bytes_total": total, "rx_loads": len(loads), "intervals": len(rows),
              "fde_ranges": len(fdes), "fde_overlaps_skipped": overlaps,
              "method_starts": len(method_starts),
              "method_starts_at_fde_start": sum(1 for a in method_starts if a in in_fde),
              "unknown_intervals": by_class.get("unknown", 0), "unknown_bytes": bytes_by_class.get("unknown", 0)}
    checks = {"counts_equal_proposal": {k: [counts[k], v] for k, v in EXPECTED.items()},
              "counts_all_equal": all(counts[k] == v for k, v in EXPECTED.items()),
              "sum_of_classes_equals_total": sum(bytes_by_class.values()) == total == EXPECTED["rx_bytes_total"],
              "no_gap_no_overlap_inside_loads": contiguous,
              "role_starts_not_at_fde_start": {role: sum(1 for a, r in roles.items() if role in r and a not in fde_starts)
                                               for role in sorted({x for r in roles.values() for x in r})}}
    return counts, dict(sorted(by_class.items())), dict(sorted(bytes_by_class.items())), \
        dict(sorted(starts_by_role.items())), checks


LABELS = {"fde": "função da tabela de unwind com início registrado", "il2cpp_unreferenced":
          "função da tabela de unwind na seção il2cpp sem início registrado", "native":
          "função nativa da tabela de unwind em .text", "plt": "stubs de importação (.plt)",
          "padding": "preenchimento com zeros", "unknown": "sem explicação", "init": "código de DT_INIT"}


def notes(result):
    c, k = result["counts"], result["checks"]
    lines = ["# T022/UNKNOWN/EXEC-INTERVALS: os bytes executáveis do libil2cpp.so, particionados (#187)", "",
             "Partição dos dois LOADs R-X em intervalos sem lacuna nem sobreposição, só a partir do binário fixado "
             "(`tools/recon_t022_exec_intervals.py`). As funções vêm da tabela de unwind (.eh_frame), não do "
             "próximo ponteiro.", "",
             "## Contagens da proposta", "", "| Contagem | Agora | Proposta |", "|---|---:|---:|"]
    for key, (now, want) in k["counts_equal_proposal"].items():
        lines.append(f"| {key} | {now} | {want} |")
    lines += ["", f"Soma das classes = total: **{'sim' if k['sum_of_classes_equals_total'] else 'não'}**; sem "
              f"lacuna nem sobreposição: **{'sim' if k['no_gap_no_overlap_inside_loads'] else 'não'}**.", "",
              "## Por classe", "", "| Classe | Intervalos | Bytes |", "|---|---:|---:|"]
    for cls, n in result["intervals_by_class"].items():
        lines.append(f"| {LABELS.get(cls, cls)} (`{cls}`) | {n} | {result['bytes_by_class'][cls]} |")
    lines += ["", "## Inícios registrados nas funções", ""]
    for role, n in result["starts_by_role"].items():
        lines.append(f"- `{role}`: {n}")
    lines += ["", f"- Inícios de MethodDef no início exato de uma função da tabela de unwind: "
              f"{c['method_starts_at_fde_start']} de {c['method_starts']}.",
              f"- Intervalos sem explicação: {c['unknown_intervals']} ({c['unknown_bytes']} bytes), cada um com "
              "registro próprio no arquivo.", "",
              "## Limites", "",
              "A extensão de uma função é a que a tabela de unwind declara; nada além do início é afirmado sobre o "
              "corpo de um método. Evidência STATIC, `game_executed=false`. A tarefa segue `pending` até a revisão "
              "independente.", ""]
    return "\n".join(lines)


def files(root):
    rows, loads, overlaps, roles, fdes = build(root)
    counts, by_class, bytes_by_class, starts_by_role, checks = summarize(rows, loads, overlaps, roles, fdes)
    text = "".join(json.dumps(r, sort_keys=True, separators=(",", ":")) + "\n" for r in rows)
    result = {"schema_version": 1, "task": "T022/UNKNOWN/EXEC-INTERVALS", "counts": counts,
              "intervals_by_class": by_class, "bytes_by_class": bytes_by_class, "starts_by_role": starts_by_role,
              "checks": checks,
              "deliverables": {"intervals.jsonl": {"rows": len(rows), "sha256": hashlib.sha256(text.encode()).hexdigest()}},
              "inputs": {**{p: base.sha256(root / p) for p in base.PINNED}, METHODS: base.sha256(root / METHODS)},
              "evidence": "STATIC", "game_executed": False, "queue_modified": False,
              "verdict_proposed": "evidence_for_review"}
    out = root / OUT
    return {out / "intervals.jsonl": text,
            out / "result_187.json": json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            out / "notes_187.md": notes(result)}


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
    r = json.loads(out[args.root / OUT / "result_187.json"])
    print(json.dumps({k: r[k] for k in ("counts", "intervals_by_class", "bytes_by_class", "starts_by_role", "checks")},
                     ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
