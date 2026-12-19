#!/usr/bin/env python3
"""Count native rendering object headers in three selected T001 datapack files."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import UnityPy

from reconcile_apk_members import digest
from reconcile_base_render_assets import TARGETS
from reconcile_unityfs_externals import serialized_entries
from unityfs_extract_entry import extract, read_directory

SAMPLES = (("level239", 699, 39688), ("sharedassets253.assets", 732, 258488),
           ("level253", 734, 166136))
PACKAGE = "split_UnityDataAssetPack.apk"
MEMBER = "assets/bin/Data/datapack.unity3d"


def select(rows, samples):
    selected = []
    for name, index, size in samples:
        matches = [i for i, row in enumerate(rows) if row["path"] == name]
        if matches != [index] or rows[index]["size"] != size:
            raise ValueError(f"unexpected directory identity: {name}")
        selected.append({"index": index, **rows[index]})
    return selected


def member_identity(records):
    matches = [member for apk in records
               if apk["name"] == PACKAGE and apk["status"] == "inventoried"
               for member in apk["members"]
               if member["path"] == MEMBER and member["kind"] == "unityfs"]
    if len(matches) != 1:
        raise ValueError("expected one T013 datapack record")
    return matches[0]


def inventory(rows, serialized):
    files = []
    for row, parsed in serialized_entries(rows, serialized):
        counts = dict.fromkeys(TARGETS, 0)
        for obj in parsed.objects.values():
            if obj.type in counts:
                counts[obj.type] += 1
        files.append({
            "directory_index": row["index"], "path": row["path"],
            "bytes": row["size"], "sha256": row["sha256"],
            "objects": len(parsed.objects),
            "render_objects": sum(counts.values()),
            "classes": {kind.name: count for kind, count in counts.items()},
        })
    return files


def build(bundle, t013):
    raw = t013.read_bytes()
    member = member_identity(json.loads(raw)["apks"])
    with bundle.open("rb") as source:
        size = source.seek(0, 2)
        source.seek(0)
        _, hashed = digest(source)
        if (size, hashed) != (member["bytes"], member["sha256"]):
            raise ValueError("datapack identity differs from T013")
        source.seek(0)
        _, _, engine, _, rows, _ = read_directory(source, size)
    selected = select(rows, SAMPLES)
    parsed = {}
    with TemporaryDirectory() as work:
        for row in selected:
            name = row["path"]
            path = Path(work) / name
            extract(bundle, name, path)
            data = path.read_bytes()
            row["sha256"] = sha256(data).hexdigest()
            env = UnityPy.load(data)
            if len(env.files) != 1:
                raise ValueError(f"expected one serialized file: {name}")
            parsed[name] = next(iter(env.files.values()))
        files = inventory(selected, parsed)
    return {
        "schema_version": 1, "scope": "static_selected_datapack_render_headers_only",
        "t013_report_sha256": sha256(raw).hexdigest(),
        "member_sha256": hashed, "engine": engine,
        "directory_entries": len(rows), "files": files,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--t013", type=Path, default=Path("reports/recon/t013_apk_members_full.json"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        report = json.dumps(build(args.bundle, args.t013), indent=2, sort_keys=True) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != report:
                raise ValueError("datapack sample report is stale")
        else:
            args.output.write_text(report, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        print(f"T017: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
