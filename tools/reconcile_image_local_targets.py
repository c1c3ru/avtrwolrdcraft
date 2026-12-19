#!/usr/bin/env python3
"""Verify non-null file-local UI.Image sprite targets in the T001 datapack."""
import argparse
from collections import Counter, defaultdict
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re

from reconcile_apk_members import digest
from reconcile_datapack_sprite_refs import MEMBER_SHA256, MEMBER_SIZE
from reconcile_image_external_files import DUMP, build as census, classify
from reconcile_image_priority_targets import CENSUS, inspect_entry
from unityfs_extract_entry import read_directory


def collect_local(rows, expected):
    counts = defaultdict(Counter)
    for row in rows:
        pointer = row.get("m_Sprite")
        if classify(pointer, None, {})[0] == "local_pointer_not_checked":
            counts[row["_file"]][pointer["m_PathID"]] += 1
    if {name: sum(ids.values()) for name, ids in counts.items()} != expected:
        raise ValueError("file-local reference counts differ from T017")
    return counts


def select_files(entries, names):
    result = {}
    for name in sorted(names):
        matches = [(i, row["size"]) for i, row in enumerate(entries) if row["path"] == name]
        if (not re.fullmatch(r"(?:resources|sharedassets[0-9]+)\.assets", name)
                or len(matches) != 1 or not 0 < matches[0][1] <= 350_000_000):
            raise ValueError(f"unavailable or ambiguous file-local origin: {name}")
        result[name] = matches[0]
    return result


def summarize(report):
    targets = report.pop("targets")
    detail = json.dumps(targets, sort_keys=True, separators=(",", ":")).encode()
    return {**report,
            "distinct_targets": len(targets),
            "target_rows_sha256": sha256(detail).hexdigest(),
            "exceptions": [row for row in targets if row["status"] != "sprite"]}


def build(root, bundle, *, details=False):
    raw = (root / CENSUS).read_bytes()
    report = json.loads(raw)
    if report != census(root):
        raise ValueError("file census is stale")
    expected = {name: totals["local_pointer_not_checked"]
                for name, totals in report["by_source_file"].items()
                if totals.get("local_pointer_not_checked")}
    if not expected or sum(expected.values()) != report["by_status"]["local_pointer_not_checked"]:
        raise ValueError("T017 file-local denominator differs from file counts")
    with gzip.open(root / DUMP, "rt", encoding="utf-8") as dump:
        counts = collect_local((json.loads(line) for line in dump if line.strip()), expected)
    with bundle.open("rb") as stream:
        if stream.seek(0, 2) != MEMBER_SIZE:
            raise ValueError("datapack size differs from T013")
        stream.seek(0)
        if digest(stream)[1] != MEMBER_SHA256:
            raise ValueError("datapack hash differs from T013")
        stream.seek(0)
        _, _, _, _, entries, _ = read_directory(stream, MEMBER_SIZE)
    files = {}
    refs = Counter()
    target_totals = Counter()
    for name, identity in select_files(entries, counts).items():
        observed = inspect_entry(bundle, name, identity, counts[name])
        refs.update(observed["references_by_status"])
        target_totals.update(observed["targets_by_status"])
        files[name] = observed if details else summarize(observed)
    return {"schema_version": 1, "scope": "static_ui_image_file_local_targets",
            "detail_rows_included": details, "census_sha256": sha256(raw).hexdigest(),
            "member_sha256": MEMBER_SHA256, "reference_count": sum(refs.values()),
            "reference_status": dict(refs), "distinct_targets": sum(target_totals.values()),
            "target_status": dict(target_totals), "files": files}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--bundle", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--details", action="store_true", help="include all individual target rows")
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    try:
        text = json.dumps(build(args.root, args.bundle, details=args.details),
                          indent=2, sort_keys=True) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != text:
                raise ValueError("file-local report is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, IndexError, TypeError, EOFError) as exc:
        p.exit(1, f"T017: {exc}\n")


if __name__ == "__main__":
    main()
