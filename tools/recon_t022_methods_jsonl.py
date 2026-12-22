#!/usr/bin/env python3
"""T022/METHODS-JSONL: the canonical methods.jsonl (#187).

One line per MethodDef (120,743), built from the pinned libil2cpp.so and
global-metadata.dat only, through the same joins as the T024 invoker map:
CodeRegistration.codeGenModules -> module by image name -> methodPointers[i]
for `mdi = first method of the image + i` (pointers resolved through the
R_AARCH64_RELATIVE relocations).

The proposal was blocked on two local files (metadata_methods.jsonl,
assembly_csharp_methods.jsonl) that are not in the repository. They are not
inputs here: the tool derives everything from the pinned pair, which
tools/recon_il2cpp.py bootstraps from the APK, and uses the two files only as
a cross-check when they are present (their SHA-256 must match the proposal's).

Dedupe by start address: the line with the lowest method definition index at
a start is canonical (`pointer_status: start`, `aliases` = the other indexes
there); the others carry `pointer_status: alias` and `alias_of`, with no
address of their own, so no address repeats outside `aliases`. A null
pointer is `pointer_status: null`. No line claims a body extent.
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t024_generics_identity as gi  # noqa: E402
import recon_t024_il2cpp_tables as tt  # noqa: E402
import recon_t024_invoker_map as im  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = base.ROOT
OUT = "out/recon/tasks/T022/METHODS-JSONL"
REVIEW = "reports/recon/review_navigation_wave2.json"
CROSS = {"out/recon/il2cpp/metadata_methods.jsonl": "7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb",
         "out/recon/il2cpp/assembly_csharp_methods.jsonl":
         "30dbb43d44e8e984d1382c3afd6511c8ff09ecca99b1f78ec88896ad59da13d8"}
EXPECTED = {"lines": 120743, "assembly_csharp": 36421, "assembly_csharp_non_null_unique_starts": 35831,
            "assembly_csharp_null": 590, "null_total": 10336}
PILOTS = ["0x060054ef", "0x060056fe", "0x060056ff", "0x06005708", "0x06006081"]
GAME_IMAGE = "Assembly-CSharp.dll"


def file_offset(binary, va):
    for vaddr, off, size, _ in binary.segs:
        if vaddr <= va < vaddr + size:
            return va - vaddr + off
    return None


def build(root):
    for p, h in base.PINNED.items():
        if base.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    md = tt.Metadata(root / gi.METADATA)
    names = md.type_names()
    binary = base.Binary(root / base.SO)
    reg = tt.Registration(binary, gi.REGISTRATION_COUNTS)
    rel = reg.rel
    code = gi.find_code_registration(binary, rel)
    at = code["genericMethodPointersCount_at"]
    module_count = struct.unpack("<Q", binary.read(at + 104, 8))[0]
    modules_ptr = rel.get(at + 112)
    images = im.image_ranges(md)

    rows = {}
    for slot in range(module_count):
        module = rel.get(modules_ptr + 8 * slot)
        image = im.c_string(binary, rel.get(module))
        n = struct.unpack("<I", binary.read(module + 8, 4))[0]
        pointers = rel.get(module + 16)
        first = images[image]["first"]
        for i in range(n):
            mdi = first + i
            m = md.method(mdi)
            ptr = rel.get(pointers + 8 * i, 0) if pointers else 0
            rows[mdi] = {"method_definition_index": mdi, "image": image,
                         "declaring_type": names[m["declaring_type"]], "name": m["name"],
                         "token": f"{m['token'] & 0xffffffff:#010x}", "parameter_count": m["parameter_count"],
                         "_ptr": ptr}
    return assign_starts(rows, lambda ptr: (file_offset(binary, ptr), binary.read(ptr, 16)))


def assign_starts(rows, locate):
    """rows: mdi -> row with `_ptr` (0 = null). The lowest index at each start
    is canonical; `locate(ptr)` gives (file offset, first 16 bytes)."""
    by_start = collections.defaultdict(list)
    for mdi, r in rows.items():
        if r["_ptr"]:
            by_start[r["_ptr"]].append(mdi)
    lines = []
    for mdi in sorted(rows):
        r = dict(rows[mdi])
        ptr = r.pop("_ptr")
        r["body_extent"] = "not_claimed"
        if not ptr:
            r["pointer_status"] = "null"
        else:
            group = sorted(by_start[ptr])
            if group[0] == mdi:
                off, head = locate(ptr)
                r.update({"pointer_status": "start", "vaddr": hex(ptr), "file_offset": hex(off),
                          "first_16_bytes": head.hex(), "aliases": group[1:]})
            else:
                r.update({"pointer_status": "alias", "alias_of": group[0]})
        lines.append(r)
    return lines


def reconcile(root, lines):
    counts = collections.Counter()
    starts = collections.Counter()
    game_starts = set()
    for r in lines:
        game = r["image"] == GAME_IMAGE
        counts["lines"] += 1
        counts["assembly_csharp"] += game
        counts["null_total"] += r["pointer_status"] == "null"
        counts["assembly_csharp_null"] += game and r["pointer_status"] == "null"
        counts["starts"] += r["pointer_status"] == "start"
        counts["aliases"] += r["pointer_status"] == "alias"
        if r["pointer_status"] == "start":
            starts[r["vaddr"]] += 1
            if game:
                game_starts.add(r["vaddr"])
    canon = {r["method_definition_index"]: r for r in lines}
    counts["assembly_csharp_non_null_unique_starts"] = len(
        {canon[r["alias_of"]]["vaddr"] if r["pointer_status"] == "alias" else r.get("vaddr")
         for r in lines if r["image"] == GAME_IMAGE and r["pointer_status"] != "null"})
    counts["duplicate_addresses_outside_aliases"] = sum(1 for v in starts.values() if v > 1)
    counts["lines_claiming_body_extent"] = sum(1 for r in lines if r["body_extent"] != "not_claimed")
    checks = {"counts_equal_proposal": {k: [counts.get(k, 0), v] for k, v in EXPECTED.items()},
              "counts_all_equal": all(counts.get(k, 0) == v for k, v in EXPECTED.items())}
    review = json.loads((root / REVIEW).read_text(encoding="utf-8"))
    pilots = {p["token"]: p for p in review["structural_index_checks"]["pilot_methods"]}
    by_token = {r["token"]: r for r in lines if r["image"] == GAME_IMAGE}
    pilot_rows = []
    for tok in PILOTS:
        want, got = pilots.get(tok, {}), by_token.get(tok, {})
        pilot_rows.append({"token": tok, "method": f"{got.get('declaring_type')}.{got.get('name')}",
                           "match": all(got.get(k) == want.get(k) for k in ("vaddr", "file_offset", "first_16_bytes"))
                           and bool(want)})
    checks["pilots"] = pilot_rows
    checks["pilots_match"] = sum(p["match"] for p in pilot_rows)
    cross = {}
    for path, sha in CROSS.items():
        p = root / path
        if not p.is_file():
            cross[path] = {"present": False}
            continue
        entry = {"present": True, "sha256_equal": base.sha256(p) == sha, "rows": 0, "vaddr_differs": 0,
                 "first_16_bytes_checked": 0, "first_16_bytes_differs": 0}
        with open(p, encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                entry["rows"] += 1
                mine = canon.get(r["method_definition_index"])
                if mine is None:
                    entry["vaddr_differs"] += 1
                    continue
                va = mine.get("vaddr") or (canon[mine["alias_of"]]["vaddr"] if mine["pointer_status"] == "alias" else None)
                if (r.get("vaddr") or None) != va:
                    entry["vaddr_differs"] += 1
                if r.get("first_16_bytes") and mine.get("first_16_bytes"):
                    entry["first_16_bytes_checked"] += 1
                    entry["first_16_bytes_differs"] += r["first_16_bytes"] != mine["first_16_bytes"]
        cross[path] = entry
    checks["cross_check_local_files"] = cross
    return dict(counts), checks


def notes(result):
    c, k = result["counts"], result["checks"]
    lines = ["# T022/METHODS-JSONL: methods.jsonl canônico (#187)", "",
             "Uma linha por MethodDef, gerada só do `libil2cpp.so` e do `global-metadata.dat` fixados "
             "(`tools/recon_t022_methods_jsonl.py`). Os dois arquivos locais que bloqueavam a proposta "
             "(`metadata_methods.jsonl`, `assembly_csharp_methods.jsonl`) não são entrada: servem só de "
             "conferência quando existem.", "",
             "## Contagens da proposta", "", "| Contagem | Agora | Proposta |", "|---|---:|---:|"]
    for key, (now, want) in k["counts_equal_proposal"].items():
        lines.append(f"| {key} | {now} | {want} |")
    lines += ["", f"Todas iguais: **{'sim' if k['counts_all_equal'] else 'não'}**.", "",
              f"- Endereços de início canônicos: {c['starts']}; linhas `alias`: {c['aliases']}; endereços "
              f"repetidos fora de `aliases`: {c['duplicate_addresses_outside_aliases']}. Neste build nenhum "
              "par de MethodDefs aponta para o mesmo início de código, então o campo `aliases` fica vazio em "
              "todas as linhas.",
              f"- Linhas que afirmam extensão de corpo: {c['lines_claiming_body_extent']}.",
              f"- Pilotos da revisão (endereço, deslocamento no arquivo, 16 primeiros bytes): "
              f"{k['pilots_match']} de {len(k['pilots'])} iguais.", ""]
    for path, e in k["cross_check_local_files"].items():
        if e["present"]:
            lines.append(f"- `{path}`: SHA-256 {'igual' if e['sha256_equal'] else 'diferente'} ao da proposta; "
                         f"{e['rows']} linhas, endereço diferente em {e['vaddr_differs']}"
                         + (f"; 16 primeiros bytes conferidos em {e['first_16_bytes_checked']}, diferentes em "
                            f"{e['first_16_bytes_differs']}" if e["first_16_bytes_checked"] else "") + ".")
        else:
            lines.append(f"- `{path}`: ausente nesta cópia; conferência não feita.")
    lines += ["", "## Formato", "",
              "- `pointer_status: start`: linha canônica do endereço (menor índice de método ali), com "
              "`vaddr`, `file_offset`, `first_16_bytes` e `aliases` (os outros índices no mesmo endereço).",
              "- `pointer_status: alias`: mesmo código de outra linha; `alias_of` dá o índice canônico.",
              "- `pointer_status: null`: sem ponteiro no módulo (a classificação dos nulos é "
              "T022/UNKNOWN/NULLPTR-ALL).",
              "- `body_extent: not_claimed` em todas as linhas.", "",
              "## Limites", "",
              "Não certifica extensão de corpo, semântica nem alvos de chamadas indiretas. Evidência STATIC, "
              "`game_executed=false`. A tarefa segue `pending` até a revisão independente.", ""]
    return "\n".join(lines)


def files(root):
    lines = build(root)
    counts, checks = reconcile(root, lines)
    text = "".join(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n" for r in lines)
    result = {"schema_version": 1, "task": "T022/METHODS-JSONL", "counts": counts, "checks": checks,
              "deliverables": {"methods.jsonl": {"rows": len(lines),
                                                 "sha256": hashlib.sha256(text.encode()).hexdigest()}},
              "inputs": {p: base.sha256(root / p) for p in base.PINNED},
              "evidence": "STATIC", "game_executed": False, "queue_modified": False,
              "verdict_proposed": "evidence_for_review"}
    out = root / OUT
    return {out / "methods.jsonl": text,
            out / "result_187.json": json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            out / "notes_187.md": notes(result)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    out = files(args.root)
    if args.check:
        # the local cross-check files may be absent on another checkout; compare only the deliverable
        path = args.root / OUT / "methods.jsonl"
        ok = path.is_file() and path.read_text(encoding="utf-8") == out[path]
        if not ok:
            print(path, file=sys.stderr)
        return 0 if ok else 1
    for p, t in out.items():
        p.write_text(t, encoding="utf-8")
    r = json.loads(out[args.root / OUT / "result_187.json"])
    print(json.dumps({"counts": r["counts"], "all_equal": r["checks"]["counts_all_equal"],
                      "pilots": r["checks"]["pilots_match"], "cross": r["checks"]["cross_check_local_files"]},
                     ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
