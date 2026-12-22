#!/usr/bin/env python3
"""Summary of the three reopened T024 records rebuilt with their deliverables
in the repository (#187): reads each `result_rebuild_187.json` and writes
reports/recon/t024_reopened_deliverables_187.json. The queue is not changed."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
REPORT = "reports/recon/t024_reopened_deliverables_187.json"
RECORDS = {"T024/VTABLE/census": "out/recon/tasks/T024/VTABLE/census",
           "T024/GENERICS/instantiation-identity": "out/recon/tasks/T024/GENERICS/instantiation-identity",
           "T024/GENERICS/invokers-rgctx": "out/recon/tasks/T024/GENERICS/invokers-rgctx"}
TOOLS = {"T024/VTABLE/census": "tools/recon_t024_vtable_census.py",
         "T024/GENERICS/instantiation-identity": "tools/recon_t024_generics_identity.py",
         "T024/GENERICS/invokers-rgctx": "tools/recon_t024_invoker_map.py"}


def build(root):
    records = []
    for task, folder in RECORDS.items():
        r = json.loads((root / folder / "result_rebuild_187.json").read_text(encoding="utf-8"))
        c = r["checks"]
        differ = {k: v for k, v in c["counts_equal_record"].items() if v[0] != v[1]}
        row = {"task": task, "tool": TOOLS[task], "folder": folder,
               "deliverables": {name: {**d, "path": f"{folder}/{name}"} for name, d in r["deliverables"].items()},
               "counts_compared": len(c["counts_equal_record"]), "counts_differing": differ,
               "counts_all_equal": c["counts_all_equal"]}
        if "proven_joins" in c:
            row["proven_joins"] = [c["proven_joins_match"], len(c["proven_joins"])]
        records.append(row)
    return {"schema_version": 1, "issue": 187, "records": records,
            "deliverables_total": sum(len(r["deliverables"]) for r in records),
            "evidence": "STATIC", "game_executed": False, "queue_modified": False,
            "queue_note": "As três tarefas seguem pending: falta a revisão independente dos entregáveis.",
            "verdict_proposed": "evidence_for_review"}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    text = json.dumps(build(args.root), ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    path = args.root / REPORT
    if args.check:
        ok = path.is_file() and path.read_text(encoding="utf-8") == text
        if not ok:
            print(REPORT, file=sys.stderr)
        return 0 if ok else 1
    path.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
