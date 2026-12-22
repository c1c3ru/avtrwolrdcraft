#!/usr/bin/env python3
"""T024/VTABLE/census rebuilt with its deliverables in the repository (#187).

The record was reopened because `vtable_census.jsonl` and
`vtable_slots.jsonl`, which the acceptance requires, were never versioned.
This rebuilds both from the pinned global-metadata.dat and libil2cpp.so:

- every type definition with its vtable (`vtableStart`, `vtable_count`);
- every slot decoded from `vtableMethods` (usage tag in bits 29-31, index in
  bits 1-28): MethodDef slots resolve to the method definition, MethodRef
  slots to the Il2CppMethodSpec in the binary's MetadataRegistration and from
  there to the method definition; anything else is `unknown`;
- the call offset `0x138 + 16 * slot` that IL2CPP code uses to read the slot;
- the native address of MethodDef slots, where metadata_methods.jsonl has one.

Type names come from the nestedTypes table (outer namespace + declaring chain
with '+'), the corrected form of the Onda B residue. The tool checks its
counts against the record's (16,859 types, 16,114 with a vtable, 221,020
slots, 219,605 resolved, 1,415 unknown), the slots of LevelItem the task
cites, the System.Object slots and the versioned interface_offsets.jsonl.

Writes vtable_census.jsonl, vtable_slots.jsonl, result_rebuild_187.json and
notes_rebuild_187.md in out/recon/tasks/T024/VTABLE/census/. The record's
earlier files stay as they are. The queue is not changed.
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t024_il2cpp_tables as tt  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = base.ROOT
OUT = "out/recon/tasks/T024/VTABLE/census"
METADATA = "out/recon/il2cpp/global-metadata.dat"
METHODS = "out/recon/il2cpp/metadata_methods.jsonl"
INTERFACE_OFFSETS = f"{OUT}/interface_offsets.jsonl"
REGISTRATION_COUNTS = {"genericClasses": 13115, "genericInsts": 9494, "genericMethodTable": 75923, "types": 46980,
                       "methodSpecs": 97827, "fieldOffsets": 16859, "typeDefinitionsSizes": 16859}
EXPECTED = {"types_total": 16859, "types_with_vtable": 16114, "types_without_vtable": 745, "slots_total": 221020,
            "slots_resolved": 219605, "slots_unknown": 1415, "interface_offsets_total": 18868}
LEVELITEM_PROOF = {96: None, 97: None, 61: None}  # slots the task cites; names are read, not presumed
OBJECT_SLOTS = ["Equals", "Finalize", "GetHashCode", "ToString"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def method_vaddrs(root):
    out = {}
    with open(root / METHODS, encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if r.get("vaddr"):
                out[r["method_definition_index"]] = r["vaddr"]
    return out


def build(root):
    for p, h in base.PINNED.items():
        if base.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    md = tt.Metadata(root / METADATA)
    names = md.type_names()
    reg = tt.Registration(base.Binary(root / base.SO), REGISTRATION_COUNTS)
    specs = reg.method_specs()
    vaddr = method_vaddrs(root)
    vtable = md.uint32_table("vtableMethods")
    method_cache, method_token = {}, {}

    def method(m):
        if m not in method_cache:
            row = md.method(m)
            dt = row["declaring_type"]
            method_cache[m] = {"method": row["name"], "method_definition_index": m,
                               "method_declaring_type": names[dt] if 0 <= dt < md.typedef_count else None}
            method_token[m] = row["token"]
        return method_cache[m]

    census, slots = [], []
    counts = collections.Counter()
    usage = collections.Counter()
    non_token = 0
    for t in range(md.typedef_count):
        row = md.typedef(t)
        counts["types_total"] += 1
        n = row["vtable_count"]
        if not n:
            counts["types_without_vtable"] += 1
            continue
        counts["types_with_vtable"] += 1
        resolved = unknown = 0
        for k in range(n):
            raw = int(vtable[row["vtable_start"] + k])
            tag, index = tt.decode_usage(raw)
            usage[tt.USAGE_NAMES.get(tag, str(tag))] += 1
            s = {"type_index": t, "slot": k, "raw": f"{raw:#x}", "usage": tt.USAGE_NAMES.get(tag, str(tag))}
            if tag == 3 and 0 <= index < md.method_count:
                s.update(method(index))
                if index in vaddr:
                    s["method_vaddr"] = vaddr[index]
            elif tag == 6 and 0 <= index < len(specs):
                mdi, cls_inst, m_inst = (int(x) for x in specs[index])
                s.update(method(mdi))
                s.update({"method_spec_index": index, "class_inst_index": cls_inst, "method_inst_index": m_inst})
            else:
                s["unknown"] = f"vtableMethods={raw:#x}: uso {tag} ({tt.USAGE_NAMES.get(tag, '?')}) sem método"
            if "unknown" not in s:
                resolved += 1
                if (method_token[s["method_definition_index"]] >> 24) & 0xFF != 0x06:
                    non_token += 1
            else:
                unknown += 1
            slots.append(s)
        counts["slots_total"] += n
        counts["slots_resolved"] += resolved
        counts["slots_unknown"] += unknown
        census.append({"type_index": t, "type": names[t], "token": f"{row['token']:#010x}",
                       "vtable_start": row["vtable_start"], "vtable_count": n, "resolved": resolved,
                       "unknown": unknown, "interface_offsets_count": row["interface_offsets_count"]})
        counts["interface_offsets_total"] += row["interface_offsets_count"]
    checks = check(root, counts, census, slots, names)
    checks["resolved_slots_with_non_methoddef_token"] = non_token
    return census, slots, dict(counts), dict(usage), checks, reg


def check(root, counts, census, slots, names):
    out = {"counts_equal_record": {k: [counts.get(k), v] for k, v in EXPECTED.items()},
           "counts_all_equal": all(counts.get(k) == v for k, v in EXPECTED.items())}
    by_type = collections.defaultdict(dict)
    for s in slots:
        name = names[s["type_index"]]
        if name in ("LevelItem", "PWC.Level.LevelItem", "System.Object"):
            by_type[name][s["slot"]] = s.get("method")
    level = by_type.get("PWC.Level.LevelItem") or by_type.get("LevelItem") or {}
    out["levelitem_slots"] = {str(k): level.get(k) for k in LEVELITEM_PROOF}
    out["levelitem_vtable_count"] = next((c["vtable_count"] for c in census
                                          if c["type"] in ("PWC.Level.LevelItem", "LevelItem")), None)
    obj = by_type.get("System.Object", {})
    out["system_object_slots_0_3"] = [obj.get(k) for k in range(4)]
    out["system_object_slots_ok"] = out["system_object_slots_0_3"] == OBJECT_SLOTS
    io = collections.Counter()
    with open(root / INTERFACE_OFFSETS, encoding="utf-8") as f:
        for line in f:
            io[json.loads(line)["type_index"]] += 1
    mismatched = [c["type_index"] for c in census if io.get(c["type_index"], 0) != c["interface_offsets_count"]]
    out["interface_offsets_file_rows"] = sum(io.values())
    out["interface_offsets_per_type_mismatches"] = len(mismatched)
    return out


def files(root):
    census, slots, counts, usage, checks, reg = build(root)
    out = root / OUT
    census_text = "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in census)
    # compact: one slot per line; the type name is in vtable_census.jsonl (by
    # type_index) and the call offset is 0x138 + 16 * slot
    slots_text = "".join(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"
                         for r in slots)
    result = {
        "schema_version": 1,
        "task": "T024/VTABLE/census",
        "rebuild": "#187 (deliverables versioned)",
        "counts": {**counts, "slots_resolved_pct": round(100 * counts["slots_resolved"] / counts["slots_total"], 2)},
        "usage": usage,
        "checks": checks,
        "metadata_registration": {"address": hex(reg.metadata["address"]),
                                  "methodSpecs": {"count": reg.metadata["methodSpecs"]["count"],
                                                  "pointer": hex(reg.metadata["methodSpecs"]["pointer"])}},
        "deliverables": {"vtable_census.jsonl": {"rows": len(census),
                                                 "sha256": hashlib.sha256(census_text.encode()).hexdigest()},
                         "vtable_slots.jsonl": {"rows": len(slots),
                                                "sha256": hashlib.sha256(slots_text.encode()).hexdigest()}},
        "inputs": {p: sha256(root / p) for p in (base.SO, METADATA, METHODS, INTERFACE_OFFSETS)},
        "evidence": "STATIC",
        "game_executed": False,
        "queue_modified": False,
        "verdict_proposed": "evidence_for_review",
    }
    return {out / "vtable_census.jsonl": census_text, out / "vtable_slots.jsonl": slots_text,
            out / "result_rebuild_187.json": json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            out / "notes_rebuild_187.md": notes(result)}


def notes(r):
    c, k = r["counts"], r["checks"]
    lines = ["# T024/VTABLE/census: reconstrução com os entregáveis versionados (#187)", "",
             "O registro voltou para pendente porque `vtable_census.jsonl` e `vtable_slots.jsonl`, que a "
             "aceitação exige, nunca foram versionados. Esta reconstrução gera os dois a partir do "
             "`global-metadata.dat` e do `libil2cpp.so` fixados (`tools/recon_t024_vtable_census.py`).", "",
             "## Contagens", "",
             "| Contagem | Agora | Registro |", "|---|---:|---:|"]
    for key, (now, rec) in k["counts_equal_record"].items():
        lines.append(f"| {key} | {now} | {rec} |")
    lines += ["", f"Todas iguais: **{'sim' if k['counts_all_equal'] else 'não'}**. Resolvidos "
              f"{c['slots_resolved_pct']}%. Uso por slot: "
              + ", ".join(f"{u} {n}" for u, n in sorted(r["usage"].items())) + ".", "",
              "## Conferências", "",
              f"- `System.Object`, slots 0–3: {', '.join(map(str, k['system_object_slots_0_3']))} "
              f"({'conferem' if k['system_object_slots_ok'] else 'não conferem'}).",
              f"- `LevelItem` (vtable_count {k['levelitem_vtable_count']}): slot 96 = "
              f"`{k['levelitem_slots']['96']}`, 97 = `{k['levelitem_slots']['97']}`, 61 = "
              f"`{k['levelitem_slots']['61']}`.",
              f"- `interface_offsets.jsonl` versionado: {k['interface_offsets_file_rows']} linhas; "
              f"{k['interface_offsets_per_type_mismatches']} tipos com contagem diferente do metadata.",
              f"- Slots resolvidos cujo método não tem token de MethodDef (0x06): "
              f"{k['resolved_slots_with_non_methoddef_token']}.",
              f"- MethodSpecs lidos da MetadataRegistration em {r['metadata_registration']['address']} "
              f"({r['metadata_registration']['methodSpecs']['count']} entradas).", "",
              "## Formato", "",
              "`vtable_census.jsonl`: um tipo com vtable por linha (nome, token, início e tamanho da vtable, "
              "resolvidos, unknown, interface offsets). `vtable_slots.jsonl`: um slot por linha, compacto; o "
              "nome do tipo vem do censo pelo `type_index` e o deslocamento de chamada é `0x138 + 16 * slot`. "
              "Slot sem método traz o campo `unknown`.", "",
              "## Limites", "",
              "Slots `MethodRef` apontam para a especificação genérica; o endereço nativo dela é trabalho de "
              "`T024/GENERICS/instantiation-identity`. Os 1.415 `unknown` têm `vtableMethods = 0x1` (uso 0, "
              "sem método): ficam `unknown`, sem nome presumido. Evidência STATIC, `game_executed=false`. "
              "A tarefa segue `pending` até revisão independente.", ""]
    return "\n".join(lines)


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
    result = json.loads(out[args.root / OUT / "result_rebuild_187.json"])
    print(json.dumps({"counts_all_equal": result["checks"]["counts_all_equal"],
                      "checks": {k: v for k, v in result["checks"].items() if k != "counts_equal_record"}},
                     ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
