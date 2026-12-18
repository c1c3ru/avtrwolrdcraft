#!/usr/bin/env python3
"""Inventory native rendering classes in the T014 base bundle, without decoding assets."""
import argparse
import json
from pathlib import Path
import sys
from zipfile import BadZipFile

from UnityPy.enums import ClassIDType

from reconcile_unityfs_externals import inspect_verified_bundle, serialized_entries

TARGETS = (
    ClassIDType.Material, ClassIDType.Texture, ClassIDType.Texture2D, ClassIDType.Shader,
    ClassIDType.ComputeShader, ClassIDType.RenderTexture, ClassIDType.CustomRenderTexture,
    ClassIDType.Cubemap, ClassIDType.Texture3D, ClassIDType.SparseTexture,
    ClassIDType.Texture2DArray, ClassIDType.CubemapArray, ClassIDType.ShaderVariantCollection,
    ClassIDType.Sprite, ClassIDType.CachedSpriteAtlas, ClassIDType.SpriteAtlas,
)


def inventory(rows, files):
    totals = dict.fromkeys(TARGETS, 0)
    results = []
    for row, parsed in serialized_entries(rows, files):
        assets = []
        for path_id, obj in sorted(parsed.objects.items()):
            if obj.type in totals:
                totals[obj.type] += 1
                # Signed 64-bit path IDs are strings to preserve precision in JSON readers.
                assets.append({"path_id": str(path_id), "class_id": obj.type.value})
        results.append({
            "directory_index": row["index"], "path": row["path"],
            "parsed_objects": len(parsed.objects), "render_objects": assets,
        })
    return {
        "files": results,
        "parsed_objects": sum(file["parsed_objects"] for file in results),
        "render_objects": sum(totals.values()),
        "classes": [{"class_id": kind.value, "name": kind.name, "count": totals[kind]}
                    for kind in sorted(TARGETS, key=lambda kind: kind.value)],
    }


def build(apk, t013, t014):
    return {
        "schema_version": 1, "scope": "static_render_object_headers_base_unityfs_only",
        **inspect_verified_bundle(apk, t013, t014, inventory),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apk", type=Path, default=Path("apk/base.apk"))
    parser.add_argument("--t013", type=Path, default=Path("reports/recon/t013_apk_members.json"))
    parser.add_argument("--t014", type=Path, default=Path("reports/recon/t014_base_unityfs.json"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    try:
        rendered = json.dumps(build(args.apk, args.t013, args.t014),
                              indent=2, sort_keys=True) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != rendered:
                raise ValueError("render assets report is stale")
        else:
            args.output.write_text(rendered, encoding="utf-8")
    except (OSError, ValueError, TypeError, KeyError, AttributeError, IndexError, BadZipFile) as exc:
        print(f"T017: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
