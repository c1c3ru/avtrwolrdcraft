#!/usr/bin/env python3
"""Re-extract every BuildSettings level payload from the Unity data APK and build T042 static inventories."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import shutil
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
APK = ROOT / "assets/split_UnityDataAssetPack.apk"
INDEX = ROOT / "out/recon/tasks/T042/scene-child-index.json"
EXTRACTOR = ROOT / "tools/unityfs_extract_entry.py"
BUILDER = ROOT / "out/recon/tasks/T042/build_static_scene_contracts.py"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load module: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    report = json.loads(INDEX.read_text(encoding="utf-8"))
    candidate_files = {row["serialized_file_candidate"] for row in report["scenes"]}
    extractor = load_module("t042_unityfs_extract", EXTRACTOR)
    builder = load_module("t042_scene_contract_builder", BUILDER)
    apk_digest = sha256(APK)
    with tempfile.TemporaryDirectory(prefix="t042-scene-contracts-") as temp:
        tempdir = Path(temp)
        bundle = tempdir / "datapack.unity3d"
        payload_dir = tempdir / "payloads"
        payload_dir.mkdir()
        with zipfile.ZipFile(APK) as archive, archive.open("assets/bin/Data/datapack.unity3d") as source, bundle.open("wb") as target:
            shutil.copyfileobj(source, target, 8 * 1024 * 1024)
        with bundle.open("rb") as source:
            version, player, engine, _blocks, entries, _data_start = extractor.read_directory(source, bundle.stat().st_size)
        packaged = {row["path"] for row in entries if re.fullmatch(r"level\d+", row["path"])}
        targets = sorted(candidate_files & packaged, key=lambda x: int(x.removeprefix("level")))
        if len(targets) != 253:
            raise ValueError(f"expected 253 packaged level payloads, found {len(targets)}")
        for i, entry in enumerate(targets, 1):
            extractor.extract(bundle, entry, payload_dir / entry)
            if i % 50 == 0 or i == len(targets):
                print(f"extracted {i}/{len(targets)} level payloads")
        source_container = {
            "path": str(APK.relative_to(ROOT)),
            "sha256": apk_digest,
            "member": "assets/bin/Data/datapack.unity3d",
            "unityfs_version": version,
            "unity_version": engine,
            "player_version": player,
            "packaged_level_payload_count": len(packaged),
            "buildsettings_candidate_payload_count": len(targets),
        }
        builder.main(payload_dir, source_container)
        updated = json.loads(INDEX.read_text(encoding="utf-8"))
        updated["scene_payload_source"] = source_container
        INDEX.write_text(json.dumps(updated, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(json.dumps({"scene_payload_source": source_container,
                          "locally_inspected_payload_candidates": updated["summary"]["locally_inspected_payload_candidates"],
                          "paths_without_payload_body": updated["summary"]["paths_without_locally_inspected_payload_candidate"],
                          "exact_cached_root_crosschecks": updated["summary"]["raw_payloads_exactly_crosschecked_against_cached_roots"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
