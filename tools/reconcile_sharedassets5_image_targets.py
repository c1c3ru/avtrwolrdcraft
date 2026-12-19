#!/usr/bin/env python3
"""Verify UI.Image targets in the most-referenced file in the T017 census."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import UnityPy

from reconcile_apk_members import digest
from reconcile_datapack_sprite_refs import MEMBER_SHA256, MEMBER_SIZE
from reconcile_image_external_files import CONTRACTS, DUMP, build as census, classify
from reconcile_unityfs_externals import serialized_entries
from unityfs_extract_entry import extract, read_directory

TARGET = "sharedassets5.assets"
INDEX = 12
SIZE = 1758896
CENSUS = Path("reports/recon/t017_image_external_files.json")


def references(rows, contracts):
    counts = Counter()
    levels = set()
    for row in rows:
        name = row["_file"]
        status, target = classify(row.get("m_Sprite"), contracts.get(name), {TARGET: [INDEX]})
        if status == "exact_datapack_path" and target[0] == TARGET:
            counts[target[1]] += 1
            levels.add(name)
    return counts, levels


def object_evidence(counts, objects):
    result = []
    for path_id, count in sorted(counts.items()):
        reader = objects.get(path_id)
        kind = reader.type.name if reader is not None else None
        status = "sprite" if kind == "Sprite" else "missing_object" if kind is None else "other_class"
        result.append({"path_id": str(path_id), "reference_count": count,
                       "status": status, "target_class": kind})
    return result


def build(root, bundle):
    raw = (root / CENSUS).read_bytes()
    report = json.loads(raw)
    if report != census(root):
        raise ValueError("T017 file census is stale")
    expected, = (x for x in report["external_targets"] if x["path"] == TARGET)
    external_tables = {
        path.parent.name: json.loads(path.read_bytes())["external_files_declared_by_scene"]
        for path in sorted((root / CONTRACTS).glob("*/scene-contract.json"))
    }
    with gzip.open(root / DUMP, "rt", encoding="utf-8") as handle:
        counts, levels = references((json.loads(line) for line in handle if line.strip()), external_tables)
    if (sum(counts.values()), len(counts), len(levels)) != (
        expected["reference_count"], expected["distinct_path_ids"], expected["source_files"]
    ) or expected["datapack_indices"] != [INDEX]:
        raise ValueError("target reference counts differ from T017")
    with bundle.open("rb") as stream:
        if stream.seek(0, 2) != MEMBER_SIZE:
            raise ValueError("datapack size differs from T013")
        stream.seek(0)
        if digest(stream)[1] != MEMBER_SHA256:
            raise ValueError("datapack hash differs from T013")
        stream.seek(0)
        _, _, _, _, entries, _ = read_directory(stream, MEMBER_SIZE)
    if [(i, r["size"]) for i, r in enumerate(entries) if r["path"] == TARGET] != [(INDEX, SIZE)]:
        raise ValueError("target entry identity differs from T014")

    with TemporaryDirectory() as work:
        path = Path(work) / TARGET
        extract(bundle, TARGET, path)
        data = path.read_bytes()
    env = UnityPy.load(data)
    if len(env.files) != 1:
        raise ValueError("expected one serialized file")
    row = {"index": INDEX, "path": TARGET, "size": SIZE}
    (_, parsed), = serialized_entries([row], {TARGET: next(iter(env.files.values()))})
    results = object_evidence(counts, parsed.objects)
    reference_counts = Counter()
    for result in results:
        reference_counts[result["status"]] += result["reference_count"]
    return {
        "schema_version": 1, "scope": "static_sharedassets5_external_sprite_targets",
        "census_sha256": sha256(raw).hexdigest(), "member_sha256": MEMBER_SHA256,
        "target_file": {**row, "sha256": sha256(data).hexdigest(), "objects": len(parsed.objects)},
        "source_files": len(levels), "references": sum(counts.values()), "distinct_targets": len(counts),
        "targets_by_status": dict(Counter(r["status"] for r in results)),
        "references_by_status": dict(reference_counts), "targets": results,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--bundle", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    try:
        text = json.dumps(build(args.root, args.bundle), indent=2, sort_keys=True) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != text:
                raise ValueError("sharedassets5 target report is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, IndexError, TypeError, EOFError) as exc:
        p.exit(1, f"T017: {exc}\n")


if __name__ == "__main__":
    main()
