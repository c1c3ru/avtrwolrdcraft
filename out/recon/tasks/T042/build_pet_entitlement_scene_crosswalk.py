#!/usr/bin/env python3
"""Join serialized pet scene instances to prefab presets and native breed entitlement mapping."""
from __future__ import annotations

import gzip
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
INSTANCE_CROSSWALK = ROOT / "out/recon/tasks/T042/serialized-scene-prefab-crosswalk.jsonl.gz"
WORLD_REPORT = ROOT / "out/recon/tasks/T042/world-vehicles-accessories-pets.json"
ENTITLEMENT_REPORT = ROOT / "out/recon/tasks/T042/vehicle-pet-entitlement-runtime/report.json"
OUT = ROOT / "out/recon/tasks/T042/pet-entitlement-scene-crosswalk.json"
PET_PATH = re.compile(r"^Level/Animals/Level(Cat|Dog|Horse)_([A-Z])_(\d+)$")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main() -> None:
    world = json.loads(WORLD_REPORT.read_text(encoding="utf-8"))
    entitlement = json.loads(ENTITLEMENT_REPORT.read_text(encoding="utf-8"))
    preset_by_prefab = {}
    for family, data in world["pets"]["breed_preset_data"].items():
        for preset in data.get("presets", []):
            prefab = preset.get("prefab")
            if prefab and prefab != "-":
                preset_by_prefab.setdefault((family, prefab), []).append(preset)
    native_flags = {(row["spine"], row["breed_key"]): row for row in entitlement["breed_flag_map_initializer"]["entries"]}

    instances = []
    with gzip.open(INSTANCE_CROSSWALK, "rt", encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            resource_path = row["prefab_resource_record"].get("path")
            match = PET_PATH.fullmatch(resource_path or "")
            if not match:
                continue
            family, breed_letter, preset_number = match.groups()
            prefab_name = resource_path.rsplit("/", 1)[-1]
            preset_name = f"{family}_{breed_letter}_{preset_number}"
            candidates = preset_by_prefab.get((family, prefab_name), [])
            preset = candidates[0] if len(candidates) == 1 else None
            breed_key = preset.get("breed") if preset else f"Breed_{breed_letter}"
            native = native_flags.get((family, breed_key))
            if native:
                gate = {"branch": "mapped_breed_requires_inventory_flag",
                        "inventory_flag": native["flag"],
                        "evidence_class": "STATIC_native_initializer_exact_family_and_breed_key_join"}
            else:
                gate = {"branch": "dictionary_miss_returns_true",
                        "inventory_flag": None,
                        "evidence_class": "STATIC_native_CanUseBreed_miss_branch; runtime outcome not observed"}
            instances.append({
                "build_index_candidate": row["build_index_candidate"],
                "scene_name_candidate": row["scene_name_candidate"],
                "serialized_file_candidate": row["serialized_file_candidate"],
                "scene_game_object_name": row["game_object_name"],
                "scene_game_object_path_id": row["game_object_path_id"],
                "PDPrefab_component_path_id": row["component_path_id"],
                "scene_object_refs": row["scene_object_refs"],
                "pet_family": family,
                "prefab_guid": row["prefab_guid"],
                "exact_prefab_resource_path": resource_path,
                "exact_prefab_name": prefab_name,
                "prefab_path_metadata_flags": row["prefab_resource_record"].get("flags"),
                "prefab_path_flags_are_entitlement_flags": False,
                "preset_name_exact_join": preset.get("name") if preset else preset_name,
                "preset_join_status": "exact_unique_prefab_name_match" if preset else ("ambiguous_prefab_name_match" if candidates else "no_preset_row_match"),
                "preset_breed": breed_key if preset else None,
                "preset_default": preset.get("default") if preset else None,
                "native_entitlement_gate": gate,
                "binding_status": row["binding_status"],
                "evidence_chain": ["serialized PDPrefab component path ID", "_prefabGuid", "PrefabGuidPaths exact GUID path",
                                   "pet preset exact prefab name", "native breed/flag initializer exact family and breed key"],
            })

    instances.sort(key=lambda x: (x["build_index_candidate"], x["scene_game_object_path_id"], x["scene_game_object_name"]))
    summary = {
        "scene_pet_prefab_instances": len(instances),
        "exact_unique_preset_joins": sum(row["preset_join_status"] == "exact_unique_prefab_name_match" for row in instances),
        "unmatched_or_ambiguous_preset_joins": sum(row["preset_join_status"] != "exact_unique_prefab_name_match" for row in instances),
        "instances_by_family": {},
        "instances_by_entitlement_branch": {},
        "distinct_entitlement_flags": sorted({row["native_entitlement_gate"]["inventory_flag"] for row in instances if row["native_entitlement_gate"]["inventory_flag"]}),
    }
    for row in instances:
        family = row["pet_family"]
        branch = row["native_entitlement_gate"]["branch"]
        summary["instances_by_family"][family] = summary["instances_by_family"].get(family, 0) + 1
        summary["instances_by_entitlement_branch"][branch] = summary["instances_by_entitlement_branch"].get(branch, 0) + 1
    out = {
        "status": "static_exact_serialized_prefab_to_preset_and_gate_crosswalk_runtime_unobserved",
        "sources": {
            "serialized_scene_prefab_crosswalk": {"path": str(INSTANCE_CROSSWALK.relative_to(ROOT)), "sha256": sha256(INSTANCE_CROSSWALK)},
            "pet_preset_data": {"path": str(WORLD_REPORT.relative_to(ROOT)), "sha256": sha256(WORLD_REPORT)},
            "native_entitlement_report": {"path": str(ENTITLEMENT_REPORT.relative_to(ROOT)), "sha256": sha256(ENTITLEMENT_REPORT)},
        },
        "summary": summary,
        "limitations": ["BuildSettings path/index to level payload remains an inferred association.",
                        "Preset and native gate joins describe shipped static data/code; no UI click, inventory response, or runtime spawn was observed.",
                        "PrefabGuidPaths flags are resource metadata, not InventoryFlagType entitlement flags."],
        "instances": instances,
    }
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(OUT.relative_to(ROOT)), **summary}, ensure_ascii=False))


if __name__ == "__main__":
    main()
