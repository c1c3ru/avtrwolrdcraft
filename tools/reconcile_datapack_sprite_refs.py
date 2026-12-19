#!/usr/bin/env python3
"""Report serialized references from sprites in one verified T001 file."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import UnityPy
from UnityPy.enums import ClassIDType

from reconcile_apk_members import digest
from reconcile_unityfs_externals import serialized_entries
from unityfs_extract_entry import extract, read_directory

ENTRY = "sharedassets253.assets"
ENTRY_INDEX = 732
ENTRY_SIZE = 258488
ENTRY_SHA256 = "29284917b488febc79dd5403b7dd40d3ef299978cf4d9e9f14b3bd678afa2133"
MEMBER_SIZE = 1333310829
MEMBER_SHA256 = "8da06aab5a6a227081ac0e906b7d28ce434184b6215c1ecee6ee43b3c63a3dfb"


def reference(pointer, expected, objects, externals):
    if pointer is None:
        return {"status": "field_absent"}
    file_id, path_id = pointer.m_FileID, pointer.m_PathID
    result = {"file_id": file_id, "path_id": str(path_id)}
    if path_id == 0:
        status = "null"
    elif file_id == 0:
        target = objects.get(path_id)
        if target is None:
            status = "missing_local_object"
        else:
            result["local_class"] = target.type.name
            status = "local_expected_class" if target.type == expected else "unexpected_local_class"
    elif 1 <= file_id <= len(externals):
        status = "external_not_resolved"
        result["external_path"] = externals[file_id - 1].path
    else:
        status = "invalid_file_id"
    return {"status": status, **result}


def inventory(parsed):
    rows = []
    counts = {}
    for path_id, reader in sorted(parsed.objects.items()):
        if reader.type != ClassIDType.Sprite:
            continue
        sprite = reader.read()
        fields = {
            "texture": (sprite.m_RD.texture, ClassIDType.Texture2D),
            "alpha_texture": (sprite.m_RD.alphaTexture, ClassIDType.Texture2D),
            "sprite_atlas": (getattr(sprite, "m_SpriteAtlas", None), ClassIDType.SpriteAtlas),
        }
        refs = {key: reference(pointer, expected, parsed.objects, parsed.externals)
                for key, (pointer, expected) in fields.items()}
        rows.append({"sprite_path_id": str(path_id), "references": refs})
        for key, value in refs.items():
            counts.setdefault(key, Counter())[value["status"]] += 1
    return {"sprites": rows, "sprite_count": len(rows), "by_status": counts,
            "texture2d_count": sum(o.type == ClassIDType.Texture2D for o in parsed.objects.values())}


def build(bundle):
    with bundle.open("rb") as stream:
        if stream.seek(0, 2) != MEMBER_SIZE:
            raise ValueError("datapack size differs from T013")
        stream.seek(0)
        if digest(stream)[1] != MEMBER_SHA256:
            raise ValueError("datapack hash differs from T013")
        stream.seek(0)
        _, _, _, _, rows, _ = read_directory(stream, MEMBER_SIZE)
        if [(i, r["size"]) for i, r in enumerate(rows) if r["path"] == ENTRY] != [(ENTRY_INDEX, ENTRY_SIZE)]:
            raise ValueError("sample directory identity differs from T017")
    with TemporaryDirectory() as work:
        path = Path(work) / ENTRY
        extract(bundle, ENTRY, path)
        data = path.read_bytes()
    if len(data) != ENTRY_SIZE or sha256(data).hexdigest() != ENTRY_SHA256:
        raise ValueError("sample identity differs from T017")
    env = UnityPy.load(data)
    if len(env.files) != 1:
        raise ValueError("expected one serialized file")
    row = {"index": ENTRY_INDEX, "path": ENTRY, "size": ENTRY_SIZE}
    (_, parsed), = serialized_entries([row], {ENTRY: next(iter(env.files.values()))})
    return {
        "schema_version": 1, "scope": "static_sprite_references_one_datapack_file",
        "member_sha256": MEMBER_SHA256, "entry": {**row, "sha256": ENTRY_SHA256},
        **inventory(parsed),
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--bundle", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    try:
        text = json.dumps(build(args.bundle), indent=2, sort_keys=True) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != text:
                raise ValueError("sprite reference report is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, IndexError, TypeError, AttributeError) as exc:
        p.exit(1, f"T017: {exc}\n")


if __name__ == "__main__":
    main()
