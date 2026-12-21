#!/usr/bin/env python3
"""Cross-check `done` queue records that have `owner: null` (#187), read-only.

The queue validator stopped requiring `owner` on done records (decision D-R1 in
tools/recon_queue.py): batches built outside `Queue.claim()` never set it.
Issue #187 asks to reconcile those records by crossing attempts, claims and
reviews, to list divergences and NOT to fill authorship by inference.

This tool therefore never writes to the queue. For each done record without
owner it records:
- the attempt owners (batch identifiers written by the queue);
- the claim.json referenced in evidence_refs: present, hash match, `task`
  field equal to the record id, and its `worker` string;
- the reviewer, and whether it differs from every attempt owner and from the
  claim worker (the independence property the validator still enforces);
- whether every evidence_ref file exists with the recorded SHA-256.

It also lists done records with no evidence_refs at all, which
`recon_queue.py verify` rejects, with the current hash of their declared
outputs so a person can decide how to restore the references.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

INDEX = "reports/recon/tasks/_index.json"
OUTPUT = "reports/recon/queue_owner_null_reconciliation.json"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check_ref(root, ref):
    path = root / ref["path"]
    if not path.is_file():
        return "missing"
    return "ok" if sha256(path) == ref["sha256"] else "hash_mismatch"


def reconcile_record(root, task):
    """Return the audit row for one done record with owner null."""
    attempt_owners = sorted({a["owner"] for a in task["attempts"]})
    refs = task["evidence_refs"]
    ref_status = {r["path"]: check_ref(root, r) for r in refs}
    claim_refs = [r for r in refs if r["path"].endswith("/claim.json")]
    review = task.get("review") or {}
    reviewer = review.get("reviewer")
    row = {
        "id": task["id"],
        "attempt_owners": attempt_owners,
        "reviewer": reviewer,
        "evidence_refs": len(refs),
        "evidence_bad": sorted(p for p, s in ref_status.items() if s != "ok"),
        "claim": None,
        "divergences": [],
    }
    if len(claim_refs) > 1:
        row["divergences"].append("more than one claim.json in evidence_refs")
    if claim_refs:
        ref = claim_refs[0]
        claim = {"path": ref["path"], "status": ref_status[ref["path"]]}
        if claim["status"] != "missing":
            data = json.loads((root / ref["path"]).read_text(encoding="utf-8"))
            claim["worker"] = data.get("worker")
            claim["task"] = data.get("task")
            claim["queue_modified"] = data.get("queue_modified")
            if data.get("task") != task["id"]:
                row["divergences"].append("claim task differs from record id")
            if not isinstance(data.get("worker"), str) or not data["worker"]:
                row["divergences"].append("claim has no worker")
            elif data["worker"] in attempt_owners:
                row["divergences"].append("claim worker equals attempt owner")
            else:
                row["divergences"].append("claim worker differs from attempt owner")
        row["claim"] = claim
    else:
        row["divergences"].append("no claim.json in evidence_refs")
    if row["evidence_bad"]:
        row["divergences"].append("evidence file missing or hash mismatch")
    people = set(attempt_owners) | ({row["claim"]["worker"]} if row["claim"] and row["claim"].get("worker") else set())
    row["reviewer_independent"] = bool(reviewer) and reviewer not in people
    if not row["reviewer_independent"]:
        row["divergences"].append("reviewer not distinct from author")
    return row


HEX64 = re.compile(r"\b[0-9a-f]{64}\b")


def no_evidence_row(root, task):
    """Describe a done/review record with no evidence_refs, without fixing it.

    For each declared output and each file in the task folder it gives the
    current SHA-256 and whether that hash is quoted in a review*/rereview*
    JSON of the same folder. A quoted hash ties the file to what a reviewer
    saw; an unquoted one does not, so it cannot be restored blindly.
    """
    folder = root / "out/recon/tasks" / task["id"]
    quoted = set()
    files = sorted(p for p in folder.iterdir() if p.is_file()) if folder.is_dir() else []
    for p in files:
        if "review" in p.name and p.suffix == ".json":
            quoted |= set(HEX64.findall(p.read_text(encoding="utf-8", errors="replace")))
    declared = set(task.get("outputs") or [])
    rows = []
    for path in sorted(declared | {str(p.relative_to(root)) for p in files}):
        p = root / path
        digest = sha256(p) if p.is_file() else None
        rows.append({"path": path, "declared_output": path in declared, "sha256": digest,
                     "hash_quoted_by_review_file": digest in quoted if digest else False})
    return {"id": task["id"], "state": task["state"],
            "reviewer": (task.get("review") or {}).get("reviewer"),
            "review_has_evidence_refs": bool((task.get("review") or {}).get("evidence_refs")),
            "declared_outputs_missing": sorted(r["path"] for r in rows
                                               if r["declared_output"] and r["sha256"] is None),
            "files": rows}


def build(root):
    index_path = root / INDEX
    # Raw read on purpose: recon_queue.load_shard() validates each record and
    # refuses the whole queue when one done record has no evidence_refs, which
    # is exactly one of the gaps this report has to show.
    index = json.loads(index_path.read_text(encoding="utf-8"))
    merged = {"tasks": []}
    for shard_id in sorted(index["shards"]):
        shard = json.loads((root / index["shards"][shard_id]["path"]).read_text(encoding="utf-8"))
        merged["tasks"].extend(shard["tasks"])
    rows, missing_evidence = [], []
    for task in merged["tasks"]:
        if task["state"] not in {"done", "review"}:
            continue
        if not task["evidence_refs"]:
            missing_evidence.append(no_evidence_row(root, task))
        if task["state"] == "done" and task.get("owner") is None and task["evidence_refs"]:
            rows.append(reconcile_record(root, task))
        elif task["state"] == "done" and task.get("owner") is None:
            rows.append({"id": task["id"], "attempt_owners": sorted({a["owner"] for a in task["attempts"]}),
                         "reviewer": (task.get("review") or {}).get("reviewer"),
                         "evidence_refs": 0, "evidence_bad": [], "claim": None,
                         "reviewer_independent": None,
                         "divergences": ["no evidence_refs (see records_without_evidence)"]})
    by_parent, by_divergence = {}, {}
    for row in rows:
        parent = row["id"].split("/", 1)[0]
        by_parent[parent] = by_parent.get(parent, 0) + 1
        for d in row["divergences"]:
            by_divergence[d] = by_divergence.get(d, 0) + 1
    return {
        "schema": "queue-owner-null-reconciliation/1",
        "issue": 187,
        "queue_revision": index["revision"],
        "writes_queue": False,
        "assigns_owner": False,
        "summary": {
            "done_owner_null": len(rows),
            "by_parent": dict(sorted(by_parent.items())),
            "by_divergence": dict(sorted(by_divergence.items())),
            "reviewer_not_independent": sum(1 for r in rows if r["reviewer_independent"] is False),
            "records_without_evidence": len(missing_evidence),
        },
        "records_without_evidence": missing_evidence,
        "records": rows,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output", default=OUTPUT)
    parser.add_argument("--check", action="store_true", help="fail if the committed report is stale")
    args = parser.parse_args(argv)
    report = build(args.root)
    text = json.dumps(report, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    out = args.root / args.output
    if args.check:
        if not out.is_file() or out.read_text(encoding="utf-8") != text:
            print(f"stale: {args.output}", file=sys.stderr)
            return 1
        return 0
    out.write_text(text, encoding="utf-8")
    print(json.dumps(report["summary"], ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
