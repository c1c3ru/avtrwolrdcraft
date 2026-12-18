#!/usr/bin/env python3
"""Inventory a verified split UnityFS directory and cross-check base external paths."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import BadZipFile

from reconcile_unityfs_directory import directory, verified_member

APK = "split_UnityDataAssetPack.apk"
MEMBER = "assets/bin/Data/datapack.unity3d"
REPORTS = Path("reports/recon")


def reconcile(entries, externals):
    by_path = defaultdict(list)
    for entry in entries:
        by_path[entry["path"]].append(entry["index"])
    rows = []
    for source in externals["files"]:
        for record in source["externals"]:
            if record["status"] == "same_bundle_path":
                continue
            if record["status"] != "not_in_this_directory":
                raise ValueError("unknown base external status")
            matches = by_path.get(record["path"], [])
            status = ("unique_exact_path" if len(matches) == 1 else
                      "ambiguous_exact_path" if matches else "no_exact_path")
            rows.append({"source_path": source["path"], "file_id": record["file_id"],
                         "path": record["path"], "guid_hex": record["guid_hex"],
                         "status": status, "datapack_indices": matches})
    if len(rows) != externals["by_status"].get("not_in_this_directory", 0):
        raise ValueError("base external occurrence count differs from summary")
    return {"occurrences": len(rows), "distinct_paths": len({r["path"] for r in rows}),
            "by_status": dict(Counter(r["status"] for r in rows)), "rows": rows}


def build(apk, inventory, base_directory, base_externals):
    directory_bytes = base_directory.read_bytes()
    external_bytes = base_externals.read_bytes()
    base = json.loads(directory_bytes)
    externals = json.loads(external_bytes)
    if (externals["t014_report_sha256"] != sha256(directory_bytes).hexdigest()
            or externals["member_sha256"] != base["member"]["sha256"]):
        raise ValueError("base external report does not match its T014 directory")
    with verified_member(apk, inventory, apk_name=APK, member_path=MEMBER) as (
            source, parent, member, inventory_hash):
        data = directory(source, member["bytes"])
    return {
        "schema_version": 1,
        "scope": "static_datapack_directory_and_base_external_path_matches",
        "apk_sha256": parent["expected_sha256"], "member": member,
        "t013_full_report_sha256": inventory_hash,
        "base_externals_report_sha256": sha256(external_bytes).hexdigest(),
        "base_external_crosswalk": reconcile(data["entries"], externals),
        **data,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apk", type=Path, default=Path("apk") / APK)
    parser.add_argument("--t013", type=Path, default=REPORTS / "t013_apk_members_full.json")
    parser.add_argument("--base-directory", type=Path, default=REPORTS / "t014_base_unityfs.json")
    parser.add_argument("--base-externals", type=Path, default=REPORTS / "t014_base_unityfs_externals.json")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    try:
        value = build(args.apk, args.t013, args.base_directory, args.base_externals)
        rendered = json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != rendered:
                raise ValueError("datapack report is stale")
        else:
            args.output.write_text(rendered, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, IndexError, BadZipFile) as exc:
        print(f"T014 datapack: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
