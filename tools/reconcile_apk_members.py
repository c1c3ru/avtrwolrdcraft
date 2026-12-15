#!/usr/bin/env python3
"""T013: inventory ZIP entries of the three APKs from the pinned T001 baseline."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
import sys
from zipfile import BadZipFile, ZipFile

CHUNK = 1024 * 1024
LFS_HEADER = b"version https://git-lfs.github.com/spec/v1\n"
APK_NAMES = ("base.apk", "split_config.arm64_v8a.apk", "split_UnityDataAssetPack.apk")


def digest(stream):
    first = stream.read(16)
    h = sha256(first)
    while block := stream.read(CHUNK):
        h.update(block)
    return first, h.hexdigest()


def kind(name, header):
    if header.startswith(b"UnityFS\x00"):
        return "unityfs"
    if header.startswith(b"\x7fELF"):
        return "elf"
    if header.startswith(b"dex\n"):
        return "dex"
    if header.startswith(b"\xaf\x1b\xb1\xfa"):
        return "il2cpp_metadata"
    if header.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"
    if name == "AndroidManifest.xml" and header[:4] == b"\x03\x00\x08\x00":
        return "android_binary_manifest"
    if name == "resources.arsc" and header[:4] == b"\x02\x00\x0c\x00":
        return "android_resource_table"
    return "unknown"


def inspect_apk(path, expected):
    result = {"name": path.name, "expected_sha256": expected["sha256"],
              "expected_bytes": expected["bytes"],
              "expected_member_count": expected["member_count"]}
    if not path.exists():
        return {**result, "status": "missing"}
    size = path.stat().st_size
    if size < 1024:
        raw = path.read_bytes()
        if raw.startswith(LFS_HEADER):
            match = re.fullmatch(rb"oid sha256:([0-9a-f]{64})\nsize ([0-9]+)\n",
                                 raw[len(LFS_HEADER):])
            if match and (match[1].decode(), int(match[2])) == (
                    expected["sha256"], expected["bytes"]):
                return {**result, "status": "lfs_payload_missing"}
            return {**result, "status": "lfs_pointer_not_matching_baseline"}
    with path.open("rb") as stream:
        _, actual = digest(stream)
        if (size, actual) != (expected["bytes"], expected["sha256"]):
            return {**result, "status": "bytes_not_matching_baseline",
                    "observed_sha256": actual, "observed_bytes": size}
        stream.seek(0)
        with ZipFile(stream) as z:
            members = []
            for entry in z.infolist():
                if entry.is_dir():
                    actual_kind, payload = "directory", None
                else:
                    # Use ZipInfo rather than the name: duplicate paths are separate occurrences.
                    with z.open(entry) as member:
                        prefix, payload = digest(member)
                    actual_kind = kind(entry.filename, prefix)
                members.append({"index": len(members), "path": entry.filename,
                                "kind": actual_kind, "sha256": payload,
                                "bytes": entry.file_size, "compressed_bytes": entry.compress_size,
                                "crc32": f"{entry.CRC:08x}", "zip_method": entry.compress_type})
    if len(members) != expected["member_count"]:
        raise ValueError(f"{path.name}: ZIP entry count differs from T001")
    return {**result, "status": "inventoried", "members": members,
            "duplicate_paths": sorted(name for name, count in
                                      Counter(row["path"] for row in members).items() if count > 1)}


def build(baseline, apk_dir):
    baseline_bytes = baseline.read_bytes()
    stats = json.loads(baseline_bytes)["apks"]
    by_name = defaultdict(list)
    for row in stats:
        by_name[PurePosixPath(row["path"]).name].append(row)
    if any(len(by_name[n]) != 1 for n in APK_NAMES):
        raise ValueError("expected one T001 record for each of the three canonical APK names")
    apks = [inspect_apk(apk_dir / name, by_name[name][0]) for name in APK_NAMES]
    groups = defaultdict(list)
    counts = Counter()
    for apk in apks:
        for row in apk.get("members", []):
            counts[row["kind"]] += 1
            if row["sha256"] is not None:
                groups[row["sha256"]].append([apk["name"], row["index"]])
    return {
        "schema_version": 1, "evidence": "static_outer_zip_only",
        "baseline_sha256": sha256(baseline_bytes).hexdigest(),
        "expected_apks": len(APK_NAMES),
        "inventoried_apks": sum(a["status"] == "inventoried" for a in apks),
        "expected_zip_entries": sum(a["expected_member_count"] for a in apks),
        "inventoried_zip_entries": sum(counts.values()),
        "entry_kinds": dict(counts), "apks": apks,
        "duplicate_payloads": {key: refs for key, refs in groups.items() if len(refs) > 1},
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, default=Path("reports/recon/baseline.json"))
    parser.add_argument("--apk-dir", type=Path, default=Path("apk"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--require-all", action="store_true")
    args = parser.parse_args(argv)
    try:
        report = build(args.baseline, args.apk_dir)
        if args.require_all and report["expected_apks"] != report["inventoried_apks"]:
            raise ValueError("not all T001 APK payloads are available and verified")
        serialized = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != serialized:
                raise ValueError("report is stale or inputs have changed")
        else:
            args.output.write_text(serialized, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, BadZipFile, RuntimeError) as exc:
        print(f"T013: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
