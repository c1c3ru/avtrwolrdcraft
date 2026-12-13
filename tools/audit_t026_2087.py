"""Reconcile issue #187 against immutable Git objects. Write CSV to stdout only."""
import csv
import hashlib
import io
import json
import subprocess
import sys
import tarfile
from collections import defaultdict

BASE = "0731d02a45526dcc10d94577e92960a3645e97b2"
REPORTS = "reports/recon/"
PREFIX = "T026/STATE_MACHINE/"


def snapshot():
    raw = subprocess.check_output([
        "git", "archive", BASE, REPORTS + "tasks.json",
        REPORTS + "*review*batch*.json", REPORTS + "*review*pilot*t026.json",
        "out/recon/tasks/T026/*/claim.json",
    ])
    with tarfile.open(fileobj=io.BytesIO(raw)) as archive:
        return {entry.name: archive.extractfile(entry).read()
                for entry in archive if entry.isfile()}


def history(files):
    reviews = defaultdict(list)
    batches = ["pilot_t026"] + [f"sub-batch-{i}" for i in range(1, 10)]
    for batch in batches:
        names = ["review_" + batch, "rereview_" + batch]
        if batch == "sub-batch-4":
            names.append("rereview_" + batch + "_round2")
        for name in names:
            for item in json.loads(files[REPORTS + name + ".json"])["verdicts"]:
                child = item.get("child") or item["token"]
                key = child.removeprefix(PREFIX)
                if item.get("token", key) != key:
                    raise ValueError(f"Ambiguous verdict in {name}: {key}")
                reviews[key].append((name, item["verdict"]))
    return reviews


def reconcile(task, files, reviews):
    key = task["id"]
    path = f"out/recon/tasks/{key}/claim.json"
    raw = files.get(path)
    claim = json.loads(raw) if raw else {}
    flags = []
    hashes = [ref["sha256"] for ref in task["evidence_refs"] if ref["path"] == path]
    if not raw or hashes != [hashlib.sha256(raw).hexdigest()]:
        flags.append("claim_unverified")
    if claim.get("task") != key:
        flags.append("claim_task_mismatch")
    worker = claim.get("worker")
    attempts = task["attempts"]
    if len(attempts) != 1 or attempts[0]["state"] != "done":
        raise ValueError(f"Unexpected attempt history: {key}")
    attempt = attempts[0]
    if not worker:
        flags.append("worker_missing")
    elif worker != attempt["owner"]:
        flags.append("different_identifiers")
    review = task["review"]
    trail = reviews.get(key.removeprefix(PREFIX), [])
    if len({name for name, _ in trail}) < len(trail):
        flags.append("multiple_review_entries")
    if not trail or any(value != review["verdict"] for name, value in trail if name == trail[-1][0]):
        flags.append("verdict_unconfirmed")
    return dict(task=key, owner=task.get("owner"), attempt=attempt["id"],
                attempt_owner=attempt["owner"], claim_worker=worker,
                reviewer=review["reviewer"], verdict=review["verdict"],
                history="|".join(f"{name}={value}" for name, value in trail),
                flags="|".join(flags))


def main():
    files = snapshot()
    queue = json.loads(files[REPORTS + "tasks.json"])
    tasks = [t for t in queue["tasks"] if t["parent_id"] == "T026"
             and t["state"] == "done" and t.get("owner") is None]
    if queue["revision"] != 2087 or len(tasks) != 173 or len({t["id"] for t in tasks}) != 173:
        raise ValueError("Unexpected baseline for issue #187")
    reviews = history(files)
    rows = [reconcile(t, files, reviews) for t in sorted(tasks, key=lambda t: t["id"])]
    writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()
