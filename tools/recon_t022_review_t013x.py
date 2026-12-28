#!/usr/bin/env python3
"""T022/REVIEW/T013-X: independent review of the T013 x T022 cross-check (R5).

Recomputes, from the three T001 APK payloads and nothing else:

- the SHA-256 and size of each APK, checked against baseline.json;
- every ZIP entry (path, index, method, size, CRC, SHA-256 of the
  decompressed content), checked against the T013 inventory, with the local
  header offset that the inventory does not record;
- the two T022 inputs (libil2cpp.so, global-metadata.dat) and the 5 ELFs,
  checked against baseline.json `selected_members` and the pinned files;
- the counts 201 / 78 / 123, entry_kinds and the repeated-payload groups.

Then it gives a verdict per item R5.1-R5.5 (accept / accept-partial /
pending), without widening the scope to the parent T022. It does not reopen
UnityFS or reclassify the unknown entries (that is T022/UNKNOWN/ZIP-123).
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import sys
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = base.ROOT
OUT = "out/recon/tasks/T022/REVIEW/T013-X"
INVENTORY = "reports/recon/t013_apk_members_full.json"
BASELINE = "reports/recon/baseline.json"
WORKER_C = "out/recon/tasks/T022/reconciliation/work/worker-c-t013-gaps"
INPUT_REFS = {
    INVENTORY: "226f0151407c78011ac88c8b41a606937e2763a6cadee6e084af6e1311e0e556",
    BASELINE: "4d38fac01457cca71127a285223c09dde8c169ecc649976c3097967c4d77e51b",
    WORKER_C + "/result.json": "abfa5f3486b3ace99c9b3abaee9b9c2f78cf60cf574b9a4d8e8510847e63b679",
    WORKER_C + "/notes.md": "f69f900c2b1a35ad631cae1855961d0bc5c1d9f42efadb67fc885f488ae385b5",
}
T022_INPUTS = {
    "libil2cpp.so": ("split_config.arm64_v8a.apk", 2, "lib/arm64-v8a/libil2cpp.so", "out/recon/il2cpp/libil2cpp.so"),
    "global-metadata.dat": ("base.apk", 36, "assets/bin/Data/Managed/Metadata/global-metadata.dat",
                            "out/recon/il2cpp/global-metadata.dat"),
}
EXPECTED = {"apks": 3, "zip_entries": 201, "classified": 78, "unknown": 123, "elfs": 5, "elf_bytes": 95076360}
ZIP_123 = "out/recon/tasks/T022/UNKNOWN/ZIP-123/result_187.json"
CHUNK = 1 << 22


def sha_stream(f):
    h, n = hashlib.sha256(), 0
    while True:
        block = f.read(CHUNK)
        if not block:
            return h.hexdigest(), n
        h.update(block)
        n += len(block)


def apk_records(baseline):
    """APK name -> (bytes, sha256) from baseline.json `apks`."""
    return {Path(a["path"]).name: (a["bytes"], a["sha256"]) for a in baseline["apks"]}


def selected_members(baseline):
    out = {}
    for a in baseline["apks"]:
        for m in a.get("selected_members", []):
            out[(Path(a["path"]).name, m["name"])] = m
    return out


def rehash_apk(path, members):
    """Re-hash every entry of one APK; compare with the inventory rows."""
    with open(path, "rb") as f:
        apk_sha, apk_bytes = sha_stream(f)
    rows, divergences = [], []
    with zipfile.ZipFile(path) as z:
        infos = z.infolist()
        by_index = {m["index"]: m for m in members}
        for index, info in enumerate(infos):
            with z.open(info) as f:  # zipfile checks the CRC at the end of the stream
                sha, size = sha_stream(f)
            row = {"index": index, "path": info.filename, "bytes": size, "compressed_bytes": info.compress_size,
                   "crc32": f"{info.CRC:08x}", "zip_method": info.compress_type, "sha256": sha,
                   "local_header_offset": info.header_offset}
            inv = by_index.get(index)
            if inv is None:
                divergences.append({"index": index, "field": "missing_in_inventory"})
            else:
                for key in ("path", "bytes", "compressed_bytes", "crc32", "zip_method", "sha256"):
                    if inv[key] != row[key]:
                        divergences.append({"index": index, "field": key, "inventory": inv[key], "rehash": row[key]})
                row["kind"] = inv.get("kind")
            rows.append(row)
        for index in sorted(set(by_index) - set(range(len(infos)))):
            divergences.append({"index": index, "field": "missing_in_apk"})
    return {"sha256": apk_sha, "bytes": apk_bytes, "entries": len(rows)}, rows, divergences


def build(root):
    refs = {p: base.sha256(root / p) for p in INPUT_REFS}
    baseline = json.loads((root / BASELINE).read_text(encoding="utf-8"))
    inventory = json.loads((root / INVENTORY).read_text(encoding="utf-8"))
    expected_apks = apk_records(baseline)
    apks, entries, divergences = {}, [], []
    for a in inventory["apks"]:
        name = a["name"]
        summary, rows, div = rehash_apk(root / "apk" / name, a["members"])
        want_bytes, want_sha = expected_apks[name]
        summary.update(baseline_bytes=want_bytes, baseline_sha256=want_sha,
                       inventory_sha256=a["expected_sha256"], inventory_members=a["expected_member_count"],
                       matches=summary["sha256"] == want_sha == a["expected_sha256"]
                       and summary["bytes"] == want_bytes and summary["entries"] == a["expected_member_count"])
        apks[name] = summary
        entries += [{"apk": name, **r} for r in rows]
        divergences += [{"apk": name, **d} for d in div]
    return refs, baseline, inventory, apks, entries, divergences


def review(root, refs, baseline, inventory, apks, entries, divergences):
    selected = selected_members(baseline)
    by_key = {(e["apk"], e["index"]): e for e in entries}
    inputs = {}
    for label, (apk, index, path, pinned) in T022_INPUTS.items():
        e = by_key[(apk, index)]
        sel = selected.get((apk, path), {})
        pinned_sha = base.sha256(root / pinned) if (root / pinned).is_file() else None
        inputs[label] = {"apk": apk, "index": index, "path": e["path"], "bytes": e["bytes"], "sha256": e["sha256"],
                         "local_header_offset": e["local_header_offset"], "baseline_sha256": sel.get("sha256"),
                         "pinned_file_sha256": pinned_sha,
                         "matches": e["path"] == path and e["sha256"] == sel.get("sha256") == pinned_sha}
    elfs = [e for e in entries if e["kind"] == "elf"]
    elf_rows = []
    for e in elfs:
        sel = selected.get((e["apk"], e["path"]), {})
        elf_rows.append({"apk": e["apk"], "index": e["index"], "path": e["path"], "bytes": e["bytes"],
                         "sha256": e["sha256"], "baseline_sha256": sel.get("sha256"),
                         "matches": e["sha256"] == sel.get("sha256")})
    kinds = collections.Counter(e["kind"] for e in entries)
    groups = collections.defaultdict(list)
    for e in entries:
        groups[e["sha256"]].append([e["apk"], e["index"]])
    repeated = {k: v for k, v in sorted(groups.items()) if len(v) > 1}
    counts = {"apks": len(apks), "zip_entries": len(entries), "classified": len(entries) - kinds["unknown"],
              "unknown": kinds["unknown"], "elfs": len(elfs), "elf_bytes": sum(e["bytes"] for e in elfs)}
    unknown_bytes = sum(e["bytes"] for e in entries if e["kind"] == "unknown")
    datapack = next(e for e in entries if e["path"] == "assets/bin/Data/datapack.unity3d")
    checks = {
        "input_refs_match": {p: refs[p] == h for p, h in INPUT_REFS.items()},
        "apks_match_baseline": {n: a["matches"] for n, a in apks.items()},
        "entries_match_inventory": not divergences,
        "t022_inputs_match": {k: v["matches"] for k, v in inputs.items()},
        "elfs_match_baseline": all(r["matches"] for r in elf_rows) and len(elf_rows) == len(
            [k for k in selected if k[1].endswith(".so")]),
        "counts_equal_proposal": {k: [counts[k], v] for k, v in EXPECTED.items()},
        "counts_all_equal": all(counts[k] == v for k, v in EXPECTED.items()),
        "entry_kinds_equal_inventory": dict(sorted(kinds.items())) == inventory["entry_kinds"],
        "repeated_payloads_equal_inventory": {k: v for k, v in repeated.items()} == inventory["duplicate_payloads"],
        "unknown_bytes": unknown_bytes,
    }
    zip123 = json.loads((root / ZIP_123).read_text(encoding="utf-8")) if (root / ZIP_123).is_file() else None
    verdicts = verdict_table(checks, apks, inputs, datapack, zip123)
    return {"inputs": inputs, "elfs": elf_rows, "counts": counts, "entry_kinds": dict(sorted(kinds.items())),
            "repeated_payload_groups": len(repeated), "datapack_member": {k: datapack[k] for k in (
                "apk", "index", "bytes", "sha256", "crc32", "local_header_offset")},
            "checks": checks, "divergences": divergences, "verdicts": verdicts}


def verdict_table(checks, apks, inputs, datapack, zip123):
    ok_refs = all(checks["input_refs_match"].values())
    r51 = "accept" if all(checks["t022_inputs_match"].values()) and ok_refs else "pending"
    r52 = "accept" if all(checks["apks_match_baseline"].values()) and checks["entries_match_inventory"] else "pending"
    r53 = "accept" if checks["elfs_match_baseline"] and checks["entry_kinds_equal_inventory"] else "pending"
    r54_basis = ["123 entradas unknown e 212.009.370 bytes recontados a partir dos APKs",
                 "conteúdo de cada uma re-hashado e igual ao inventário"]
    if zip123:
        r54_basis.append(f"T022/UNKNOWN/ZIP-123 (main) leu as 123 pela estrutura: {zip123['counts']['no_code']} sem "
                         f"código, {zip123['counts']['unknown']} unknown; esta revisão não reclassifica")
    r54 = "accept-partial" if checks["counts_all_equal"] and checks["entries_match_inventory"] else "pending"
    r55 = "accept-partial" if apks["split_UnityDataAssetPack.apk"]["matches"] and datapack["sha256"] else "pending"
    return {
        "R5.1": {"verdict": r51, "item": "Os 2 insumos do T022 ancorados no inventário físico",
                 "basis": [f"{k}: re-hash do membro {v['apk']}#{v['index']} = baseline = arquivo fixado"
                           for k, v in inputs.items()]},
        "R5.2": {"verdict": r52, "item": "Os 3 APKs inventariados (201/201)",
                 "basis": ["SHA-256 e tamanho dos 3 APKs re-hashados e iguais ao baseline T001",
                           "as 201 entradas re-hashadas, com CRC conferido, iguais ao inventário",
                           "a ressalva anterior (datapack sem re-hash local) está resolvida: o payload de "
                           "1.537.516.203 bytes foi re-hashado"]},
        "R5.3": {"verdict": r53, "item": "Os 5 ELFs e o metadata",
                 "basis": ["os 5 ELFs re-hashados e iguais ao baseline (selected_members)",
                           "entry_kinds recontado e igual ao inventário"]},
        "R5.4": {"verdict": r54, "item": "As 123 entradas unknown", "basis": r54_basis,
                 "residue": "a ausência de código não é certificada por esta revisão; o resíduo fica com o ZIP-123 "
                            "(20 unknown com registro próprio)"},
        "R5.5": {"verdict": r55, "item": "O datapack",
                 "basis": ["identidade do APK e do membro datapack.unity3d re-hashada de forma independente "
                           f"({datapack['bytes']} bytes, SHA-256 {datapack['sha256'][:16]}…)"],
                 "residue": "o conteúdo interno do UnityFS e a relação com código não são certificados aqui "
                            "(fora do escopo da revisão)"},
    }


def notes(result):
    k, c = result["checks"], result["counts"]
    lines = ["# T022/REVIEW/T013-X: revisão independente do cruzamento T013 × T022 (#187)", "",
             "Re-hash a partir dos 3 payloads dos APKs do T001 (`tools/recon_t022_review_t013x.py`).", "",
             "## Contagens", "", "| Contagem | Agora | Proposta |", "|---|---:|---:|"]
    for key, (now, want) in k["counts_equal_proposal"].items():
        lines.append(f"| {key} | {now} | {want} |")
    lines += ["", f"Divergências entre o re-hash e o inventário: **{len(result['divergences'])}**.", "",
              "## Veredito por item", "", "| Item | Veredito |", "|---|---|"]
    for item, v in result["verdicts"].items():
        lines.append(f"| {item} — {v['item']} | **{v['verdict']}** |")
    lines += ["", "## Limites", "",
              "Não certifica os gaps R6, o pai T022 nem conteúdo interno de UnityFS ou asset. Evidência STATIC, "
              "`game_executed=false`. A tarefa segue `pending` até a decisão sobre a fila.", ""]
    return "\n".join(lines)


def files(root):
    refs, baseline, inventory, apks, entries, divergences = build(root)
    result = review(root, refs, baseline, inventory, apks, entries, divergences)
    text = "".join(json.dumps(e, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n" for e in entries)
    out = {"schema_version": 1, "task": "T022/REVIEW/T013-X", "apks": apks, **result,
           "input_refs_rehash": refs,
           "deliverables": {"rehash_entries.jsonl": {"rows": len(entries),
                                                      "sha256": hashlib.sha256(text.encode()).hexdigest()}},
           "evidence": "STATIC", "game_executed": False, "queue_modified": False,
           "verdict_proposed": "evidence_for_review"}
    d = root / OUT
    return {d / "rehash_entries.jsonl": text,
            d / "result_187.json": json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            d / "notes_187.md": notes(out)}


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
    print(json.dumps({k: r[k] for k in ("apks", "counts", "checks", "verdicts")}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
