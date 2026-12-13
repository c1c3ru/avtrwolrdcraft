#!/usr/bin/env python3
"""Reconcile BuildSettings indices and LevelType candidates without asserting playability."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path, PurePosixPath
import re

from classify_uncovered_scenes import catalog_level_types

ROOT = Path(__file__).resolve().parents[1]
T042 = "out/recon/tasks/T042/scene-child-index.json"
T015 = "out/recon/tasks/T015/SCENE/*/scene-contract.json"
CATALOG = "client/AvatarWorldClient/Assets/Scripts/Core/World/InteriorCatalog.cs"
CONTRACTS = "reports/parity/scenarios/*.json"
BUILDINGS = "out/recon/building_scenes.json"
PRIORITY = "out/recon/uncovered_scenes_priority_backlog.json"
OUTPUT = "reports/parity/scene-inventory-crosswalk.json"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def index_unique(rows, field):
    indexed = {}
    for row in rows:
        key = row[field]
        if type(key) is not int or key < 0 or key in indexed:
            raise ValueError(f"invalid or duplicate {field}: {key!r}")
        indexed[key] = row
    return indexed


def join_levels(paths, candidates, catalog):
    names = defaultdict(list)
    for index, path in sorted(paths.items()):
        names[PurePosixPath(path).stem.removeprefix("Level_")].append(index)
    if len({candidate["level_name"] for candidate in candidates}) != len(candidates):
        raise ValueError("duplicate LevelType name in the priority report")
    result = {}
    for level, candidate in index_unique(candidates, "level").items():
        indices = names.get(candidate["level_name"], [])
        if not indices:
            status = "no_exact_path_name"
        elif len(indices) > 1:
            status = "ambiguous_path_name"
        elif indices[0] in catalog:
            status = "catalog_conflict"
        else:
            status = "exact_path_name"
        result[level] = {"status": status, "candidate_indices": indices}
    return result


def load_catalog(root, contracts):
    text = (root / CATALOG).read_text(encoding="utf-8")
    entries = [
        {"source_level": int(index), "level_type": int(level), "key": key}
        for level, key, index in re.findall(
            r'\{\s*(\d+)\s*,\s*"([^"]+)"\s*\},?\s*//[^\n]*-> level(\d+)\s*$', text, re.M
        )
    ]
    types = index_unique(entries, "level_type")
    if types.keys() != catalog_level_types(text):
        raise ValueError("some catalog entries have no build-index annotation")
    contract_keys = {index: row["scenario"] for index, row in contracts.items()}
    if {row["source_level"]: row["key"] for row in entries} != contract_keys:
        raise ValueError("catalog annotations and parity contracts disagree")
    return index_unique(entries, "source_level")


def load_t015(root):
    rows = []
    for path in sorted(root.glob(T015)):
        record = read_json(path)
        rows.append({
            "build_index": record.get("build_index_candidate", record.get("build_index")),
            "task": path.parent.name,
            "path": record.get("scene_path") or record.get("scene_path_from_buildsettings"),
            "binding": record.get("binding_status") or record.get("serialized_binding_status"),
        })
    return index_unique(rows, "build_index")


def audit(root):
    t042 = read_json(root / T042)
    roster = index_unique(t042["scenes"], "build_index")
    if set(roster) != set(range(t042["source"]["scene_path_count"])):
        raise ValueError("BuildSettings roster indices are not contiguous or count differs")
    paths = {index: row["scene_path"] for index, row in roster.items()}
    if len(set(paths.values())) != len(paths):
        raise ValueError("BuildSettings roster repeats a path")
    t015 = load_t015(root)
    if t015.keys() != roster.keys():
        raise ValueError("T015 and T042 build-index inventories differ")
    contracts = index_unique([read_json(path) for path in sorted(root.glob(CONTRACTS))], "source_level")
    catalog = load_catalog(root, contracts)
    if not catalog.keys() <= roster.keys():
        raise ValueError("parity contract index outside BuildSettings")
    candidates = read_json(root / PRIORITY)["rows"]
    if {r["level"] for r in candidates}.intersection(row["level_type"] for row in catalog.values()):
        raise ValueError("priority report includes an already exported LevelType")
    matches = join_levels(paths, candidates, catalog)
    rows_by_index = defaultdict(list)
    for candidate in candidates:
        info = matches[candidate["level"]]
        if info["status"] == "exact_path_name":
            rows_by_index[info["candidate_indices"][0]].append(candidate["level"])

    map_without_scene = []
    map_by_path = defaultdict(list)
    for building in read_json(root / BUILDINGS)["buildings"]:
        if building.get("scene"):
            map_by_path[building["scene"]].append(building["building"])
        else:
            map_without_scene.append({"building": building["building"], "default_level": building["defaultLevel"]})

    scenes = []
    for index, row in sorted(roster.items()):
        probe = t015[index]
        path = paths[index]
        scenes.append({
            "build_index": index, "path": path, "path_category": row["static_path_classification"],
            "t042": row["child_id"], "t015": probe["task"], "t015_binding": probe["binding"],
            "t015_path_check": "not_stated" if not probe["path"] else "agrees" if probe["path"] == path else "differs",
            "payload_candidate_present": row["candidate_payload_present"],
            "catalog": ({"key": catalog[index]["key"], "level_type": catalog[index]["level_type"]}
                        if index in catalog else None),
            "map_buildings": sorted(map_by_path[path]),
            "exact_uncovered_level_types": rows_by_index[index],
        })

    uncovered = [r for r in scenes if r["catalog"] is None]
    return {
        "sources": [T042, T015, CATALOG, CONTRACTS, BUILDINGS, PRIORITY],
        "summary": {
            "build_indices": len(scenes), "with_contract": len(catalog), "without_contract": len(uncovered),
            "uncovered_level_type_joins": dict(sorted(Counter(x["status"] for x in matches.values()).items())),
            "no_exact_level_type_on_uncontracted_index": sum(not r["exact_uncovered_level_types"] for r in uncovered),
            "t015_path_checks": dict(sorted(Counter(r["t015_path_check"] for r in scenes).items())),
        },
        "scenes": scenes,
        "uncovered_level_types": [dict(c, **matches[c["level"]]) for c in candidates],
        "buildings_without_scene": sorted(map_without_scene, key=lambda x: x["building"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the committed report is stale; do not write")
    args = parser.parse_args()
    report = audit(ROOT)
    path = ROOT / OUTPUT
    if args.check:
        if read_json(path) != report:
            parser.exit(1, f"stale report: run python tools/{Path(__file__).name}\n")
    else:
        # One row per line in the long arrays for a small, reviewable Git diff.
        def compact(value):
            return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        fields = []
        for key, value in report.items():
            if key in {"scenes", "uncovered_level_types", "buildings_without_scene"}:
                rows = ",\n".join("    " + compact(row) for row in value)
                fields.append(f"  {compact(key)}: [\n{rows}\n  ]")
            else:
                fields.append(f"  {compact(key)}: {compact(value)}")
        path.write_text("{\n" + ",\n".join(fields) + "\n}\n", encoding="utf-8")
    print(json.dumps(report["summary"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
