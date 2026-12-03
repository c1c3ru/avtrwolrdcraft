#!/usr/bin/env python3
"""Classify exact direct resource-path hits without equating names to vehicles."""

from __future__ import annotations

import gzip
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
TASK = ROOT / "out/recon/tasks/T042"
INPUT = TASK / "world-vehicle-pet-serialized-crosswalk.jsonl.gz"
OUTPUT = TASK / "world-vehicle-direct-path-review.json"
TOKEN = re.compile(r"(?<![a-z])cars?(?![a-z])|vehicle|tractor|bus", re.I)
METHODS = [
    "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Level/LevelToddlerCarItemHandler.cs",
    "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Level/LevelSkateboardAnimationItemHandlerBase.cs",
    "out/cpp2il/DiffableCs/Assembly-CSharp/Game/Level/ContextualAnimation/LevelCAToyCarItemHandler.cs",
    "out/cpp2il/DiffableCs/Assembly-CSharp/Game/Level/ContextualAnimation/LevelCAToyCarToddlerItemHandler.cs",
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


rows = []
with gzip.open(INPUT, "rt", encoding="utf-8") as stream:
    for line in stream:
        row = json.loads(line)
        for resource_path in row.get("root_direct_prefab_resource_paths", []):
            if not TOKEN.search(resource_path):
                continue
            name = row["candidate_discovery_name"]
            if name.startswith("Toy_Car_"):
                classification = "toy_car_scene_item"
            elif name.startswith("Toddler_Car_"):
                classification = "toddler_car_scene_item_vehicle_identity_unresolved"
            else:
                classification = "unresolved_candidate"
            component_types = sorted({
                component.get("qualified_type")
                for component in row["root_game_object"].get("components", [])
                if component.get("qualified_type")
            })
            rows.append({
                "candidate_name": name,
                "resource_path": resource_path,
                "serialized_file_candidate": row["serialized_file_candidate"],
                "scene_candidate": row["scene_name_candidate"],
                "scene_binding_status": row["scene_binding_status"],
                "classification": classification,
                "root_direct_guid_joins": [
                    {"guid": join["prefab_guid"], "component_path_id": join["component_path_id"]}
                    for join in row.get("root_direct_pdprefab_joins", [])
                ],
                "root_component_types": component_types,
                "evidence_limit": "Exact serialized root/PDPrefab/GUID/resource-path join proves reference identity only; no drivable use, entitlement, selection, persistence, or runtime behavior inferred.",
            })

payload = {
    "schema_version": 1,
    "task": "T042",
    "status": "static_candidate_review_only",
    "source_crosswalk": {"path": str(INPUT.relative_to(ROOT)), "sha256": sha256(INPUT)},
    "direct_resource_path_token_hits": len(rows),
    "classification_counts": {
        key: sum(row["classification"] == key for row in rows)
        for key in sorted({row["classification"] for row in rows})
    },
    "interpretation": "All direct paths matching the car/vehicle token expression resolve to Toy_Car or Toddler_Car scene items. The toy car handlers establish toy/contextual-animation classification statically; toddler-car/skateboard handler names suggest a ride interaction but do not prove a drivable world vehicle or its entitlement. No candidate is promoted to a confirmed world vehicle.",
    "method_source_hashes": {path: sha256(ROOT / path) for path in METHODS},
    "rows": sorted(rows, key=lambda row: (row["serialized_file_candidate"], row["candidate_name"])),
}
OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output": str(OUTPUT.relative_to(ROOT)), "direct_hits": len(rows), "classifications": payload["classification_counts"]}, ensure_ascii=False))
