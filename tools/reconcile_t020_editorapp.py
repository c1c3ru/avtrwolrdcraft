#!/usr/bin/env python3
"""Root-cause check for the 20 T020 classes still `blocked_external` (#187).

The 20 PWC.EditorApp.* tasks keep the decode failure of the original dump
("Expected to read N bytes, but only read M bytes"). Earlier notes
(docs/RECON_T020_NODE_TREE_TRIAGE_2026-11-22.md,
docs/RECON_T020_EDITORAPP_STRUCTURAL_2026-11-25.md) say the types are not in
the shipped IL2CPP build. This tool re-checks that per class, against the
binary/metadata pair the queue reviewed (T021/PAIR), and reconciles each
task's error count with the objects located in
out/recon/editorapp/structural_decode.json:

- the class name occurs 0 times in global-metadata.dat, libil2cpp.so and the
  Cpp2IL DiffableCs tree (so there is no script layout to decode with);
- the number of located objects equals the task's `err` count;
- N (expected bytes) is the size of a located object of that class;
- M (bytes read) equals the bare MonoBehaviour header of that object:
  m_GameObject PPtr (12) + m_Enabled aligned (4) + m_Script PPtr (12)
  + m_Name (4 + length, aligned to 4). The parser read only the base fields
  because the type has no fields to add.

It reads the queue but never writes it.
"""
import argparse
import collections
import hashlib
import json
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SHARD = "reports/recon/tasks/T020.json"
DECODE = "out/recon/editorapp/structural_decode.json"
METADATA = "out/recon/il2cpp/global-metadata.dat"
BINARY = "out/recon/il2cpp/libil2cpp.so"
DIFFABLE = "out/cpp2il/DiffableCs"
PAIR = {METADATA: "1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6",
        BINARY: "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728"}
OUTPUT = "reports/recon/t020_editorapp_root_cause.json"
FAILURE = re.compile(r"Expected to read (\d+) bytes, but only read (\d+) bytes")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def align4(n):
    return (n + 3) & ~3


def monobehaviour_header(m_name):
    """Bytes of the base MonoBehaviour fields for a given m_Name."""
    return 12 + 4 + 12 + 4 + align4(len(m_name.encode("utf-8")))


def occurrences(blobs, names):
    return {n: sum(b.count(n.encode()) for b in blobs) for n in names}


def diffable_hits(root, names):
    hits = collections.Counter()
    for dirpath, _, files in os.walk(root / DIFFABLE):
        for f in files:
            if f.endswith(".cs"):
                text = Path(dirpath, f).read_text(encoding="utf-8", errors="replace")
                for n in names:
                    if n in text:
                        hits[n] += 1
    return {n: hits.get(n, 0) for n in names}


def build(root):
    pair = {p: {"sha256": sha256(root / p), "matches_reviewed_pair": sha256(root / p) == h}
            for p, h in PAIR.items()}
    tasks = [t for t in json.loads((root / SHARD).read_text(encoding="utf-8"))["tasks"]
             if t["state"] == "blocked_external" and t["id"].startswith("T020/CLASS/")]
    objects = collections.defaultdict(list)
    for obj in json.loads((root / DECODE).read_text(encoding="utf-8")):
        objects[obj["class"]].append(obj)
    short = sorted({t["scope"]["class_name"].rsplit(".", 1)[1] for t in tasks} | {"EditorApp"})
    blobs = [(root / METADATA).read_bytes(), (root / BINARY).read_bytes()]
    in_binary = occurrences(blobs, short)
    in_cs = diffable_hits(root, short)
    rows = []
    for t in sorted(tasks, key=lambda t: t["scope"]["class_name"]):
        cls = t["scope"]["class_name"]
        name = cls.rsplit(".", 1)[1]
        expected, read = map(int, FAILURE.search(t["scope"]["failure_cause"]).groups())
        objs = objects.get(cls, [])
        located = [{"file": o["file"], "path_id": o["path_id"], "size": o["size"],
                    "m_Name": o.get("m_Name") or "", "header_bytes": monobehaviour_header(o.get("m_Name") or ""),
                    "gameobject": o.get("gameobject")} for o in objs]
        err = t["scope"]["declared_counts"]["err"]
        failing = [o for o in located if o["size"] == expected]
        row = {
            "task": t["id"], "class": cls, "err": err, "failure_cause": t["scope"]["failure_cause"],
            "objects": located,
            "checks": {
                "name_absent_from_metadata_and_binary": in_binary[name] == 0,
                "name_absent_from_diffablecs": in_cs[name] == 0,
                "located_objects_equal_err": len(located) == err,
                "expected_bytes_is_object_size": bool(failing),
                "read_bytes_is_monobehaviour_header": any(o["header_bytes"] == read for o in failing),
            },
        }
        row["root_cause_confirmed"] = all(row["checks"].values())
        rows.append(row)
    return {
        "schema": "t020-editorapp-root-cause/1",
        "issue": 187,
        "writes_queue": False,
        "pair": pair,
        "namespace_occurrences": {"metadata_and_binary": in_binary["EditorApp"],
                                  "diffablecs_files": in_cs["EditorApp"]},
        "summary": {
            "tasks": len(rows),
            "objects": sum(len(r["objects"]) for r in rows),
            "err_total": sum(r["err"] for r in rows),
            "root_cause_confirmed": sum(r["root_cause_confirmed"] for r in rows),
            "by_file": dict(collections.Counter(o["file"] for r in rows for o in r["objects"])),
        },
        "classes": rows,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    report = build(args.root)
    text = json.dumps(report, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    out = args.root / OUTPUT
    if args.check:
        return 0 if out.is_file() and out.read_text(encoding="utf-8") == text else 1
    out.write_text(text, encoding="utf-8")
    print(json.dumps({**report["summary"], "pair": {k: v["matches_reviewed_pair"] for k, v in report["pair"].items()},
                      "namespace": report["namespace_occurrences"]}, ensure_ascii=False, indent=1))
    failed = [(r["class"], [k for k, v in r["checks"].items() if not v]) for r in report["classes"]
              if not r["root_cause_confirmed"]]
    for f in failed:
        print("NOT CONFIRMED", f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
