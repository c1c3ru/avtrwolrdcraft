#!/usr/bin/env python3
"""Verify the APK identity for issue #108 without installing or running it."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import struct
from zipfile import BadZipFile, ZipFile


PACKAGE = "com.c1c3ru.avatarworldoffline.sbs"
LABEL = "Avatar World (teste)"
MIN_SDK = 26
IL2CPP = "lib/arm64-v8a/libil2cpp.so"


def verify(badging, entries):
    """Reject dev/other builds; never treat missing metadata as acceptance."""
    package = re.search(r"^package: name='([^']+)'(?:\s|$)", badging, re.M)
    checks = (
        (package is not None and package[1] == PACKAGE, "package"),
        (f"application-label:'{LABEL}'" in badging.splitlines(), "label"),
        (f"sdkVersion:'{MIN_SDK}'" in badging.splitlines(), "minSdk"),
        (not any(line.startswith("application-debuggable") for line in badging.splitlines()), "non-debuggable"),
        ("AndroidManifest.xml" in entries, "AndroidManifest.xml"),
        (IL2CPP in entries, "ARM64 IL2CPP"),
    )
    failed = [name for ok, name in checks if not ok]
    if failed:
        raise ValueError("APK incompatível com a entrega .sbs: " + ", ".join(failed))


def verify_archive(archive):
    """Check unique ZIP paths, ARM64-only layout and the IL2CPP ELF header."""
    names = archive.namelist()
    entries = set(names)
    if len(names) != len(entries):
        raise ValueError("APK com entradas ZIP duplicadas")
    if archive.testzip() is not None:
        raise ValueError("APK com entradas ZIP corrompidas")
    abis = {match[1] for name in entries
            if (match := re.fullmatch(r"lib/([^/]+)/[^/]+\.so", name))}
    if abis - {"arm64-v8a"}:
        raise ValueError("APK com ABI não prevista: " + ", ".join(sorted(abis - {"arm64-v8a"})))
    if IL2CPP in entries:
        with archive.open(IL2CPP) as stream:
            header = stream.read(64)
        # ELF64, little endian, current version, shared object, EM_AARCH64.
        if (len(header) != 64 or header[:7] != b"\x7fELF\x02\x01\x01"
                or struct.unpack_from("<HHI", header, 16) != (3, 183, 1)
                or struct.unpack_from("<H", header, 52)[0] != 64):
            raise ValueError("IL2CPP sem cabeçalho ELF ARM64 válido")
    return entries


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=Path)
    parser.add_argument("--aapt", default="aapt", help="Executável do Android SDK Build Tools")
    parser.add_argument("--source-commit", required=True, help="SHA completo do checkout usado no build")
    parser.add_argument("--asset-manifest", required=True, type=Path, help="Manifesto SHA256SUMS.txt dos assets usados")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", args.source_commit):
        parser.error("--source-commit deve ser um SHA Git completo")
    try:
        asset_manifest_hash = sha256(args.asset_manifest)
        apk_bytes = args.apk.stat().st_size
        apk_hash = sha256(args.apk)
        with ZipFile(args.apk) as archive:
            entries = verify_archive(archive)
        badging = subprocess.run(
            [args.aapt, "dump", "badging", str(args.apk.resolve())],
            capture_output=True, text=True, check=True, timeout=60,
        )
        verify(badging.stdout, entries)
        # Never emit identity for a different file from the one checked above.
        if sha256(args.apk) != apk_hash or args.apk.stat().st_size != apk_bytes:
            raise ValueError("APK alterado durante a inspeção")
        if sha256(args.asset_manifest) != asset_manifest_hash:
            raise ValueError("manifesto de assets alterado durante a inspeção")
        print(json.dumps({
            "source_commit": args.source_commit,
            "asset_manifest_sha256": asset_manifest_hash,
            "apk_sha256": apk_hash,
            "apk_bytes": apk_bytes,
            "package": PACKAGE,
            "label": LABEL,
            "min_sdk": MIN_SDK,
            "debuggable": False,
            "arm64_il2cpp": True,
            "scope": "manifest_zip_and_il2cpp_elf_header_only",
        }, ensure_ascii=False, indent=2))
    except (BadZipFile, OSError, subprocess.SubprocessError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
