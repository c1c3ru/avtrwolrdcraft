#!/usr/bin/env python3
"""Separate pet-token scene props from exact animal prefab instances."""

from __future__ import annotations

import gzip
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
TASK = ROOT / "out/recon/tasks/T042"
WORLD = TASK / "world-vehicle-pet-serialized-crosswalk.jsonl.gz"
PETS = TASK / "pet-entitlement-scene-crosswalk.json"
OUTPUT = TASK / "world-pet-direct-path-review.json"
TOKEN = re.compile(r"(?<![a-z])pets?(?![a-z])|(?<![a-z])cats?(?![a-z])|(?<![a-z])dogs?(?![a-z])|(?<![a-z])horses?(?![a-z])", re.I)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


rows = []
with gzip.open(WORLD, "rt", encoding="utf-8") as stream:
    for line in stream:
        row = json.loads(line)
        for resource_path in row.get("root_direct_prefab_resource_paths", []):
            if not TOKEN.search(resource_path):
                continue
            if "/SceneItems/Level_PetShop_" in resource_path:
                classification = "pet_shop_scene_item_prop_or_supply"
            elif "/Plushie_Dog_" in resource_path:
                classification = "plushie_prop_not_animal_prefab"
            elif resource_path.startswith("Level/CrossItems/"):
                classification = "cross_scene_item_food_sign_or_craft_resource"
            elif "/Animals/" in resource_path:
                classification = "animal_prefab_path_candidate"
            else:
                classification = "other_pet_token_resource_unresolved"
            rows.append({
                "candidate_name": row["candidate_discovery_name"],
                "resource_path": resource_path,
                "serialized_file_candidate": row["serialized_file_candidate"],
                "scene_candidate": row["scene_name_candidate"],
                "scene_binding_status": row["scene_binding_status"],
                "classification": classification,
                "root_direct_guid_joins": [
                    {"guid": join["prefab_guid"], "component_path_id": join["component_path_id"]}
                    for join in row.get("root_direct_pdprefab_joins", [])
                ],
                "evidence_limit": "Exact serialized root/PDPrefab/GUID/resource-path join proves reference identity; token match does not prove the root is an animal, an active pet, or entitlement use.",
            })

pet_crosswalk = json.loads(PETS.read_text(encoding="utf-8"))
pet_rows = [{
    "scene_candidate": row["scene_name_candidate"],
    "serialized_file_candidate": row["serialized_file_candidate"],
    "game_object_name": row["scene_game_object_name"],
    "scene_game_object_path_id": row["scene_game_object_path_id"],
    "prefab_guid": row["prefab_guid"],
    "exact_prefab_resource_path": row["exact_prefab_resource_path"],
    "preset_name_exact_join": row["preset_name_exact_join"],
    "pet_family": row["pet_family"],
    "preset_breed": row["preset_breed"],
    "preset_default": row["preset_default"],
    "native_entitlement_gate_branch": row["native_entitlement_gate"]["branch"],
    "inventory_flag": row["native_entitlement_gate"]["inventory_flag"],
    "scene_binding_status": row["binding_status"],
} for row in pet_crosswalk["instances"]]

counts = {}
for row in rows:
    counts[row["classification"]] = counts.get(row["classification"], 0) + 1
payload = {
    "schema_version": 1,
    "task": "T042",
    "status": "static_reference_review_runtime_unobserved",
    "source_hashes": {
        str(WORLD.relative_to(ROOT)): sha256(WORLD),
        str(PETS.relative_to(ROOT)): sha256(PETS),
    },
    "pet_token_direct_resource_path_reference_count": len(rows),
    "pet_token_direct_resource_path_classification_counts": counts,
    "token_hit_interpretation": "The direct path hits are pet-shop scene items or cross-scene resources; none is a Level/Animals path. Pet token hits therefore do not identify pet entities.",
    "exact_animal_prefab_instance_count": len(pet_rows),
    "exact_animal_prefab_instances": pet_rows,
    "animal_join_interpretation": "The separate exact serialized crosswalk identifies six Level/Animals prefab instances (four cats, two dogs) joined by GUID to exact pet presets and native breed keys. All six hit the dictionary-miss branch with no mapped InventoryFlagType; shipped static code/data does not prove runtime gate result or user access.",
    "limitations": [
        "BuildSettings index-to-payload binding remains inferred.",
        "PrefabGuidPaths flags are resource metadata, not InventoryFlagType entitlement values.",
        "No pet-maker UI action, inventory response, runtime gate, save/relaunch, or in-world spawn/use was observed.",
    ],
    "direct_path_rows": sorted(rows, key=lambda row: (row["serialized_file_candidate"], row["resource_path"], row["candidate_name"])),
}
OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output": str(OUTPUT.relative_to(ROOT)), "path_references": len(rows), "path_classifications": counts, "exact_animal_instances": len(pet_rows)}, ensure_ascii=False))
