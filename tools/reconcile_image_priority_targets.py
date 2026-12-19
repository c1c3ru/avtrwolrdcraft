#!/usr/bin/env python3
"""Check external UI.Image target classes in a selected T017 census cohort."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

import UnityPy
from UnityPy.enums import ClassIDType

from reconcile_apk_members import digest
from reconcile_datapack_sprite_refs import MEMBER_SHA256, MEMBER_SIZE
from reconcile_image_external_files import CONTRACTS, DIRECTORY, DUMP, build as census, classify
from reconcile_unityfs_externals import serialized_entries
from unityfs_extract_entry import extract, read_directory

FILES = {"resources.assets": (735, 327041532), "sharedassets4.assets": (9, 1592048)}
CENSUS = Path("reports/recon/t017_image_external_files.json")
PREVIOUS_FILES = frozenset(FILES) | {"sharedassets5.assets"}
TAIL_SCOPE = "static_ui_image_targets_remaining_external_files"
DEFAULT_SCOPE = "static_ui_image_targets_two_priority_files"


def remaining_files(summary, directory):
    """Select exact census matches outside the three previously checked files."""
    by_name = {}
    for row in directory:
        by_name.setdefault(row["path"], []).append((row["index"], row["size"]))
    result = {}
    for target in summary["external_targets"]:
        name = target["path"]
        if name in PREVIOUS_FILES or target["status"] != "exact_datapack_path":
            continue
        matches = by_name.get(name, [])
        if (not re.fullmatch(r"sharedassets[0-9]+\.assets", name) or name in result
                or len(matches) != 1 or target["datapack_indices"] != [matches[0][0]]):
            raise ValueError(f"census and directory disagree on remaining file: {name}")
        result[name] = matches[0]
    if not result:
        raise ValueError("no remaining external files in the census")
    return result


def collect(rows, contracts, files):
    counts = {name: Counter() for name in files}
    sources = {name: set() for name in files}
    directory = {name: [idx] for name, (idx, _) in files.items()}
    for row in rows:
        source = row["_file"]
        status, target = classify(row.get("m_Sprite"), contracts.get(source), directory)
        if status == "exact_datapack_path":
            name, path_id = target
            counts[name][path_id] += 1
            sources[name].add(source)
    return counts, sources


def compare_objects(expected, objects):
    rows = []
    totals = Counter()
    for path_id, weight in sorted(expected.items()):
        obj = objects.get(path_id)
        kind = obj.type.name if obj is not None else None
        status = ("missing_object" if obj is None else "sprite"
                  if obj.type == ClassIDType.Sprite else "other_class")
        totals[status] += weight
        rows.append({"path_id": str(path_id), "reference_count": weight,
                     "status": status, "class": kind})
    return {"targets": rows, "references_by_status": dict(totals),
            "targets_by_status": dict(Counter(r["status"] for r in rows))}


def check_directory(entries, files):
    for name, (idx, length) in files.items():
        matches = [(i, e["size"]) for i, e in enumerate(entries) if e["path"] == name]
        if matches != [(idx, length)]:
            raise ValueError(f"unexpected datapack entry: {name}")


def inspect_entry(bundle, name, identity, counts):
    idx, length = identity
    row = {"path": name, "index": idx, "size": length}
    with TemporaryDirectory() as work:
        target = Path(work) / name
        extract(bundle, name, target)
        with target.open("rb") as stream:
            _, hashed = digest(stream)
        env = UnityPy.load(str(target))
        if len(env.files) != 1:
            raise ValueError(f"expected a single serialized file: {name}")
        (_, parsed), = serialized_entries([row], {name: next(iter(env.files.values()))})
        return {**row, "sha256": hashed, "object_count": len(parsed.objects),
                **compare_objects(counts, parsed.objects)}


def build(root, bundle, *, remaining=False):
    raw = (root / CENSUS).read_bytes()
    summary = json.loads(raw)
    if summary != census(root):
        raise ValueError("file census is stale")
    files = (remaining_files(summary, json.loads((root / DIRECTORY).read_bytes())["entries"])
             if remaining else FILES)
    contracts = {path.parent.name: json.loads(path.read_bytes())["external_files_declared_by_scene"]
                 for path in (root / CONTRACTS).glob("*/scene-contract.json")}
    with gzip.open(root / DUMP, "rt", encoding="utf-8") as source:
        counts, sources = collect((json.loads(line) for line in source if line.strip()),
                                  contracts, files)
    targets = {row["path"]: row for row in summary["external_targets"]}
    for name, (idx, _) in files.items():
        expected = targets[name]
        derived = (sum(counts[name].values()), len(counts[name]), len(sources[name]), [idx])
        if derived != tuple(expected[k] for k in
                            ("reference_count", "distinct_path_ids", "source_files", "datapack_indices")):
            raise ValueError(f"reference census differs: {name}")
    with bundle.open("rb") as stream:
        if stream.seek(0, 2) != MEMBER_SIZE:
            raise ValueError("datapack size differs from T013")
        stream.seek(0)
        if digest(stream)[1] != MEMBER_SHA256:
            raise ValueError("datapack hash differs from T013")
        stream.seek(0)
        _, _, _, _, entries, _ = read_directory(stream, MEMBER_SIZE)
    check_directory(entries, files)
    return {
        "schema_version": 1, "scope": TAIL_SCOPE if remaining else DEFAULT_SCOPE,
        "census_sha256": sha256(raw).hexdigest(), "member_sha256": MEMBER_SHA256,
        "files": {name: {**inspect_entry(bundle, name, files[name], counts[name]),
                         "source_files": len(sources[name])} for name in files},
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--bundle", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--remaining", action="store_true", help="verify exact paths outside the three priority files")
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    try:
        text = json.dumps(build(args.root, args.bundle, remaining=args.remaining), sort_keys=True, indent=2) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != text:
                raise ValueError("priority target report is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, IndexError, TypeError, EOFError) as exc:
        p.exit(1, f"T017: {exc}\n")


if __name__ == "__main__":
    main()
