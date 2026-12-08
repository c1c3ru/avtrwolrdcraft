#!/usr/bin/env python3
"""Verify the packaged BuildSettings → levelN binding for the pinned Android build."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import io
from pathlib import Path
import re
import zipfile

from capstone import Cs, CS_ARCH_ARM64, CS_MODE_ARM
import UnityPy

from recon_il2cpp import Elf, atomic_json, digest
from unityfs_extract_entry import decode, read_directory

BASE = "assets/base.apk"
PACK = "assets/split_UnityDataAssetPack.apk"
ARM64 = "assets/split_config.arm64_v8a.apk"
BASE_MEMBER = "assets/bin/Data/data.unity3d"
PACK_MEMBER = "assets/bin/Data/datapack.unity3d"
PLAYER_MEMBER = "lib/arm64-v8a/libunity.so"

# Addresses in the packaged ARM64 player, not application IL2CPP methods.
# Verify the instruction and operand flow before using these anchors.
ANCHORS = {
    0xBAA660: ("adrp", "x2, #0xe6000"),
    0xBAA664: ("add", "x1, x20, #0x30"),
    0xBAA668: ("add", "x2, x2, #0x9b1"),
    0xBAA674: ("bl", "#0x410c0c"),
    0xBAA348: ("add", "x20, x0, #0x50"),
    0xBAA358: ("ldr", "x1, [x0, #0x40]"),
    0xBAA364: ("ldr", "x8, [x19, #0x60]"),
    0xBAA36C: ("adrp", "x22, #0x11c000"),
    0xBAA378: ("mov", "x21, xzr"),
    0xBAA37C: ("add", "x22, x22, #0x860"),
    0xBAA388: ("mov", "x0, x22"),
    0xBAA38C: ("mov", "w1, w21"),
    0xBAA390: ("bl", "#0x56d4e8"),
    0xBAA394: ("ldr", "x8, [x20]"),
    0xBAA39C: ("add", "x0, x8, x25"),
    0xBAA3A0: ("bl", "#0x3b65c0"),
    0xBAA3C4: ("add", "x21, x21, #1"),
    0xBAA3C8: ("add", "x25, x25, #0x28"),
    0xBAA3CC: ("cmp", "x21, x8"),
    0xBAA3D0: ("b.lo", "#0xbaa384"),
    0x56D580: ("bl", "#0x111b240"),
    0x5042AC: ("bl", "#0xbaa400"),
    0x5042C0: ("ldr", "x8, [x23, #0x40]"),
    0x5042C4: ("cmp", "x8, w22, sxtw"),
    0x5042CC: ("ldr", "x8, [x23, #0x30]"),
    0x5042DC: ("madd", "x1, x9, x22, x8"),
    0x5042E4: ("ldrsw", "x8, [x19, #0x78]"),
    0x5042E8: ("ldr", "x9, [x23, #0x50]"),
    0x5042F0: ("madd", "x1, x8, x22, x9"),
    0x5042F4: ("bl", "#0x3b66ac"),
    0x503FD0: ("bl", "#0x504238"),
    0x503FF0: ("add", "x2, x24, #0x28"),
    0x504080: ("bl", "#0x50397c"),
}


def native_evidence(data: bytes) -> dict:
    elf = Elf(data)
    decoder = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
    instructions = {}
    for address, expected in ANCHORS.items():
        offset = elf.offset(address, 4)
        encoding = data[offset:offset + 4]
        actual = next(decoder.disasm_lite(encoding, address), None)
        if not elf.executable(address) or actual is None or actual[2:] != expected:
            raise ValueError(f"unexpected Unity player instruction at {address:#x}: {actual}")
        instructions[hex(address)] = {"bytes": encoding.hex(), "instruction": " ".join(expected)}
    strings = {0xE69B1: b"scenes\0", 0x11C860: b"level%d\0"}
    for address, literal in strings.items():
        offset = elf.offset(address, len(literal))
        if data[offset:offset + len(literal)] != literal:
            raise ValueError(f"unexpected Unity player literal at {address:#x}")
    if elf.relocations.get(0x1145FA0) != 0xBAA32C:
        raise ValueError("missing Unity player table-builder relocation")
    return {
        "sha256": hashlib.sha256(data).hexdigest(),
        "instructions": instructions,
        "literals": {hex(address): literal[:-1].decode() for address, literal in strings.items()},
        "relative_relocation": {"0x1145fa0": "0xbaa32c"},
        "interpretation": [
            "The BuildSettings serializer transfers scenes at object offset 0x30; its array count is at 0x40.",
            "The relocated initializer builds a parallel string array at object offset 0x50, sized from the scenes array. Each zero-based index i is formatted with level%d and stored in slot i.",
            "The indexed scene resolver reads both the serialized path and the formatted file name at the same checked index. Its caller forwards the file-name field to the load routine.",
        ],
    }


def level_entries(stream, size: int) -> tuple[dict, dict]:
    version, player, engine, blocks, entries, packed_offset = read_directory(stream, size)
    names = Counter(entry["path"] for entry in entries)
    levels = {entry["path"]: entry for entry in entries if re.fullmatch(r"level\d+", entry["path"])}
    if any(names[name] != 1 or entry["size"] <= 0 for name, entry in levels.items()):
        raise ValueError("duplicate or empty serialized level")
    ordered = sorted(levels.values(), key=lambda entry: entry["offset"])
    raw_offset = index = bytes_seen = 0
    sha = hashlib.sha256()
    for raw_size, packed_size, flags in blocks:
        raw_end = raw_offset + raw_size
        if index < len(ordered) and ordered[index]["offset"] < raw_end:
            if raw_size > 64 * 1024 * 1024:
                raise ValueError("overlapping UnityFS block exceeds 64 MiB")
            stream.seek(packed_offset)
            decoded = decode(stream.read(packed_size), raw_size, flags)
            while index < len(ordered) and ordered[index]["offset"] < raw_end:
                entry = ordered[index]
                left = max(entry["offset"], raw_offset)
                right = min(entry["offset"] + entry["size"], raw_end)
                if right <= left:
                    raise ValueError("UnityFS entry is outside its data blocks")
                sha.update(decoded[left - raw_offset:right - raw_offset])
                bytes_seen += right - left
                if bytes_seen < entry["size"]:
                    break
                if bytes_seen != entry["size"]:
                    raise ValueError("UnityFS entry length mismatch")
                entry["sha256"] = sha.hexdigest()
                index += 1
                bytes_seen = 0
                sha = hashlib.sha256()
        raw_offset = raw_end
        packed_offset += packed_size
    if index != len(ordered):
        raise ValueError("truncated UnityFS level entries")
    return {"unityfs_version": version, "player_version": player, "unity_version": engine}, levels


def build_report(data_root: Path) -> dict:
    with zipfile.ZipFile(data_root / BASE) as archive:
        base = archive.read(BASE_MEMBER)
    base_header, base_levels = level_entries(io.BytesIO(base), len(base))
    with zipfile.ZipFile(data_root / PACK) as archive:
        info = archive.getinfo(PACK_MEMBER)
        with archive.open(info) as stream:
            pack_header, pack_levels = level_entries(stream, info.file_size)
    with zipfile.ZipFile(data_root / ARM64) as archive:
        native = native_evidence(archive.read(PLAYER_MEMBER))
    env = UnityPy.load(base)
    settings, = (obj for obj in env.objects if obj.type.name == "BuildSettings")
    scenes = settings.read_typetree()["scenes"]
    expected = {f"level{i}" for i in range(len(scenes))}
    if len(scenes) != 254 or len(set(scenes)) != len(scenes):
        raise ValueError("unexpected BuildSettings scene inventory")
    if base_levels.keys() & pack_levels.keys() or base_levels.keys() | pack_levels.keys() != expected:
        raise ValueError("APK directories do not cover each formatted file name exactly once")
    sources = {
        BASE: {**base_header, "sha256": digest(data_root / BASE), "member": BASE_MEMBER,
               "member_sha256": hashlib.sha256(base).hexdigest()},
        PACK: {**pack_header, "sha256": digest(data_root / PACK), "member": PACK_MEMBER,
               "member_zip_crc32": f"{info.CRC:08x}"},
        ARM64: {"sha256": digest(data_root / ARM64), "member": PLAYER_MEMBER, "member_sha256": native["sha256"]},
    }
    occurrences = {name: (BASE, entry) for name, entry in base_levels.items()}
    occurrences.update({name: (PACK, entry) for name, entry in pack_levels.items()})
    bindings = []
    for index, path in enumerate(scenes):
        apk, entry = occurrences[f"level{index}"]
        bindings.append({"build_index": index, "scene_path": path, "apk": apk, "unityfs_entry": entry})
    return {
        "evidence_class": "STATIC_buildsettings_native_indexed_resolver_and_raw_unityfs_directories",
        "scope": "Packaged build-scene index and UnityFS entry identity. Runtime conditions, asset references and execution remain separate.",
        "sources": sources,
        "buildsettings": {"file": settings.assets_file.name, "path_id": settings.path_id, "scene_count": len(scenes)},
        "native": native,
        "scenes": bindings,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, default=Path("reports/recon/t015_scene_binding.json"))
    args = parser.parse_args()
    report = build_report(args.data_root)
    atomic_json(args.output, report)
    print(f"{len(report['scenes'])} build indices mapped to unique packaged UnityFS entries")


if __name__ == "__main__":
    main()
