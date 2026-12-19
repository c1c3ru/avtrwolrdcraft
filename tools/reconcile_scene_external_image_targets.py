#!/usr/bin/env python3
"""Verify external UI.Image sprite target classes in three T001 datapack files."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import UnityPy

from reconcile_apk_members import digest
from reconcile_datapack_sprite_refs import MEMBER_SHA256, MEMBER_SIZE
from reconcile_scene_image_sprite_refs import build as build_scene_refs
from reconcile_unityfs_externals import serialized_entries
from unityfs_extract_entry import extract, read_directory

SCENE_REPORT = Path("reports/recon/t017_scene_image_sprite_refs.json")
TARGET_FILES = {
    "sharedassets237.assets": (691, 19084),
    "sharedassets239.assets": (697, 11496),
    "resources.assets": (735, 327041532),
}


def select(directory, files):
    chosen = {}
    for name, (idx, size) in files.items():
        matches = [(i, row["size"]) for i, row in enumerate(directory) if row["path"] == name]
        if matches != [(idx, size)]:
            raise ValueError(f"unexpected directory identity: {name}")
        chosen[name] = {"path": name, "index": idx, "size": size}
    return chosen


def check_targets(scene_report, lookups):
    scenes = {}
    for level, source in scene_report["scenes"].items():
        result = []
        for row in source["rows"]:
            if row["status"] != "other_external_file":
                continue
            path = row["external_path"]
            path_id = int(row["path_id"])
            if path not in lookups:
                status, kind = "file_not_examined", None
            else:
                kind = lookups[path].get(path_id)
                status = ("sprite_at_external_target" if kind == "Sprite" else
                          "missing_external_object" if kind is None else "external_object_not_sprite")
            result.append({"image_path_id": row["image_path_id"], "file_id": row["file_id"],
                           "target_file": path, "target_path_id": str(path_id),
                           "target_class": kind, "status": status})
        scenes[level] = {"rows": result, "by_status": dict(Counter(x["status"] for x in result))}
    return scenes


def inspect_entry(bundle, row, temp, needed):
    path = temp / row["path"]
    extract(bundle, row["path"], path)
    with path.open("rb") as stream:
        _, hashed = digest(stream)
    env = UnityPy.load(str(path))
    if len(env.files) != 1:
        raise ValueError(f"expected one serialized file: {row['path']}")
    (_, parsed), = serialized_entries([row], {row["path"]: next(iter(env.files.values()))})
    objects = {key: parsed.objects[key].type.name for key in needed if key in parsed.objects}
    return {"sha256": hashed, "object_count": len(parsed.objects)}, objects


def build(root, bundle):
    raw = (root / SCENE_REPORT).read_bytes()
    report = json.loads(raw)
    if report != build_scene_refs(root):
        raise ValueError("scene reference input is stale")
    needed = {name: set() for name in TARGET_FILES}
    for scene in report["scenes"].values():
        for row in scene["rows"]:
            if row["status"] == "other_external_file" and row["external_path"] in needed:
                needed[row["external_path"]].add(int(row["path_id"]))
    with bundle.open("rb") as stream:
        if stream.seek(0, 2) != MEMBER_SIZE:
            raise ValueError("datapack size differs from T013")
        stream.seek(0)
        if digest(stream)[1] != MEMBER_SHA256:
            raise ValueError("datapack hash differs from T013")
        stream.seek(0)
        _, _, _, _, rows, _ = read_directory(stream, MEMBER_SIZE)
    files = select(rows, TARGET_FILES)
    lookups = {}
    with TemporaryDirectory() as work:
        for name, row in files.items():
            evidence, lookups[name] = inspect_entry(bundle, row, Path(work), needed[name])
            files[name] = {**row, **evidence}
    return {
        "schema_version": 1, "scope": "static_external_targets_of_two_scene_image_dumps",
        "member_sha256": MEMBER_SHA256, "scene_report_sha256": sha256(raw).hexdigest(),
        "files": files, "scenes": check_targets(report, lookups),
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
                raise ValueError("external target report is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, TypeError, KeyError, IndexError, EOFError) as exc:
        p.exit(1, f"T017: {exc}\n")


if __name__ == "__main__":
    main()
