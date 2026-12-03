#!/usr/bin/env python3
"""Crosswalk serialized avatar/animal components in T042 static scene payloads."""
from pathlib import Path
import hashlib
import json
import gzip

ROOT = Path(__file__).resolve().parents[5]
OUT = Path(__file__).resolve().parent
SCENES = ROOT / "out/recon/tasks/T042/scene-contracts"
INDEX = ROOT / "out/recon/tasks/T042/scene-child-index.json"
MATRIX = ROOT / "out/recon/tasks/T032/families/animal-matrix.json"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hierarchy(row, by_go):
    names = [row.get("name", "")]
    seen = {row.get("game_object_path_id")}
    current = row
    while current.get("parent_game_object_path_id") is not None:
        parent_id = current["parent_game_object_path_id"]
        if parent_id in seen or parent_id not in by_go:
            break
        seen.add(parent_id)
        current = by_go[parent_id]
        names.append(current.get("name", ""))
    return list(reversed(names))


matrix = json.loads(MATRIX.read_text())
species = {item["type"].split(".")[-1]: item for item in matrix["species"]}
avatar_types = {
    "LevelCharacter": {
        "type": "PWC.Level.LevelCharacter",
        "family": "character",
        "direct_ILevelAvatar": True,
        "classification_source": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Level/LevelCharacter.cs",
    },
    "LevelToddler": {
        "type": "PWC.Level.LevelToddler",
        "family": "toddler",
        "direct_ILevelAvatar": True,
        "classification_source": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Level/LevelToddler.cs",
    },
    "LevelBaby": {
        "type": "PWC.Level.LevelBaby",
        "family": "baby",
        "direct_ILevelAvatar": True,
        "classification_source": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Level/LevelBaby.cs",
    },
}
for short, item in species.items():
    avatar_types[short] = {
        "type": item["type"],
        "family": item["category"],
        "direct_ILevelAvatar": item["implements_ILevelAvatar_directly"],
        "classification_source": item["source"],
    }

scene_index = json.loads(INDEX.read_text())
scene_by_payload = {
    scene.get("serialized_file_candidate"): scene
    for scene in scene_index["scenes"]
    if scene.get("serialized_file_candidate")
}
character_dump = ROOT / "out/mb/PWC.Level.LevelCharacter.jsonl.gz"
character_data = {
    (row.get("_file"), row.get("_path_id")): row
    for row in (json.loads(line) for line in gzip.open(character_dump, "rt"))
}
avatar_map_dump = ROOT / "out/mb/PWC.Level.LevelSceneAvatarMap.jsonl.gz"
scene_avatar_maps = [json.loads(line) for line in gzip.open(avatar_map_dump, "rt")]
avatar_map_by_key = {}
for map_row in scene_avatar_maps:
    for avatar in map_row.get("avatars", []):
        avatar_map_by_key.setdefault((avatar.get("id"), avatar.get("sceneGuid")), []).append((map_row, avatar))

instances = []
sources = []
files = sorted(SCENES.glob("level*/objects.jsonl"))
for objects_path in files:
    payload = objects_path.parent.name
    rows = [json.loads(line) for line in objects_path.open()]
    by_go = {row["game_object_path_id"]: row for row in rows}
    scene_ref = scene_by_payload.get(payload)
    source_rel = objects_path.relative_to(ROOT).as_posix()
    sources.append({"path": source_rel, "sha256": sha(objects_path)})
    for row in rows:
        for component in row.get("components", []):
            raw_type = component.get("qualified_type") or component.get("script", {}).get("name")
            short = raw_type.split(".")[-1] if raw_type else None
            classification = avatar_types.get(short)
            if not classification:
                continue
            scene_object = next(
                (c.get("serialized_pdsceneobject") for c in row.get("components", [])
                 if c.get("qualified_type") == "PWC.PersistentData.PDSceneObject"),
                None,
            )
            prefab = next(
                (c.get("serialized_pdprefab") for c in row.get("components", [])
                 if c.get("qualified_type") == "PWC.PersistentData.PDPrefab"),
                None,
            )
            prefab = prefab or {}
            prefab_record = prefab.get("prefab_resource_record") or {}
            serialized_fields = character_data.get((payload, component["path_id"])) if short == "LevelCharacter" else None
            avatar_map_matches = []
            if serialized_fields:
                avatar_map_matches = avatar_map_by_key.get((serialized_fields.get("_sceneCharacterId"), (scene_object or {}).get("scene_guid")), [])
            instances.append({
                "scene_payload": payload,
                "scene_binding": {
                    "build_index": scene_ref.get("build_index") if scene_ref else None,
                    "scene_path": scene_ref.get("scene_path") if scene_ref else None,
                    "scene_name": scene_ref.get("scene_name") if scene_ref else None,
                    "status": scene_ref.get("serialized_binding_status") if scene_ref else "no_buildsettings_candidate",
                },
                "game_object": {
                    "path_id": row["game_object_path_id"],
                    "name": row.get("name"),
                    "active_self_serialized": row.get("active_self"),
                    "parent_path": hierarchy(row, by_go),
                },
                "component": {
                    "path_id": component["path_id"],
                    "serialized_type": raw_type,
                    "declared_type": classification["type"],
                    "family": classification["family"],
                    "direct_ILevelAvatar": classification["direct_ILevelAvatar"],
                    "classification_source": classification["classification_source"],
                },
                "co_component_types": sorted({
                    c.get("qualified_type") or c.get("script", {}).get("name")
                    for c in row.get("components", [])
                    if c.get("path_id") != component["path_id"] and (c.get("qualified_type") or c.get("script", {}).get("name"))
                }),
                "transform_local_position": row.get("transform", {}).get("local_position"),
                "scene_guid": (scene_object or {}).get("scene_guid"),
                "serialized_character_fields": ({
                    "scene_character_id": serialized_fields.get("_sceneCharacterId"),
                    "is_character_locked_to_place": serialized_fields.get("_isCharacterLockedToPlace"),
                    "use_manual_init": serialized_fields.get("_useManualInit"),
                    "source_file": serialized_fields.get("_file"),
                    "source_component_path_id": serialized_fields.get("_path_id"),
                } if serialized_fields else None),
                "level_scene_avatar_map_matches": [{
                    "map_name": map_row.get("m_Name"),
                    "map_path_id": map_row.get("_path_id"),
                    "map_source_file": map_row.get("_file"),
                    "id": avatar.get("id"),
                    "scene_guid": avatar.get("sceneGuid"),
                    "is_on_phone": avatar.get("isOnPhone"),
                    "position": avatar.get("position"),
                } for map_row, avatar in avatar_map_matches],
                "prefab": {
                    "guid": prefab.get("prefab_guid"),
                    "resource_path": prefab_record.get("path"),
                    "evidence_class": prefab_record.get("evidence_class"),
                },
                "evidence_class": "STATIC_serialized_component_GO_transform_and_PDSceneObject_join",
                "source": source_rel,
            })

result = {
    "schema_version": 1,
    "task_id": "T032",
    "evidence_type": "static_serialized_scene_crosswalk",
    "target": matrix["target"],
    "source_artifacts": [
        {"path": MATRIX.relative_to(ROOT).as_posix(), "sha256": sha(MATRIX)},
        {"path": INDEX.relative_to(ROOT).as_posix(), "sha256": sha(INDEX)},
        {"path": character_dump.relative_to(ROOT).as_posix(), "sha256": sha(character_dump)},
        {"path": avatar_map_dump.relative_to(ROOT).as_posix(), "sha256": sha(avatar_map_dump)},
        *sources,
    ],
    "scene_payload_count": len(files),
    "instance_count": len(instances),
    "limitations": [
        "T042 BuildSettings-to-levelN linkage remains inferred; this crosswalk keys exact source payload names.",
        "active_self is serialized state, not proof that the scene was loaded or the object active at runtime.",
        "Transform values are local coordinates, not computed world positions or movement trajectories.",
        "ILevelAvatar classification is type/interface metadata, not proof of NPC autonomy or user-facing role.",
        "The 253 scene payloads have static inventory only; external prefab references and runtime spawn/activation remain outside this join.",
    ],
    "summary": {},
    "instances": sorted(instances, key=lambda x: (x["scene_payload"], x["game_object"]["path_id"], x["component"]["path_id"])),
}
for instance in result["instances"]:
    key = (instance["component"]["declared_type"], instance["component"]["direct_ILevelAvatar"])
    label = f"{key[0]}|ILevelAvatar={str(key[1]).lower()}"
    result["summary"][label] = result["summary"].get(label, 0) + 1
output = OUT / "scene-avatar-crosswalk.json"
output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
print(f"{len(files)} scene payloads scanned; {len(instances)} typed Character/Animal components joined")
for label, count in sorted(result["summary"].items()):
    print(f"{label}: {count}")
