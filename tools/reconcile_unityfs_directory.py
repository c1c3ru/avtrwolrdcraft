#!/usr/bin/env python3
"""Index the verified T013 UnityFS member in base.apk without extracting payloads."""
import argparse
from collections import Counter
from contextlib import contextmanager
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryFile
from zipfile import BadZipFile, ZipFile

from reconcile_apk_members import CHUNK, digest
from unityfs_extract_entry import read_directory

MEMBER = "assets/bin/Data/data.unity3d"


def directory(source, size):
    version, player, engine, blocks, rows, start = read_directory(source, size)
    raw_size = sum(raw for raw, _, _ in blocks)
    packed_size = sum(packed for _, packed, _ in blocks)
    if start > size or packed_size > size - start:
        raise ValueError("UnityFS blocks exceed the bundle")
    entries = []
    for index, row in enumerate(rows):
        offset, length = row["offset"], row["size"]
        if offset < 0 or length < 0 or offset + length > raw_size:
            raise ValueError(f"UnityFS entry {index} exceeds the decoded stream")
        entries.append({"index": index, **row})
    frequencies = Counter(row["path"] for row in entries)
    return {
        "version": version, "player": player, "engine": engine,
        "block_count": len(blocks), "data_start": start,
        "packed_block_bytes": packed_size, "decoded_block_bytes": raw_size,
        "compression_modes": dict(Counter(str(flags & 63) for _, _, flags in blocks)),
        "entry_count": len(entries), "duplicate_paths": sorted(
            path for path, count in frequencies.items() if count > 1
        ), "entries": entries,
    }


@contextmanager
def verified_member(apk, inventory, *, apk_name="base.apk", member_path=MEMBER):
    raw_inventory = inventory.read_bytes()
    packages = json.loads(raw_inventory)["apks"]
    records = [entry for entry in packages if entry["name"] == apk_name
               and entry["status"] == "inventoried"]
    if len(records) != 1:
        raise ValueError(f"expected one verified {apk_name} record in T013")
    parent = records[0]
    members = [row for row in parent["members"]
               if row["path"] == member_path and row["kind"] == "unityfs"]
    if len(members) != 1:
        raise ValueError("expected one verified UnityFS member in T013")
    member = members[0]
    with apk.open("rb") as source:
        if source.seek(0, 2) != parent["expected_bytes"]:
            raise ValueError("APK size does not match T013")
        source.seek(0)
        if digest(source)[1] != parent["expected_sha256"]:
            raise ValueError("APK hash does not match T013")
        source.seek(0)
        with ZipFile(source) as archive, TemporaryFile() as buffered:
            entry = archive.infolist()[member["index"]]
            if entry.filename != member_path or entry.file_size != member["bytes"]:
                raise ValueError("ZIP occurrence does not match T013")
            h = sha256()
            with archive.open(entry) as payload:
                while chunk := payload.read(CHUNK):
                    h.update(chunk)
                    buffered.write(chunk)
            if h.hexdigest() != member["sha256"]:
                raise ValueError("UnityFS member hash does not match T013")
            buffered.seek(0)
            yield buffered, parent, member, sha256(raw_inventory).hexdigest()


def build(apk, inventory):
    with verified_member(apk, inventory) as (source, parent, member, inventory_hash):
        info = directory(source, member["bytes"])
    return {"schema_version": 1, "scope": "static_unityfs_directory_only",
            "t013_report_sha256": inventory_hash,
            "apk_sha256": parent["expected_sha256"], "member": member, **info}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apk", type=Path, default=Path("apk/base.apk"))
    parser.add_argument("--t013", type=Path, default=Path("reports/recon/t013_apk_members.json"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    try:
        serialized = json.dumps(build(args.apk, args.t013), ensure_ascii=False,
                                sort_keys=True, indent=2) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != serialized:
                raise ValueError("UnityFS directory report is stale")
        else:
            args.output.write_text(serialized, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, IndexError, BadZipFile) as exc:
        print(f"T014: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
