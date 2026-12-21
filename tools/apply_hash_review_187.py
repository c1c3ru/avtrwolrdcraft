#!/usr/bin/env python3
"""Apply the #187 re-review to the queue: one-off maintenance step.

Decision recorded in #187 (user, 2026-12-21): the 6 records accepted by
`tools/review_t023_t024_evidence_187.py` get their evidence restored with the
hashes that review quoted; the 4 records whose required deliverables are not
versioned go back to `pending`.

The queue tool cannot do this itself, because `load_shard()` refuses the T023
and T024 shards while any done record lacks evidence. So this script reads
the shards raw, applies the changes, runs the tool's full validation
(`recon_queue.validate`) on the merged view and writes through
`write_shard`/`write_index`, one revision and one history entry per record.
Before writing it checks that every quoted hash still matches the file.
"""
import argparse
import copy
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import recon_queue as q  # noqa: E402
import review_t023_t024_evidence_187 as rv  # noqa: E402

INDEX = "reports/recon/tasks/_index.json"
ACTOR = rv.REVIEWER


def load_raw(root):
    index = json.loads((root / INDEX).read_text(encoding="utf-8"))
    shards = {s: json.loads((root / e["path"]).read_text(encoding="utf-8")) for s, e in index["shards"].items()}
    parents, children = [], []
    for s in sorted(shards):
        for t in shards[s]["tasks"]:
            (parents if t.get("parent_id") is None else children).append(t)
    keys = ("kind", "layout", "source_doc", "source_doc_sha256", "target", "milestones",
            "initial_state_policy", "expansion_required", "root", "revision", "seed_sha256", "history")
    merged = {"schema_version": 2, **{k: copy.deepcopy(index[k]) for k in keys},
              "tasks": parents + children}
    if "control" in index:
        merged["control"] = copy.deepcopy(index["control"])
    return index, shards, merged


def plan(root, merged, now):
    by_id = {t["id"]: t for t in merged["tasks"]}
    changes = []
    for task_id in rv.ACCEPT_ORDER + sorted(rv.MISSING):
        task = by_id[task_id]
        if task["state"] != "done" or task["evidence_refs"]:
            raise SystemExit(f"{task_id}: expected done without evidence, found {task['state']}")
        review_path = root / rv.TASKS / task_id / rv.OUT_NAME
        review = json.loads(review_path.read_text(encoding="utf-8"))
        previous = task.get("review") or {}
        if task_id in rv.MISSING:
            if review["verdict"] != "not_accepted":
                raise SystemExit(f"{task_id}: review verdict {review['verdict']}")
            note = ("#187: re-revisão independente não aceitou o registro porque o entregável exigido pela "
                    "acceptance não está versionado (" + ", ".join(review["missing_deliverables"]) + "). "
                    "Por decisão do usuário volta para pending; o trabalho precisa ser refeito com os "
                    f"arquivos no repositório. Parecer anterior: {previous.get('reviewer')} "
                    "(accept, sem evidence_refs). Ver " + str(review_path.relative_to(root)) + ".")
            task["attempts"][-1].update(reopened_at=now, reopen_actor=ACTOR, reopen_note=note)
            task.update(state="pending", review=None, evidence_refs=[], next_action=note)
            changes.append(("reopen", task_id))
            continue
        if review["verdict"] != "accept":
            raise SystemExit(f"{task_id}: review verdict {review['verdict']}")
        refs = review["evidence_refs"] + [{"path": str(review_path.relative_to(root)),
                                           "sha256": rv.sha256(review_path)}]
        for ref in refs:
            if rv.sha256(root / ref["path"]) != ref["sha256"]:
                raise SystemExit(f"{task_id}: {ref['path']} changed since the review")
        if ACTOR in {a["owner"] for a in task["attempts"]}:
            raise SystemExit(f"{task_id}: reviewer is an author")
        notes = " ".join(review["notes"])
        note = ("#187: re-revisão independente com checagens refeitas nos bytes/DiffableCs "
                f"({sum(c['result'] == 'PASS' for c in review['checks'])}/{len(review['checks'])} PASS); "
                f"evidence_refs restauradas com os hashes citados. {notes} Parecer anterior: "
                f"{previous.get('reviewer')} (accept, sem evidence_refs).").replace("  ", " ")
        task["evidence_refs"] = refs
        task["review"] = {"reviewer": ACTOR, "verdict": "accept", "note": note, "at": now,
                          "evidence_refs": copy.deepcopy(refs)}
        changes.append(("review", task_id))
    return changes


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--write", action="store_true", help="persist; default is a dry run")
    args = parser.parse_args(argv)
    root = args.root
    index, shards, merged = load_raw(root)
    now = time.time()
    changes = plan(root, merged, now)
    for action, task_id in changes:
        merged["revision"] += 1
        merged["history"].append({"revision": merged["revision"], "action": action, "task": task_id,
                                  "actor": ACTOR, "at": now})
    del merged["history"][:-q.HISTORY_LIMIT]
    merged["counts"] = q.count_tasks(merged["tasks"])
    q.validate(merged)
    print(json.dumps({"revision": [index["revision"], merged["revision"]], "changes": changes,
                      "counts": merged["counts"]}, ensure_ascii=False, indent=1))
    if not args.write:
        return 0
    by_id = {t["id"]: t for t in merged["tasks"]}
    tasks_dir = (root / INDEX).parent
    touched = {q.shard_key(task_id) for _, task_id in changes}
    for shard_id in sorted(touched):
        shard = copy.deepcopy(shards[shard_id])
        shard["tasks"] = [by_id[t["id"]] for t in shard["tasks"]]
        sha = q.write_shard(tasks_dir, shard_id, shard, revision=merged["revision"])
        index["shards"][shard_id].update(sha256=sha, tasks=len(shard["tasks"]), revision_last=merged["revision"])
    index["revision"] = merged["revision"]
    index["history"] = merged["history"]
    q.write_index(root / INDEX, index)
    return 0


if __name__ == "__main__":
    sys.exit(main())
