#!/usr/bin/env python3
"""Build the T042 roster for every packaged BuildSettings scene path."""
from __future__ import annotations

import hashlib
import gzip
import json
import re
import zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "out/recon/tasks/T042/scene-child-index.json"
APK = ROOT / "apk/base.apk"
ASSET_DIRECTORY = ROOT / "out/assets/avatar-bundle-directory.json"
SCENE_ROOTS = ROOT / "out/scene_roots.json"
ASSET_REPORT = ROOT / "out/recon/tasks/T042/world-vehicles-accessories-pets.json"
LEVEL_INFO = ROOT / "out/mb/PWC.Level.LevelSceneInfo.jsonl.gz"
PREFAB_GUID_PATHS = ROOT / "out/mb/PWC.PersistentData.PrefabGuidPaths.jsonl.gz"
PDPREFAB_DUMP = ROOT / "out/mb/PWC.PersistentData.PDPrefab.jsonl.gz"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def normalize_name(value: str) -> str:
    return re.sub(r"[^a-z0-9]", "", value.casefold()).removeprefix("level")


def classify(path: str) -> tuple[str, str | None]:
    parts = Path(path).parts
    name = Path(path).stem
    lower = path.casefold()
    if "/towns/ugc/scenes/" in lower:
        return "ugc_or_layout_scene", "Towns/UGC"
    if "/towns/" in lower and "/scenes/" in lower:
        town = parts[parts.index("Towns") + 1] if "Towns" in parts else None
        return "town_location_scene", town
    if "/game/general/scenes/" in lower:
        special = {"home": "home_shell", "world": "world_map", "vacation": "world_or_mode_root",
                   "stardustcity": "world_or_mode_root", "countryside": "world_or_mode_root",
                   "snowymountain": "world_or_mode_root", "college": "world_or_mode_root"}
        return special.get(name.casefold(), "general_game_scene"), "Game/General"
    if "/gamestore/scenes/" in lower or "/game/store/scenes/" in lower:
        return "store_flow_scene", "Game/Store"
    if "/avatarmakerlobby/scenes/" in lower:
        return "avatar_maker_lobby", "PazuWorldCore"
    if "/avatarmaker/scenes/" in lower:
        return "avatar_or_car_maker", "PazuWorldCore"
    if "/psdtolevel/scenes/" in lower or "/tmpwork/" in lower or "/editorapp/scenes/" in lower:
        return "editor_or_level_authoring_auxiliary", parts[1] if len(parts) > 1 else None
    if "/skillsystem/scenes/" in lower:
        return "skill_mode_auxiliary", "PazuWorldCore"
    if "/awcloud/scenes/" in lower:
        return "cloud_flow_auxiliary", "PazuWorldCore"
    if "/pazucore/" in lower:
        return "platform_or_onboarding_auxiliary", "PazuCore"
    return "unclassified_path_family", parts[1] if len(parts) > 1 else None


def main() -> None:
    import UnityPy

    with zipfile.ZipFile(APK) as archive:
        data = archive.read("assets/bin/Data/data.unity3d")
    env = UnityPy.load(data)
    settings = [obj.read_typetree() for obj in env.objects if obj.type.name == "BuildSettings"]
    if len(settings) != 1 or not settings[0].get("scenes"):
        raise ValueError(f"expected exactly one nonempty BuildSettings; found {len(settings)}")
    scene_paths = settings[0]["scenes"]
    if len(scene_paths) != 254 or len(set(scene_paths)) != len(scene_paths):
        raise ValueError(f"expected 254 unique BuildSettings paths, got {len(scene_paths)}")

    available = {row["path"] for row in json.loads(ASSET_DIRECTORY.read_text(encoding="utf-8"))}
    roots_by_file: Counter[str] = Counter(row["file"] for row in json.loads(SCENE_ROOTS.read_text(encoding="utf-8")))
    world_assets = json.loads(ASSET_REPORT.read_text(encoding="utf-8"))
    groups = {row["scene_key"].casefold(): row for row in world_assets["maps"]["scenes"]}
    groups_by_normalized_name: dict[str, list[dict]] = {}
    for group in world_assets["maps"]["scenes"]:
        groups_by_normalized_name.setdefault(normalize_name(group["scene_key"]), []).append(group)
    build_names = {Path(path).stem.casefold() for path in scene_paths}
    with gzip.open(LEVEL_INFO, "rt", encoding="utf-8") as stream:
        level_info_rows = [json.loads(line) for line in stream if line.strip()]
    level_info = {row["m_Name"].casefold(): row for row in level_info_rows}
    if len(level_info) != len(level_info_rows):
        raise ValueError("LevelSceneInfo has duplicate names; exact-name join is ambiguous")
    scene_path_by_name = {Path(path).stem.casefold(): path for path in scene_paths}
    def normalize_level_prefix(name: str) -> str:
        folded = name.casefold()
        return folded.removeprefix("level_")

    level_info_by_normalized_name: dict[str, list[dict]] = {}
    for info_row in level_info_rows:
        level_info_by_normalized_name.setdefault(normalize_level_prefix(info_row["m_Name"]), []).append(info_row)
    with gzip.open(PREFAB_GUID_PATHS, "rt", encoding="utf-8") as stream:
        guid_path_tables = [json.loads(line) for line in stream if line.strip()]
    if len(guid_path_tables) != 1:
        raise ValueError(f"expected one PrefabGuidPaths table, found {len(guid_path_tables)}")
    prefab_path_rows = guid_path_tables[0]["paths"]
    prefab_by_guid = {row["guid"].casefold(): row for row in prefab_path_rows}
    if len(prefab_by_guid) != len(prefab_path_rows):
        raise ValueError("PrefabGuidPaths contains duplicate GUIDs; prefab path join is ambiguous")
    default_guid_set = {prefab_row["PrefabGuid"].casefold()
                        for row in level_info_rows
                        for prefab_row in row.get("levelDefaultPerfabsData", [])
                        if prefab_row.get("PrefabGuid")}
    pdprefab_by_guid: dict[str, list[dict]] = {}
    pdprefab_row_count = 0
    with gzip.open(PDPREFAB_DUMP, "rt", encoding="utf-8") as stream:
        for line in stream:
            if not line.strip():
                continue
            pdprefab_row_count += 1
            row = json.loads(line)
            guid = row.get("_prefabGuid", "").casefold()
            if guid in default_guid_set:
                pdprefab_by_guid.setdefault(guid, []).append({"serialized_file": row["_file"], "path_id": row["_path_id"]})
    default_prefab_usage: dict[str, dict[str, object]] = {}
    default_prefab_rows = 0
    default_prefab_resolved_rows = 0
    for row in level_info_rows:
        scene_name = row["m_Name"]
        scene_path = scene_path_by_name.get(scene_name.casefold(), "")
        for prefab_row in row.get("levelDefaultPerfabsData", []):
            guid = prefab_row.get("PrefabGuid")
            if not guid:
                continue
            usage = default_prefab_usage.setdefault(guid, {"scene_names": set(), "scene_paths": set(), "main_scene_guids": set()})
            usage["scene_names"].add(scene_name)
            if scene_path:
                usage["scene_paths"].add(scene_path)
            if prefab_row.get("MainSceneGuid"):
                usage["main_scene_guids"].add(prefab_row["MainSceneGuid"])
            usage["asset_path_row"] = prefab_by_guid.get(guid.casefold())
            usage["serialized_PDPrefab_instances"] = pdprefab_by_guid.get(guid.casefold(), [])
            default_prefab_rows += 1
            default_prefab_resolved_rows += bool(usage["asset_path_row"])

    rows = []
    role_counts: Counter[str] = Counter()
    group_matches = 0
    level_info_matches = 0
    payload_matches = 0
    for index, path in enumerate(scene_paths):
        name = Path(path).stem
        role, family = classify(path)
        serialized_candidate = f"level{index}"
        group = groups.get(name.casefold())
        normalized_groups = [] if group else groups_by_normalized_name.get(normalize_name(name), [])
        scene_info = level_info.get(name.casefold())
        alias_info = [row for row in level_info_by_normalized_name.get(normalize_level_prefix(name), [])
                      if row is not scene_info]
        child_hash = hashlib.sha256(f"{index}:{path}".encode()).hexdigest()[:12]
        enriched_default_prefabs = []
        if scene_info:
            for prefab_row in scene_info.get("levelDefaultPerfabsData", []):
                guid = prefab_row.get("PrefabGuid")
                prefab_asset = prefab_by_guid.get(guid.casefold()) if guid else None
                enriched_default_prefabs.append({
                    **prefab_row,
                    "prefab_path_record": ({"path": prefab_asset["path"], "flags": prefab_asset.get("flags"),
                                             "dimensions": prefab_asset.get("dimentions"),
                                             "evidence_class": "STATIC_exact_GUID_join"} if prefab_asset else None),
                    "prefab_path_status": "exact_GUID_match" if prefab_asset else "unknown_GUID_not_in_cached_table",
                    "serialized_PDPrefab_instance_count": len(pdprefab_by_guid.get(guid.casefold(), [])) if guid else 0,
                    "serialized_PDPrefab_files": sorted({instance["serialized_file"] for instance in pdprefab_by_guid.get(guid.casefold(), [])}) if guid else [],
                })
        rows.append({
            "child_id": f"T042/SCENE/{index:03d}-{child_hash}",
            "build_index": index,
            "scene_path": path,
            "scene_name": name,
            "static_path_classification": role,
            "path_family": family,
            "classification_basis": "BuildSettings path and filename only; scene contents/role are not asserted from names",
            "serialized_file_candidate": serialized_candidate,
            "serialized_binding_status": "INFERRED_build_index_convention_not_independently_verified",
            "candidate_payload_present": serialized_candidate in available,
            "cached_root_count_for_candidate": roots_by_file.get(serialized_candidate, 0),
            "exact_name_sceneitem_group": group,
            "normalized_sceneitem_group_name_candidates": [
                {**candidate, "evidence_class": "STATIC_normalized_name_candidate_only"}
                for candidate in normalized_groups
            ],
            "exact_name_level_scene_info": ({
                "serialized_file": scene_info["_file"],
                "path_id": scene_info["_path_id"],
                "enabled": scene_info.get("m_Enabled"),
                "flags": scene_info.get("flags"),
                "bulk_data_asset_count": len(scene_info.get("bulkDataAssets", [])),
                "default_prefab_rows": enriched_default_prefabs,
                "evidence_class": "STATIC_cached_dump_exact_name_join",
                "source_reextraction_verified_this_run": False,
            } if scene_info else None),
            "normalized_level_prefix_scene_info_candidates": [
                {"name": row["m_Name"], "serialized_file": row["_file"], "path_id": row["_path_id"],
                 "evidence_class": "STATIC_normalized_name_candidate_only"}
                for row in alias_info
            ],
            "child_status": "pending_scene_contract",
            "required_child_outputs": ["scene-contract.json", "objects.jsonl", "unknowns.jsonl", "result.json"],
            "scene_acceptance_status": "not_evaluated",
        })
        role_counts[role] += 1
        group_matches += group is not None
        level_info_matches += scene_info is not None
        payload_matches += serialized_candidate in available

    report = {
        "status": "all_buildsettings_paths_rostered_static_path_classification_only",
        "source": {
            "apk": {"path": str(APK.relative_to(ROOT)), "sha256": sha256(APK)},
            "buildsettings_member": "assets/bin/Data/data.unity3d",
            "buildsettings_object_count": len(settings),
            "scene_path_count": len(scene_paths),
            "asset_bundle_directory": {"path": str(ASSET_DIRECTORY.relative_to(ROOT)), "sha256": sha256(ASSET_DIRECTORY)},
            "scene_roots": {"path": str(SCENE_ROOTS.relative_to(ROOT)), "sha256": sha256(SCENE_ROOTS)},
            "world_resource_summary": {"path": str(ASSET_REPORT.relative_to(ROOT)), "sha256": sha256(ASSET_REPORT)},
            "level_scene_info_dump": {"path": str(LEVEL_INFO.relative_to(ROOT)), "sha256": sha256(LEVEL_INFO),
                                      "records": len(level_info_rows)},
            "prefab_guid_paths_dump": {"path": str(PREFAB_GUID_PATHS.relative_to(ROOT)),
                                       "sha256": sha256(PREFAB_GUID_PATHS), "records": len(prefab_path_rows)},
            "pd_prefab_dump": {"path": str(PDPREFAB_DUMP.relative_to(ROOT)),
                               "sha256": sha256(PDPREFAB_DUMP), "records": pdprefab_row_count},
        },
        "summary": {
            "unique_paths": len({r["scene_path"] for r in rows}),
            "deterministic_scene_child_ids": len({r["child_id"] for r in rows}),
            "static_path_classification_counts": dict(sorted(role_counts.items())),
            "exact_sceneitem_group_name_matches": group_matches,
            "normalized_sceneitem_group_name_candidates": sum(bool(r["normalized_sceneitem_group_name_candidates"]) for r in rows),
            "exact_level_scene_info_name_matches": level_info_matches,
            "normalized_level_prefix_scene_info_candidates": sum(bool(r["normalized_level_prefix_scene_info_candidates"]) for r in rows),
            "buildsettings_paths_without_level_scene_info_record": len(scene_paths) - level_info_matches,
            "level_scene_info_records_without_buildsettings_name": len(level_info_rows) - level_info_matches,
            "default_prefab_rows_in_level_scene_info": default_prefab_rows,
            "unique_default_prefab_guids": len(default_prefab_usage),
            "default_prefab_rows_resolved_by_GUID": default_prefab_resolved_rows,
            "unique_default_prefab_guids_resolved_by_GUID": sum(bool(v["asset_path_row"]) for v in default_prefab_usage.values()),
            "unique_default_prefab_guids_found_in_PDPrefab": sum(bool(v["serialized_PDPrefab_instances"]) for v in default_prefab_usage.values()),
            "serialized_PDPrefab_instances_for_default_prefabs": sum(len(v["serialized_PDPrefab_instances"]) for v in default_prefab_usage.values()),
            "buildsettings_paths_without_exact_sceneitem_group": len(scene_paths) - group_matches,
            "sceneitem_groups_without_exact_buildsettings_name": sum(key not in build_names for key in groups),
            "build_index_named_payload_candidates_present": payload_matches,
            "payload_candidates_absent": [r["build_index"] for r in rows if not r["candidate_payload_present"]],
            "all_scene_contracts_pending": all(r["scene_acceptance_status"] == "not_evaluated" for r in rows),
        },
        "limitations": [
            "The path category is a taxonomy of the BuildSettings path, not a verified gameplay/editor classification from scene contents.",
            "level<build_index> payload matches are naming/index candidates only; the scene-to-payload binding was not independently established.",
            "An exact sceneitem group name match does not establish that every scene object or component is represented by that resource group.",
            "Every scene child remains pending hierarchy, component, prefab, reference, spawn/default, access, and behavior review.",
        ],
        "unmatched_name_candidates": {
            "buildsettings_paths_without_exact_sceneitem_group": [
                {"build_index": i, "scene_path": path, "scene_name": Path(path).stem}
                for i, path in enumerate(scene_paths) if Path(path).stem.casefold() not in groups
            ],
            "sceneitem_groups_without_exact_buildsettings_name": [row for key, row in sorted(groups.items())
                                                                   if key not in build_names],
            "buildsettings_paths_without_level_scene_info_record": [
                {"build_index": i, "scene_path": path, "scene_name": Path(path).stem}
                for i, path in enumerate(scene_paths) if Path(path).stem.casefold() not in level_info
            ],
            "level_scene_info_records_without_buildsettings_name": [row["m_Name"] for row in level_info_rows
                                                                     if row["m_Name"].casefold() not in scene_path_by_name],
            "level_scene_info_records_without_exact_or_normalized_buildsettings_name": [
                row["m_Name"] for row in level_info_rows
                if row["m_Name"].casefold() not in scene_path_by_name
                and normalize_level_prefix(row["m_Name"]) not in {normalize_level_prefix(n) for n in scene_path_by_name}
            ],
        },
        "default_prefab_usage": [
            {"prefab_guid": guid, "buildsettings_scene_paths": sorted(values["scene_paths"]),
             "scene_names": sorted(values["scene_names"]), "main_scene_guids": sorted(values["main_scene_guids"]),
             "prefab_path_record": ({"path": values["asset_path_row"]["path"],
                                     "flags": values["asset_path_row"].get("flags"),
                                     "dimensions": values["asset_path_row"].get("dimentions"),
                                     "evidence_class": "STATIC_exact_GUID_join"}
                                    if values["asset_path_row"] else None),
             "serialized_PDPrefab_instances": values["serialized_PDPrefab_instances"]}
            for guid, values in sorted(default_prefab_usage.items())
        ],
        "unresolved_default_prefab_guid_rows": [
            {"scene_name": scene_name, "scene_path": scene_path_by_name.get(scene_name.casefold()),
             "prefab_guid": prefab_row["PrefabGuid"], "main_scene_guid": prefab_row.get("MainSceneGuid")}
            for info_row in level_info_rows
            for scene_name in [info_row["m_Name"]]
            for prefab_row in info_row.get("levelDefaultPerfabsData", [])
            if prefab_row.get("PrefabGuid") and prefab_row["PrefabGuid"].casefold() not in prefab_by_guid
        ],
        "scenes": rows,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(OUT.relative_to(ROOT)), **report["summary"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
