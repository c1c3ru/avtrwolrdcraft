#!/usr/bin/env python3
"""Gather independent evidence for the #223 scene gaps without asserting playability.

Two gaps come from reports/parity/scene-inventory-crosswalk.json (PR #222):
- LevelType names with no exact BuildSettings path ("no_exact_path_name");
- BuildSettings indices with no contract and no exact LevelType link.

For each name/index this records what other versioned sources say: Cpp2IL enum
stubs (LevelType, WorldBuildingType, SceneType, LevelWorldType), the
PazuCore ScenesNames constants, the 1.230 deep-link table, the world-map
building list and sibling BuildSettings paths. A match is a static name
coincidence. It does not prove that a scene loads, is shipped, is DLC or is
reachable in the game.
"""
import argparse
import json
from pathlib import Path, PurePosixPath
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CROSSWALK = "reports/parity/scene-inventory-crosswalk.json"
T042 = "out/recon/tasks/T042/scene-child-index.json"
CPP2IL = "out/cpp2il/DiffableCs/Assembly-CSharp/"
LEVEL_TYPE = CPP2IL + "PWC/Game/LevelType.cs"
WORLD_BUILDING_TYPE = CPP2IL + "PWC/Game/World/Buildings/WorldBuildingType.cs"
SCENE_TYPE = CPP2IL + "PWC/SceneType.cs"
LEVEL_WORLD_TYPE = CPP2IL + "PWC/Game/LevelWorldType.cs"
CONSTANTS = CPP2IL + "PazuCore/Constants.cs"
DEEPLINKS = "reports/recon/deeplink_map_1.230.json"
BUILDINGS = "out/recon/building_scenes.json"
OUTPUT = "reports/parity/scene-unlinked-evidence.json"
SOURCES = (CROSSWALK, T042, LEVEL_TYPE, WORLD_BUILDING_TYPE, SCENE_TYPE,
           LEVEL_WORLD_TYPE, CONSTANTS, DEEPLINKS, BUILDINGS)


def parse_enum(text, name):
    """Return {member: value} of one C# enum; fail on duplicates or no members."""
    match = re.search(r"\benum\s+" + re.escape(name) + r"\s*\{(.*?)\}", text, re.S)
    if not match:
        raise ValueError(f"enum {name} not found")
    members = {}
    for member, value in re.findall(r"^\s*(\w+)\s*=\s*(-?\d+)\s*,?\s*$", match.group(1), re.M):
        if member in members:
            raise ValueError(f"duplicate member {member} in {name}")
        members[member] = int(value)
    if not members:
        raise ValueError(f"enum {name} has no members")
    return members


def parse_string_constants(text, class_name):
    """Return {field: value} of `const string` fields in one static class."""
    match = re.search(r"\bclass\s+" + re.escape(class_name) + r"\s*\{(.*?)\n\t\}", text, re.S)
    if not match:
        raise ValueError(f"class {class_name} not found")
    values = dict(re.findall(r'const\s+string\s+(\w+)\s*=\s*"([^"]*)"', match.group(1)))
    if not values:
        raise ValueError(f"class {class_name} has no string constants")
    return values


def normalize(name):
    return re.sub(r"[^a-z0-9]", "", name.lower())


def map_building_base(building):
    """Strip the observed under-construction decoration: optional UGC_ prefix, _UC_... suffix."""
    match = re.fullmatch(r"(?:UGC_)?(.+?)_UC(?:_.*)?", building)
    return normalize(match.group(1)) if match else None


def level_suffix(name):
    match = re.search(r"_(L\d+)$", name)
    return match.group(1) if match else None


def one_edit_apart(a, b):
    if a == b or abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    short, long_ = sorted((a, b), key=len)
    return any(long_[:i] + long_[i + 1:] == short for i in range(len(long_)))


def name_evidence(row, level_types, building_types, deeplinks, map_buildings, stems):
    name, base = row["level_name"], row["base"]
    if level_types.get(name) != row["level"]:
        raise ValueError(f"LevelType mismatch for {name}: crosswalk {row['level']}, "
                         f"enum {level_types.get(name)}")
    suffix = level_suffix(name)
    same_suffix = sorted(s for s in stems if suffix and level_suffix(s) == suffix)
    siblings = sorted(s for s in stems if s.startswith(base + "_"))
    map_matches = sorted(b for b in map_buildings if map_building_base(b) == normalize(base))
    one_letter = [s for s in same_suffix if one_edit_apart(s, name)]
    if map_matches:
        reading = "map_building_under_construction_without_scene"
    elif siblings:
        reading = "sibling_scenes_exist_this_name_absent"
    elif one_letter:
        reading = "one_letter_from_scene_with_same_level_suffix"
    else:
        reading = "no_scene_or_map_building_evidence"
    return {
        "level_type": row["level"], "level_name": name, "base": base,
        "world_building_type": building_types.get(name),
        "deeplinks": sorted(link["link"] for link in deeplinks if link["levelTypeName"] == name),
        "map_buildings_without_scene_by_normalized_name": map_matches,
        "build_settings_scenes_with_same_base": siblings,
        "build_settings_scenes_with_same_level_suffix": same_suffix,
        "one_letter_from_scene_with_same_level_suffix": one_letter,
        "reading": reading,
    }


def index_evidence(scene, scene_types, scene_names, world_types):
    stem = PurePosixPath(scene["path"]).stem
    named = {
        "PWC.SceneType": stem in scene_types,
        "PazuCore.Constants.ScenesNames": stem in scene_names.values(),
        "PWC.Game.LevelWorldType": stem in world_types,
    }
    return {
        "build_index": scene["build_index"], "path": scene["path"],
        "path_category": scene["path_category"],
        "code_names_with_same_stem": sorted(k for k, v in named.items() if v),
        "reading": "named_in_code" if any(named.values()) else "build_settings_path_only",
    }


def build(root):
    def text(rel):
        return (root / rel).read_text(encoding="utf-8")

    crosswalk = json.loads(text(CROSSWALK))
    t042 = json.loads(text(T042))
    paths = {r["build_index"]: r["path"] for r in crosswalk["scenes"]}
    if len(paths) != len(crosswalk["scenes"]):
        raise ValueError("duplicate build index in crosswalk")
    stems = {PurePosixPath(p).stem.removeprefix("Level_") for p in paths.values()}
    t042_paths = {PurePosixPath(p).stem.removeprefix("Level_")
                  for p in re.findall(r'"(Assets/[^"]+\.unity)"', json.dumps(t042))}
    if not stems <= t042_paths:
        raise ValueError("crosswalk paths missing from the T042 index")
    level_types = parse_enum(text(LEVEL_TYPE), "LevelType")
    building_types = parse_enum(text(WORLD_BUILDING_TYPE), "WorldBuildingType")
    scene_types = parse_enum(text(SCENE_TYPE), "SceneType")
    world_types = parse_enum(text(LEVEL_WORLD_TYPE), "LevelWorldType")
    scene_names = parse_string_constants(text(CONSTANTS), "ScenesNames")
    deeplinks = json.loads(text(DEEPLINKS))["links"]
    map_buildings = sorted({b["building"] for b in json.loads(text(BUILDINGS))["buildings"]
                            if b.get("scene") is None})
    unlinked_names = [row for row in crosswalk["uncovered_level_types"]
                      if row["status"] == "no_exact_path_name"]
    unlinked_indices = [s for s in crosswalk["scenes"]
                        if not s.get("catalog") and not s["exact_uncovered_level_types"]]
    names = [name_evidence(r, level_types, building_types, deeplinks, map_buildings, stems)
             for r in sorted(unlinked_names, key=lambda r: r["level"])]
    indices = [index_evidence(s, scene_types, scene_names, world_types)
               for s in sorted(unlinked_indices, key=lambda s: s["build_index"])]
    used_map = {b for n in names for b in n["map_buildings_without_scene_by_normalized_name"]}
    all_stems = {PurePosixPath(p).stem for p in paths.values()}
    code_names = {
        "PWC.SceneType": sorted(scene_types),
        "PazuCore.Constants.ScenesNames": sorted(set(scene_names.values())),
        "PWC.Game.LevelWorldType": sorted(world_types),
    }
    code_without_path = {k: [n for n in v if n not in all_stems] for k, v in code_names.items()}

    def tally(rows):
        out = {}
        for row in rows:
            out[row["reading"]] = out.get(row["reading"], 0) + 1
        return dict(sorted(out.items()))

    return {
        "schema_version": 1,
        "scope": "static_name_evidence_only_no_playability_or_shipping_claim",
        "sources": list(SOURCES),
        "summary": {
            "unlinked_level_type_names": len(names),
            "unlinked_build_indices": len(indices),
            "names_by_reading": tally(names),
            "indices_by_reading": tally(indices),
            "map_buildings_without_scene": len(map_buildings),
            "map_buildings_without_scene_unmatched": sorted(set(map_buildings) - used_map),
            "code_scene_names_without_build_settings_path": code_without_path,
        },
        "level_type_names": names,
        "build_indices": indices,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    output = args.output or args.root / OUTPUT
    try:
        report = json.dumps(build(args.root), indent=2, ensure_ascii=False) + "\n"
        if args.check:
            if output.read_text(encoding="utf-8") != report:
                raise ValueError("scene unlinked evidence report is stale")
        else:
            output.write_text(report, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"#223 evidence: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
