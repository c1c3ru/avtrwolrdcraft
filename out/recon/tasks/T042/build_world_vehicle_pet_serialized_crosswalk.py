#!/usr/bin/env python3
"""Join lexical world vehicle/pet root candidates to exact serialized prefab data.

Names are used only to discover candidates. Scene object and PDPrefab identity is
joined by serialized file + GameObject path ID, then PrefabGuidPaths GUID.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
TASK = ROOT / "out/recon/tasks/T042"
CANDIDATES = TASK / "world-vehicle-pet-root-name-candidates.json"
PREFAB_CROSSWALK = TASK / "serialized-scene-prefab-crosswalk.jsonl.gz"
OUT = TASK / "world-vehicle-pet-serialized-crosswalk.jsonl.gz"
SUMMARY = TASK / "world-vehicle-pet-serialized-crosswalk-summary.json"

RESOURCE_PATH_TOKENS = {
    "car_vehicle": re.compile(r"(?<![a-z])cars?(?![a-z])|vehicle|tractor|bus", re.I),
    "cat": re.compile(r"(?<![a-z])cats?(?![a-z])", re.I),
    "dog": re.compile(r"(?<![a-z])dogs?(?![a-z])", re.I),
    "horse": re.compile(r"(?<![a-z])horses?(?![a-z])", re.I),
    "pet": re.compile(r"(?<![a-z])pets?(?![a-z])", re.I),
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read_jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def read_gzip_jsonl(path: Path) -> list[dict]:
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def build_row(candidate: dict, objects: list[dict], prefab_rows: list[dict]) -> dict:
    by_game_object = {obj["game_object_path_id"]: obj for obj in objects}
    by_transform = {
        obj.get("transform", {}).get("path_id"): obj
        for obj in objects
        if obj.get("transform", {}).get("path_id") is not None
    }
    root_id = candidate["game_object_path_id"]
    root = by_game_object.get(root_id)
    if root is None:
        raise ValueError(
            f"candidate root {candidate['serialized_file_candidate']}:{root_id} "
            "is missing from its serialized object inventory"
        )

    subtree_ids: list[int] = []
    pending = [root_id]
    seen: set[int] = set()
    while pending:
        game_object_id = pending.pop()
        if game_object_id in seen:
            continue
        seen.add(game_object_id)
        subtree_ids.append(game_object_id)
        obj = by_game_object.get(game_object_id)
        if obj is None:
            continue
        for transform_id in obj.get("transform", {}).get("children_transform_path_ids", []):
            child = by_transform.get(transform_id)
            if child is not None:
                pending.append(child["game_object_path_id"])

    same_file = [
        row for row in prefab_rows
        if row.get("serialized_file_candidate") == candidate["serialized_file_candidate"]
        and row.get("game_object_path_id") in seen
    ]
    same_file.sort(key=lambda row: (row["game_object_path_id"], row["component_path_id"]))

    def project_prefab(row: dict) -> dict:
        return {
            "game_object_path_id": row["game_object_path_id"],
            "component_path_id": row["component_path_id"],
            "prefab_guid": row["prefab_guid"],
            "prefab_resource_record": row.get("prefab_resource_record"),
            "scene_object_refs": row.get("scene_object_refs", []),
            "join_basis": "exact serialized file + GameObject path ID + PDPrefab component path ID + GUID",
        }

    direct = [row for row in same_file if row["game_object_path_id"] == root_id]
    subtree_refs = [project_prefab(row) for row in same_file]
    direct_refs = [project_prefab(row) for row in direct]
    all_paths = sorted({
        row["prefab_resource_record"]["path"]
        for row in same_file
        if row.get("prefab_resource_record", {}).get("path")
    })
    direct_paths = sorted({
        row["prefab_resource_record"]["path"]
        for row in direct
        if row.get("prefab_resource_record", {}).get("path")
    })
    descendant_names = [
        {"game_object_path_id": game_object_id, "name": by_game_object[game_object_id].get("name")}
        for game_object_id in subtree_ids[1:]
        if game_object_id in by_game_object
    ]

    return {
        "serialized_file_candidate": candidate["serialized_file_candidate"],
        "build_index_candidate": candidate["build_index_candidate"],
        "scene_name_candidate": candidate["scene_name_candidate"],
        "scene_binding_status": candidate["binding_status"],
        "candidate_discovery_name": candidate["game_object_name"],
        "candidate_matched_terms": candidate["matched_terms"],
        "root_game_object": {
            "game_object_path_id": root_id,
            "name": root.get("name"),
            "active_self": root.get("active_self"),
            "transform_path_id": root.get("transform", {}).get("path_id"),
            "components": root.get("components", []),
        },
        "subtree_game_object_path_ids": subtree_ids,
        "subtree_descendant_names": descendant_names,
        "root_direct_pdprefab_joins": direct_refs,
        "subtree_pdprefab_joins": subtree_refs,
        "root_direct_prefab_resource_paths": direct_paths,
        "subtree_prefab_resource_paths": all_paths,
        "evidence_class": (
            "STATIC_EXACT_ROOT_PDPREFAB_GUID_RESOURCE_PATH_JOIN"
            if direct_refs and direct_paths
            else "STATIC_ROOT_OBJECT_AND_SUBTREE_ID_JOIN; asset identity unresolved"
        ),
        "limitations": [
            "The root was initially discovered by name tokens; the exact joins establish serialized references, not gameplay identity or active use.",
            "A descendant PDPrefab describes that descendant reference, not necessarily the root object's identity.",
            "BuildSettings index-to-payload binding remains inferred.",
            "PrefabGuidPaths flags are resource metadata, not inventory entitlement flags.",
            "No entitlement gate, selection, save, or world runtime behavior is established by this crosswalk.",
        ],
    }


def main() -> None:
    candidates = json.loads(CANDIDATES.read_text(encoding="utf-8"))["candidates"]
    prefab_rows = read_gzip_jsonl(PREFAB_CROSSWALK)
    object_cache: dict[str, tuple[Path, list[dict]]] = {}
    output_rows: list[dict] = []

    for candidate in candidates:
        scene = candidate["serialized_file_candidate"]
        if scene not in object_cache:
            object_path = TASK / "scene-contracts" / scene / "objects.jsonl"
            if not object_path.is_file():
                raise FileNotFoundError(object_path)
            object_cache[scene] = (object_path, read_jsonl(object_path))
        _, objects = object_cache[scene]
        output_rows.append(build_row(candidate, objects, prefab_rows))

    output_rows.sort(key=lambda row: (row["serialized_file_candidate"], row["root_game_object"]["game_object_path_id"]))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("wb") as raw:
        with gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as compressed:
            for row in output_rows:
                compressed.write((json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))

    direct = [row for row in output_rows if row["root_direct_pdprefab_joins"]]
    direct_with_path = [row for row in output_rows if row["root_direct_prefab_resource_paths"]]
    token_hits = {
        token: sum(
            any(pattern.search(path) for path in row["root_direct_prefab_resource_paths"])
            for row in output_rows
        )
        for token, pattern in RESOURCE_PATH_TOKENS.items()
    }
    source_hashes = {
        "candidate_roots": sha256(CANDIDATES),
        "serialized_prefab_crosswalk": sha256(PREFAB_CROSSWALK),
        "scene_object_inventories": {
            scene: sha256(path) for scene, (path, _) in sorted(object_cache.items())
        },
    }
    summary = {
        "schema_version": 1,
        "status": "static_exact_serialized_joins_complete_runtime_identity_and_behavior_pending",
        "candidate_count": len(output_rows),
        "candidate_roots_with_exact_direct_pdprefab_join": len(direct),
        "candidate_roots_with_exact_direct_guid_resource_path": len(direct_with_path),
        "direct_resource_path_token_hits": token_hits,
        "source_scene_object_files": len(object_cache),
        "output": OUT.relative_to(ROOT).as_posix(),
        "source_hashes": source_hashes,
        "interpretation": "Exact file/path ID/GUID joins prove serialized references. Name tokens remain candidate discovery only; paths can identify props, toys, food, or decor and do not prove a live vehicle/pet or entitlement.",
    }
    SUMMARY.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "output": str(OUT.relative_to(ROOT)),
        "summary": str(SUMMARY.relative_to(ROOT)),
        "candidate_count": len(output_rows),
        "direct_exact_root_joins": len(direct),
        "direct_exact_root_paths": len(direct_with_path),
        "direct_resource_path_token_hits": token_hits,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
