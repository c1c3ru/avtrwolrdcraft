#!/usr/bin/env python3
"""Record serialized external-file tables in the verified T014 UnityFS bundle."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import BadZipFile

import UnityPy
from UnityPy.files import SerializedFile

from reconcile_unityfs_directory import directory, verified_member


def serialized_entries(rows, files):
    paths = [row["path"] for row in rows]
    if len(set(paths)) != len(paths):
        raise ValueError("ambiguous UnityFS directory: duplicate path")
    if set(paths) != set(files):
        raise ValueError("UnityPy and UnityFS directory paths differ")
    for row in rows:
        parsed = files[row["path"]]
        if not isinstance(parsed, SerializedFile):
            raise ValueError(f"not a serialized file: {row['path']}")
        if parsed.header.file_size != row["size"]:
            raise ValueError(f"serialized size differs: {row['path']}")
        yield row, parsed


def inventory(rows, files):
    by_path = {row["path"]: row["index"] for row in rows}
    result = []
    counts = Counter()
    for row, parsed in serialized_entries(rows, files):
        externals = []
        for file_id, ref in enumerate(parsed.externals, 1):
            target = by_path.get(ref.path)
            status = "same_bundle_path" if target is not None else "not_in_this_directory"
            counts[status] += 1
            externals.append({
                "file_id": file_id, "path": ref.path, "type": ref.type,
                "guid_hex": ref.guid.hex() if ref.guid is not None else None,
                "directory_index": target, "status": status,
            })
        result.append({
            "directory_index": row["index"], "path": row["path"],
            "serialized_version": parsed.header.version, "externals": externals,
        })
    return {
        "files": result,
        "serialized_files": len(result),
        "external_records": sum(counts.values()),
        "by_status": dict(counts),
    }


def inspect_verified_bundle(apk, t013, t014, inspect):
    evidence = t014.read_bytes()
    with verified_member(apk, t013) as (source, parent, member, inventory_hash):
        observed = {
            "schema_version": 1, "scope": "static_unityfs_directory_only",
            "t013_report_sha256": inventory_hash, "apk_sha256": parent["expected_sha256"],
            "member": member, **directory(source, member["bytes"]),
        }
        if json.loads(evidence) != observed:
            raise ValueError("T014 directory evidence does not match this bundle")
        source.seek(0)
        env = UnityPy.load(source.read())
        if len(env.files) != 1:
            raise ValueError("expected one UnityFS bundle")
        result = inspect(observed["entries"], next(iter(env.files.values())).files)
    return {
        "t014_report_sha256": sha256(evidence).hexdigest(),
        "member_sha256": member["sha256"], **result,
    }


def build(apk, t013, t014):
    return {
        "schema_version": 1, "scope": "static_external_file_tables_base_unityfs_only",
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
        rendered = json.dumps(build(args.apk, args.t013, args.t014), indent=2,
                              ensure_ascii=False, sort_keys=True) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != rendered:
                raise ValueError("serialized externals report is stale")
        else:
            args.output.write_text(rendered, encoding="utf-8")
    except (OSError, ValueError, TypeError, KeyError, AttributeError, IndexError, BadZipFile) as exc:
        print(f"T014 externals: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
