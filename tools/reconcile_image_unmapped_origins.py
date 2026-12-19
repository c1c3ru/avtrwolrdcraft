#!/usr/bin/env python3
"""Read external tables for UI.Image dump origins outside the T042 scenes."""
import argparse
from collections import Counter, defaultdict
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
from reconcile_image_external_files import DUMP, build as census, classify
from reconcile_image_priority_targets import CENSUS, inspect_entry
from reconcile_unityfs_externals import serialized_entries
from unityfs_extract_entry import extract, read_directory


def select_rows(rows, origins):
    groups = defaultdict(list)
    for row in rows:
        name = row["_file"]
        if name in origins and classify(row.get("m_Sprite"), None, {})[0] == "unmapped_source_file":
            groups[name].append(row)
    observed = {name: len(group) for name, group in groups.items()}
    if observed != origins:
        raise ValueError("unmapped origin counts differ from the census")
    return groups


def rows_from_source(name, rows, externals, objects):
    records = []
    for row in sorted(rows, key=lambda r: r["_path_id"]):
        image_id = row["_path_id"]
        pointer = row["m_Sprite"]
        slot, path_id = pointer["m_FileID"], pointer["m_PathID"]
        obj = objects.get(image_id)
        if obj is None or obj.type != ClassIDType.MonoBehaviour:
            raise ValueError(f"dump origin object is missing or not MonoBehaviour: {name}:{image_id}")
        target = externals[slot - 1] if 1 <= slot <= len(externals) else None
        records.append({"source_file": name, "image_path_id": str(image_id),
                        "file_id": slot, "target_file": target, "target_path_id": str(path_id)})
    return records


def data_entry(name, directory):
    matches = directory.get(name, [])
    if (len(matches) == 1 and re.fullmatch(r"(?:resources|sharedassets[0-9]+)\.assets", name)
            and 0 < matches[0][1] <= 350_000_000):
        return matches[0]
    return None


def read_source(bundle, name, identity, rows):
    idx, length = identity
    evidence = {"index": idx, "path": name, "size": length}
    with TemporaryDirectory() as work:
        path = Path(work) / name
        extract(bundle, name, path)
        with path.open("rb") as source:
            _, hashed = digest(source)
        env = UnityPy.load(str(path))
        if len(env.files) != 1:
            raise ValueError(f"expected a single serialized file: {name}")
        (_, parsed), = serialized_entries([evidence], {name: next(iter(env.files.values()))})
        externals = [item.path for item in parsed.externals]
        result = rows_from_source(name, rows, externals, parsed.objects)
    return {**evidence, "sha256": hashed, "external_paths": externals}, result


def build(root, bundle):
    raw = (root / CENSUS).read_bytes()
    summary = json.loads(raw)
    if summary != census(root):
        raise ValueError("file census is stale")
    origins = {name: count["unmapped_source_file"] for name, count in summary["by_source_file"].items()
               if count.get("unmapped_source_file")}
    if not origins or sum(origins.values()) != summary["by_status"]["unmapped_source_file"]:
        raise ValueError("invalid unmapped-origin census")
    with gzip.open(root / DUMP, "rt", encoding="utf-8") as source:
        groups = select_rows((json.loads(line) for line in source if line.strip()), origins)
    with bundle.open("rb") as stream:
        if stream.seek(0, 2) != MEMBER_SIZE:
            raise ValueError("datapack size differs from T013")
        stream.seek(0)
        if digest(stream)[1] != MEMBER_SHA256:
            raise ValueError("datapack hash differs from T013")
        stream.seek(0)
        _, _, _, _, entries, _ = read_directory(stream, MEMBER_SIZE)
    directory = defaultdict(list)
    for index, item in enumerate(entries):
        directory[item["path"]].append((index, item["size"]))
    sources, records = {}, []
    for name, rows in sorted(groups.items()):
        identity = data_entry(name, directory)
        if identity is None:
            raise ValueError(f"unavailable or ambiguous origin: {name}")
        sources[name], refs = read_source(bundle, name, identity, rows)
        records.extend(refs)
    counts = defaultdict(Counter)
    for ref in records:
        name = ref["target_file"]
        if name is not None and data_entry(name, directory) is not None:
            counts[name][int(ref["target_path_id"])] += 1
    targets, lookups = {}, {}
    for name, jobs in sorted(counts.items()):
        targets[name] = inspect_entry(bundle, name, data_entry(name, directory), jobs)
        lookups[name] = {row["path_id"]: row for row in targets[name]["targets"]}
    for ref in records:
        name = ref["target_file"]
        target = lookups.get(name, {}).get(ref["target_path_id"])
        if target:
            ref["status"], ref["target_class"] = target["status"], target["class"]
        else:
            ref["status"] = "invalid_external_slot" if name is None else "target_file_not_checked"
            ref["target_class"] = None
    return {
        "schema_version": 1, "scope": "static_ui_image_external_origins_without_t042_contract",
        "census_sha256": sha256(raw).hexdigest(), "member_sha256": MEMBER_SHA256,
        "sources": sources, "target_files": targets, "references": records,
        "by_status": dict(Counter(r["status"] for r in records)),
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
                raise ValueError("unmapped origin report is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, IndexError, TypeError, EOFError) as exc:
        p.exit(1, f"T017: {exc}\n")


if __name__ == "__main__":
    main()
