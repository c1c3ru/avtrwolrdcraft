#!/usr/bin/env python3
"""Join serialized character walk-cycle override components to resource owners."""
import gzip
import hashlib
import json
from pathlib import Path

import UnityPy

ROOT = Path(__file__).resolve().parents[5]
OUT = Path(__file__).resolve().parent
ASSET = ROOT / "out/assets/resources.assets"
SOURCE = ROOT / "out/mb/PWC.Level.LevelCharacterMovementOverrideHandler.jsonl.gz"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


rows = [json.loads(line) for line in gzip.open(SOURCE, "rt", encoding="utf-8")]
env = UnityPy.load(str(ASSET))
objects = {obj.path_id: obj for obj in env.objects}


def tree(path_id):
    return objects[path_id].read_typetree()


instances = []
for row in rows:
    go_id = row["m_GameObject"]["m_PathID"]
    go = tree(go_id)
    transforms = [
        c["component"]["m_PathID"]
        for c in go["m_Component"]
        if objects[c["component"]["m_PathID"]].type.name in ("Transform", "RectTransform")
    ]
    assert len(transforms) == 1
    chain = []
    seen = set()
    transform_id = transforms[0]
    while transform_id:
        assert transform_id not in seen
        seen.add(transform_id)
        transform = tree(transform_id)
        game_object_ref = transform["m_GameObject"]
        assert game_object_ref.get("m_FileID", 0) == 0
        owner = tree(game_object_ref["m_PathID"])
        chain.append({"game_object_path_id": game_object_ref["m_PathID"], "name": owner["m_Name"]})
        parent = transform.get("m_Father", {})
        assert parent.get("m_FileID", 0) == 0
        transform_id = parent.get("m_PathID", 0)
    chain.reverse()
    instances.append({
        "component_path_id": row["_path_id"],
        "game_object_path_id": go_id,
        "game_object_name": go["m_Name"],
        "hierarchy_root_to_owner": chain,
        "movement_cycles_walk_override": row["_movementCyclesWalkOverride"],
        "source_file": row["_file"],
    })

assert len(instances) == 2
assert {x["game_object_name"] for x in instances} == {"Crutches_01_L158", "Crutches_02_L158"}
assert {x["movement_cycles_walk_override"] for x in instances} == {"Track_Animations/Forced_To_Crutch"}

result = {
    "schema_version": 1,
    "task_id": "T032",
    "evidence_type": "static serialized resource component and Unity owner join",
    "resources_assets_sha256": sha(ASSET),
    "component_source": SOURCE.relative_to(ROOT).as_posix(),
    "component_source_sha256": sha(SOURCE),
    "component_count": len(instances),
    "instances": instances,
    "limits": [
        "Resource serialization proves the override string and owner names, not that either item was held at runtime.",
        "The handler changes a walk-cycle animation name; this is animation selection, not character position or autonomous navigation.",
    ],
}
path = OUT / "walk-overrides.json"
path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"components": len(instances), "owners": sorted(x["game_object_name"] for x in instances), "cycle": instances[0]["movement_cycles_walk_override"]}))
