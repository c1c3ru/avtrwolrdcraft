#!/usr/bin/env python3
"""Join the UI.Image dump in two T042 levels to the shared T017 sprite sample."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path

IMAGES = Path("out/mb/UnityEngine.UI.Image.jsonl.gz")
REPORTS = Path("reports/recon")
SAMPLE = REPORTS / "t017_datapack_render_sample.json"
SPRITES = REPORTS / "t017_datapack_sprite_refs.json"
CONTRACTS = Path("out/recon/tasks/T042/scene-contracts")
LEVELS = ("level239", "level253")
SHARED = "sharedassets253.assets"


def route(pointer, externals, sampled_sprites):
    if (not isinstance(pointer, dict) or type(pointer.get("m_FileID")) is not int
            or type(pointer.get("m_PathID")) is not int):
        return {"status": "missing_or_invalid_pointer"}
    slot, target = pointer["m_FileID"], pointer["m_PathID"]
    row = {"file_id": slot, "path_id": str(target)}
    if target == 0:
        status = "null"
    elif slot == 0:
        status = "local_not_checked"
    elif not 1 <= slot <= len(externals):
        status = "invalid_external_slot"
    else:
        row["external_path"] = externals[slot - 1]
        if row["external_path"] != SHARED:
            status = "other_external_file"
        elif str(target) in sampled_sprites:
            status = "matched_sampled_sprite"
        else:
            status = "target_not_in_sampled_sprite_table"
    return {"status": status, **row}


def join(images, routes, sampled_sprites):
    rows = {level: [] for level in routes}
    seen = set()
    for image in images:
        level = image["_file"]
        if level not in rows:
            continue
        path_id = image["_path_id"]
        key = level, path_id
        if type(path_id) is not int or path_id == 0 or key in seen:
            raise ValueError(f"invalid or duplicate Image identity: {key}")
        seen.add(key)
        rows[level].append({"image_path_id": str(path_id),
                            **route(image.get("m_Sprite"), routes[level], sampled_sprites)})
    if any(not objects for objects in rows.values()):
        raise ValueError("missing UI.Image records for a selected level")
    return {level: {"image_count": len(objects),
                    "by_status": dict(Counter(row["status"] for row in objects)),
                    "rows": sorted(objects, key=lambda row: int(row["image_path_id"]))}
            for level, objects in rows.items()}


def build(root):
    hashes = {}

    def read(path):
        raw = (root / path).read_bytes()
        hashes[str(path)] = sha256(raw).hexdigest()
        return raw

    sample, sprites = (json.loads(read(p)) for p in (SAMPLE, SPRITES))
    files = {row["path"]: row for row in sample["files"]}
    if (sample["member_sha256"] != sprites["member_sha256"]
            or sprites["entry"]["path"] != SHARED
            or files[SHARED]["sha256"] != sprites["entry"]["sha256"]):
        raise ValueError("T017 sample and Sprite file identity differ")
    sprite_ids = {row["sprite_path_id"] for row in sprites["sprites"]}
    if not sprite_ids or len(sprite_ids) != sprites["sprite_count"] or len(sprite_ids) != files[SHARED]["classes"]["Sprite"]:
        raise ValueError("T017 Sprite table count differs")

    routes = {}
    for level in LEVELS:
        contract = json.loads(read(CONTRACTS / level / "scene-contract.json"))
        if contract["serialized_payload"] != level or contract["source"]["sha256"] != files[level]["sha256"]:
            raise ValueError(f"T042 identity differs from T017: {level}")
        routes[level] = contract["external_files_declared_by_scene"]

    source = gzip.decompress(read(IMAGES))
    scenes = join((json.loads(line) for line in source.splitlines() if line.strip()), routes, sprite_ids)
    return {"schema_version": 1, "scope": "static_ui_image_dump_sampled_levels_m_sprite_only",
            "inputs_sha256": hashes, "target_sprite_file": SHARED, "scenes": scenes}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    try:
        text = json.dumps(build(args.root), indent=2, sort_keys=True) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != text:
                raise ValueError("scene Image reference report is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, IndexError, TypeError, EOFError) as exc:
        p.exit(1, f"T017: {exc}\n")


if __name__ == "__main__":
    main()
