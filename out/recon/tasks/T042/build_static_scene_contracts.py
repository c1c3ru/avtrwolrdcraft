#!/usr/bin/env python3
"""Extract bounded, source-hashed static contracts for locally available T042 scenes."""
from __future__ import annotations

import hashlib
import json
import re
import argparse
import gzip
from collections import Counter
from pathlib import Path

import UnityPy

ROOT = Path(__file__).resolve().parents[4]
SCENE_DIR = ROOT / "out/scene-extract"
BASE_DATA = SCENE_DIR / "base/globalgamemanagers.assets"
SCENE_ROOTS = ROOT / "out/scene_roots.json"
PDPREFAB_DUMP = ROOT / "out/mb/PWC.PersistentData.PDPrefab.jsonl.gz"
PDSCENEOBJECT_DUMP = ROOT / "out/mb/PWC.PersistentData.PDSceneObject.jsonl.gz"
PREFAB_GUID_PATHS = ROOT / "out/mb/PWC.PersistentData.PrefabGuidPaths.jsonl.gz"
INDEX = ROOT / "out/recon/tasks/T042/scene-child-index.json"
OUT = ROOT / "out/recon/tasks/T042/scene-contracts"
NAME_CANDIDATES = ROOT / "out/recon/tasks/T042/world-vehicle-pet-root-name-candidates.json"
VEHICLE_PET_WORDS = re.compile(r"(?i)(?:^|[^a-z])(car|vehicle|dog|cat|horse|pet|puppy|kitten)(?:$|[^a-z])")


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main(scene_source_dir: Path = SCENE_DIR, source_container: dict | None = None) -> None:
    report = json.loads(INDEX.read_text(encoding="utf-8"))
    roots_rows = json.loads(SCENE_ROOTS.read_text(encoding="utf-8"))
    roots_source = {"path": str(SCENE_ROOTS.relative_to(ROOT)), "sha256": digest(SCENE_ROOTS)}
    roots_by_file: dict[str, list[dict]] = {}
    for root in roots_rows:
        roots_by_file.setdefault(root["file"], []).append(root)
    pdprefab_by_key = {}
    with gzip.open(PDPREFAB_DUMP, "rt", encoding="utf-8") as stream:
        for line in stream:
            if line.strip():
                item = json.loads(line)
                pdprefab_by_key[(item["_file"], item["_path_id"])] = item
    pdsceneobject_by_key = {}
    with gzip.open(PDSCENEOBJECT_DUMP, "rt", encoding="utf-8") as stream:
        for line in stream:
            if line.strip():
                item = json.loads(line)
                pdsceneobject_by_key[(item["_file"], item["_path_id"])] = item
    with gzip.open(PREFAB_GUID_PATHS, "rt", encoding="utf-8") as stream:
        prefab_tables = [json.loads(line) for line in stream if line.strip()]
    if len(prefab_tables) != 1:
        raise ValueError(f"expected one PrefabGuidPaths table, found {len(prefab_tables)}")
    prefab_path_by_guid = {item["guid"].casefold(): item for item in prefab_tables[0]["paths"]}
    component_join_sources = {
        "PDPrefab": {"path": str(PDPREFAB_DUMP.relative_to(ROOT)), "sha256": digest(PDPREFAB_DUMP)},
        "PDSceneObject": {"path": str(PDSCENEOBJECT_DUMP.relative_to(ROOT)), "sha256": digest(PDSCENEOBJECT_DUMP)},
        "PrefabGuidPaths": {"path": str(PREFAB_GUID_PATHS.relative_to(ROOT)), "sha256": digest(PREFAB_GUID_PATHS)},
    }
    scene_by_index = {row["build_index"]: row for row in report["scenes"]}
    named_candidates = []
    term_counts: Counter[str] = Counter()
    for root in roots_rows:
        match = re.fullmatch(r"level(\d+)", root["file"], flags=re.IGNORECASE)
        if not match:
            continue
        terms = sorted({term.casefold() for term in VEHICLE_PET_WORDS.findall(root["name"])})
        if not terms:
            continue
        for term in terms:
            term_counts[term] += 1
        scene = scene_by_index.get(int(match.group(1)))
        named_candidates.append({
            "serialized_file_candidate": root["file"],
            "build_index_candidate": int(match.group(1)),
            "scene_name_candidate": scene["scene_name"] if scene else None,
            "game_object_name": root["name"],
            "game_object_path_id": root["go"],
            "transform_path_id": root["transform"],
            "subtree_transform_count": root["size"],
            "matched_terms": terms,
            "evidence_class": "STATIC_name_token_match_only",
            "binding_status": "INFERRED_build_index_convention_not_independently_verified",
        })
    NAME_CANDIDATES.write_text(json.dumps({
        "status": "static_scene_root_names_are_candidates_not_vehicle_pet_identity_or_runtime_proof",
        "source": {"path": str(SCENE_ROOTS.relative_to(ROOT)), "sha256": digest(SCENE_ROOTS)},
        "match_rule": "whole-token case-insensitive match for car, vehicle, dog, cat, horse, pet, puppy, kitten, limited to cached files named levelN",
        "candidate_count": len(named_candidates),
        "matched_root_counts_by_term": dict(sorted(term_counts.items())),
        "candidates": sorted(named_candidates, key=lambda x: (x["build_index_candidate"], x["game_object_path_id"], x["game_object_name"])),
        "limitations": ["Names may refer to props, signs, toys, or other content rather than an active vehicle/pet.",
                        "The BuildSettings index-to-levelN association remains inferred.",
                        "No entitlement or runtime use is established by these name matches."],
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    base = UnityPy.load(str(BASE_DATA))
    scripts = {}
    for obj in base.objects:
        if obj.type.name == "MonoScript":
            data = obj.read()
            scripts[obj.path_id] = {
                "name": data.m_ClassName,
                "namespace": data.m_Namespace,
                "assembly": data.m_AssemblyName,
            }

    available = 0
    root_inventory_files = 0
    root_inventory_count = 0
    root_exact_crosschecks = 0
    pdprefab_joins = 0
    pdsceneobject_joins = 0
    pdprefab_scene_object_refs = 0
    pdprefab_scene_object_refs_resolved = 0
    crosswalk_path = ROOT / "out/recon/tasks/T042/serialized-scene-prefab-crosswalk.jsonl.gz"
    with gzip.open(crosswalk_path, "wt", encoding="utf-8") as crosswalk:
      for row in report["scenes"]:
        candidate = row["serialized_file_candidate"]
        source = scene_source_dir / candidate
        scene_dir = OUT / candidate
        scene_dir.mkdir(parents=True, exist_ok=True)
        cached_roots = roots_by_file.get(candidate, [])
        if cached_roots:
            with (scene_dir / "cached-roots.jsonl").open("w", encoding="utf-8") as stream:
                for item in cached_roots:
                    stream.write(json.dumps(item, ensure_ascii=False) + "\n")
            row["cached_root_inventory"] = {
                "status": "cached_serialized_file_roots_available",
                "source": roots_source,
                "root_count": len(cached_roots),
                "inventory": str((scene_dir / "cached-roots.jsonl").relative_to(ROOT)),
                "evidence_class": "STATIC_cached_root_extract_candidate_file_name_join",
            }
            root_inventory_files += 1
            root_inventory_count += len(cached_roots)
        else:
            row["cached_root_inventory"] = {"status": "no_cached_root_rows_for_payload_candidate",
                                             "source": roots_source}
        if not source.is_file():
            row["local_payload_inspection"] = {"status": "source_unavailable_in_workspace"}
            row["child_status"] = "serialized_payload_unavailable"
            continue
        env = UnityPy.load(str(source))
        scene_file = next((f for f in env.files.values() if f.name == candidate), None)
        if scene_file is None:
            row["local_payload_inspection"] = {"status": "UnityPy_scene_file_not_found", "source": str(source.relative_to(ROOT))}
            row["child_status"] = "unitypy_scene_file_unavailable"
            continue

        names: dict[int, str] = {}
        go_objects = {}
        transforms = {}
        behaviours = {}
        component_types = Counter()
        unknowns = []
        object_by_id = {obj.path_id: obj for obj in env.objects}
        for obj in env.objects:
            if obj.type.name == "GameObject":
                data = obj.read()
                names[obj.path_id] = data.m_Name
                go_objects[obj.path_id] = data
            elif obj.type.name in ("Transform", "RectTransform"):
                data = obj.read(check_read=False)
                transforms[data.m_GameObject.m_PathID] = {
                    "path_id": obj.path_id,
                    "parent_transform_path_id": data.m_Father.m_PathID,
                    "local_position": [data.m_LocalPosition.x, data.m_LocalPosition.y, data.m_LocalPosition.z],
                    "local_scale": [data.m_LocalScale.x, data.m_LocalScale.y, data.m_LocalScale.z],
                    "local_rotation_xyzw": [data.m_LocalRotation.x, data.m_LocalRotation.y, data.m_LocalRotation.z, data.m_LocalRotation.w],
                    "children_transform_path_ids": [x.m_PathID for x in data.m_Children],
                }
            elif obj.type.name == "MonoBehaviour":
                data = obj.read(check_read=False)
                script_id = data.m_Script.m_PathID
                script = scripts.get(script_id)
                if not script:
                    unknowns.append({"kind": "unresolved_monoscript", "mono_behaviour_path_id": obj.path_id,
                                     "game_object_path_id": data.m_GameObject.m_PathID, "script_path_id": script_id})
                    qualified = "<unresolved>"
                else:
                    qualified = (script["namespace"] + "." if script["namespace"] else "") + script["name"]
                behaviours[obj.path_id] = {"game_object_path_id": data.m_GameObject.m_PathID,
                                           "script_path_id": script_id, "script": script, "qualified_type": qualified}

        transform_to_go = {item["path_id"]: go_id for go_id, item in transforms.items()}
        rows = []
        scene_pdprefab_count = 0
        scene_pdsceneobject_count = 0
        for go_id, data in sorted(go_objects.items()):
            comp_rows = []
            for ref in data.m_Components:
                component_id = ref.m_PathID
                component_obj = object_by_id.get(component_id)
                component_type = component_obj.type.name if component_obj else "<missing_component>"
                component_types[component_type] += 1
                comp = {"path_id": component_id, "unity_type": component_type}
                if component_type == "MonoBehaviour" and component_id in behaviours:
                    comp.update(behaviours[component_id])
                    pdprefab = pdprefab_by_key.get((candidate, component_id))
                    if pdprefab:
                        guid = pdprefab.get("_prefabGuid", "")
                        prefab_path = prefab_path_by_guid.get(guid.casefold())
                        prefab_record = {"guid": guid, "path": prefab_path.get("path") if prefab_path else None,
                                         "flags": prefab_path.get("flags") if prefab_path else None,
                                         "dimensions": prefab_path.get("dimentions") if prefab_path else None,
                                         "flags_semantics": "PrefabGuidPaths metadata; not an InventoryFlagType entitlement value",
                                         "evidence_class": "STATIC_exact_PDPrefab_component_and_GUID_join" if prefab_path else "STATIC_exact_PDPrefab_component_GUID_without_path"}
                        scene_objects = [ref.get("m_PathID") for ref in pdprefab.get("_sceneObjects", [])]
                        pdprefab_scene_object_refs += len(scene_objects)
                        scene_object_refs = []
                        for scene_object_path_id in scene_objects:
                            scene_object_data = pdsceneobject_by_key.get((candidate, scene_object_path_id))
                            if scene_object_data:
                                pdprefab_scene_object_refs_resolved += 1
                                scene_object_go_id = scene_object_data.get("m_GameObject", {}).get("m_PathID")
                                scene_object_refs.append({"component_path_id": scene_object_path_id,
                                                          "scene_guid": scene_object_data.get("sceneGuid"),
                                                          "game_object_path_id": scene_object_go_id,
                                                          "game_object_name": names.get(scene_object_go_id, ""),
                                                          "evidence_class": "STATIC_exact_PDPrefab_sceneObject_pointer_and_PDSceneObject_component_join"})
                            else:
                                scene_object_refs.append({"component_path_id": scene_object_path_id,
                                                          "resolution_status": "PDSceneObject_record_not_found_by_exact_file_path_id"})
                        comp["serialized_pdprefab"] = {"prefab_guid": guid, "prefab_resource_record": prefab_record,
                                                        "scene_object_path_ids": scene_objects,
                                                        "scene_object_refs": scene_object_refs,
                                                        "source_evidence_class": "STATIC_exact_serialized_file_and_component_path_id_join"}
                        crosswalk.write(json.dumps({"build_index_candidate": row["build_index"],
                                                   "scene_name_candidate": row["scene_name"],
                                                   "serialized_file_candidate": candidate,
                                                   "component_path_id": component_id,
                                                   "game_object_path_id": go_id,
                                                   "game_object_name": names.get(go_id, ""),
                                                   "prefab_guid": guid,
                                                   "prefab_resource_record": prefab_record,
                                                   "scene_object_path_ids": scene_objects,
                                                   "scene_object_refs": scene_object_refs,
                                                   "binding_status": "INFERRED_build_index_convention_not_independently_verified"}, ensure_ascii=False) + "\n")
                        scene_pdprefab_count += 1
                        pdprefab_joins += 1
                    pdsceneobject = pdsceneobject_by_key.get((candidate, component_id))
                    if pdsceneobject:
                        comp["serialized_pdsceneobject"] = {"scene_guid": pdsceneobject.get("sceneGuid"),
                                                            "source_evidence_class": "STATIC_exact_serialized_file_and_component_path_id_join"}
                        scene_pdsceneobject_count += 1
                        pdsceneobject_joins += 1
                elif component_obj is None:
                    unknowns.append({"kind": "missing_component_object", "game_object_path_id": go_id,
                                     "component_path_id": component_id})
                comp_rows.append(comp)
            transform = transforms.get(go_id)
            parent_go_id = transform_to_go.get(transform["parent_transform_path_id"]) if transform else None
            rows.append({"game_object_path_id": go_id, "name": names.get(go_id, ""),
                         "active_self": data.m_IsActive, "layer": data.m_Layer,
                         "parent_game_object_path_id": parent_go_id,
                         "transform": transform, "components": comp_rows})

        root_rows = [r for r in rows if not r["parent_game_object_path_id"]]
        extracted_root_keys = sorted((r["game_object_path_id"], r["name"], r["transform"]["path_id"])
                                     for r in root_rows)
        cached_root_keys = sorted((r["go"], r["name"], r["transform"]) for r in cached_roots)
        cached_roots_match = bool(cached_roots) and extracted_root_keys == cached_root_keys
        if cached_roots_match:
            root_exact_crosschecks += 1
        refs = [ref.path for ref in scene_file.externals]
        with (scene_dir / "objects.jsonl").open("w", encoding="utf-8") as stream:
            for item in rows:
                stream.write(json.dumps(item, ensure_ascii=False) + "\n")
        with (scene_dir / "unknowns.jsonl").open("w", encoding="utf-8") as stream:
            for item in unknowns:
                stream.write(json.dumps(item, ensure_ascii=False) + "\n")
        contract = {
            "scene_name_candidate": row["scene_name"],
            "build_index_candidate": row["build_index"],
            "serialized_payload": candidate,
            "binding_status": "INFERRED_build_index_convention_not_independently_verified",
            "evidence_class": "STATIC_local_serialized_payload_inspection",
            "source": {"path": (str(source.relative_to(ROOT)) if source.is_relative_to(ROOT) else f"UnityFS entry {candidate}"),
                       "sha256": digest(source), "bytes": source.stat().st_size,
                       "container": source_container,
                       "base_script_metadata": str(BASE_DATA.relative_to(ROOT)), "base_script_metadata_sha256": digest(BASE_DATA)},
            "external_files_declared_by_scene": refs,
            "external_files_loaded_by_this_inspector": False,
            "cached_root_crosscheck": {"source": roots_source,
                                       "cached_root_count": len(cached_roots),
                                       "extracted_root_count": len(root_rows),
                                       "exact_match_by_game_object_id_name_and_transform_id": cached_roots_match,
                                       "evidence_class": "STATIC_exact_root_tuple_crosscheck" if cached_roots_match else "STATIC_unmatched_or_unavailable"},
            "serialized_pdprefab_component_count": scene_pdprefab_count,
            "serialized_pdsceneobject_component_count": scene_pdsceneobject_count,
            "serialized_component_join_sources": component_join_sources,
            "game_object_count": len(rows),
            "root_game_object_count": len(root_rows),
            "unity_component_type_counts": dict(sorted(component_types.items())),
            "unresolved_record_count": len(unknowns),
            "scope": "GameObject/Transform/component inventory; Unity references outside this serialized payload, behaviour field semantics, runtime instantiation, access gates, and live behavior are not established.",
        }
        (scene_dir / "scene-contract.json").write_text(json.dumps(contract, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        result = {"status": "static_payload_inventory_complete_with_binding_and_runtime_limits",
                  "scene_contract": "scene-contract.json", "objects": "objects.jsonl", "unknowns": "unknowns.jsonl",
                  "source_sha256": contract["source"]["sha256"], "game_object_count": len(rows),
                  "root_game_object_count": len(root_rows), "component_type_count": len(component_types),
                  "unknown_record_count": len(unknowns)}
        (scene_dir / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        row["local_payload_inspection"] = {"status": result["status"], "contract": str((scene_dir / "scene-contract.json").relative_to(ROOT)),
                                           "game_object_count": len(rows), "root_game_object_count": len(root_rows),
                                           "unresolved_record_count": len(unknowns)}
        row["child_status"] = "static_payload_inventory_complete_acceptance_pending"
        available += 1

    report["summary"]["locally_inspected_payload_candidates"] = available
    report["summary"]["paths_without_locally_inspected_payload_candidate"] = len(report["scenes"]) - available
    report["summary"]["cached_root_inventory_payload_candidates"] = root_inventory_files
    report["summary"]["cached_root_inventory_total_roots"] = root_inventory_count
    report["summary"]["raw_payloads_exactly_crosschecked_against_cached_roots"] = root_exact_crosschecks
    report["summary"]["vehicle_pet_root_name_candidates"] = len(named_candidates)
    report["summary"]["serialized_PDPrefab_component_joins"] = pdprefab_joins
    report["summary"]["serialized_PDSceneObject_component_joins"] = pdsceneobject_joins
    report["summary"]["PDPrefab_scene_object_references"] = pdprefab_scene_object_refs
    report["summary"]["PDPrefab_scene_object_references_resolved"] = pdprefab_scene_object_refs_resolved
    report["summary"]["serialized_scene_prefab_crosswalk"] = str(crosswalk_path.relative_to(ROOT))
    report["summary"]["child_status_counts"] = dict(sorted(Counter(row["child_status"] for row in report["scenes"]).items()))
    report["status"] = "all_buildsettings_paths_rostered_253_payloads_inspected_prestart_unavailable"
    INDEX.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"locally_inspected_payload_candidates": available,
                      "paths_without_locally_inspected_payload_candidate": len(report["scenes"]) - available,
                      "cached_root_inventory_payload_candidates": root_inventory_files,
                      "cached_root_inventory_total_roots": root_inventory_count,
                      "raw_payloads_exactly_crosschecked_against_cached_roots": root_exact_crosschecks,
                      "vehicle_pet_root_name_candidates": len(named_candidates),
                      "contract_root": str(OUT.relative_to(ROOT))}, ensure_ascii=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene-source-dir", type=Path, default=SCENE_DIR)
    args = parser.parse_args()
    main(args.scene_source_dir)
