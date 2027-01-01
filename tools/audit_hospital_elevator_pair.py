import gzip
import json

def load_inputs(root):
    def rows(kind):
        with gzip.open(root / ('out/mb/' + kind + '.jsonl.gz'), 'rt') as stream:
            return [json.loads(line) for line in stream]
    return {
        'elevators': rows('PWC.Level.LevelElevator'),
        'buttons': rows('PWC.Level.LevelElevatorButton'),
        'dropareas': rows('PWC.Level.LevelCrossLevelDropArea'),
        'world': rows('PWC.World.Buildings.WorldBuilding'),
        'world_levels': rows('PWC.World.Buildings.WorldBuildingLevel'),
        'objects': {n: [json.loads(line) for line in (root / f'out/recon/tasks/T042/scene-contracts/level{n}/objects.jsonl').read_text().splitlines()] for n in (139,140)},
        'crosswalk': json.loads((root / 'reports/parity/scene-inventory-crosswalk.json').read_text()),
    }

def reconcile(data):
    return {'scope': 'not_implemented'}

def one(rows, label):
    if len(rows) != 1:
        raise ValueError(f"missing or duplicate {label}")
    return rows[0]


def local(pointer):
    if pointer.get("m_FileID") != 0 or type(pointer.get("m_PathID")) is not int or pointer["m_PathID"] <= 0:
        raise ValueError("expected nonzero local pointer")
    return pointer["m_PathID"]


def index(rows, file):
    result = {}
    for row in rows:
        if row["_file"] != file:
            continue
        key = row["_path_id"]
        if key in result:
            raise ValueError(f"duplicate component in {file}: {key}")
        result[key] = row
    return result


def check_object(objects, row, kind):
    oid = local(row["m_GameObject"])
    obj = one([x for x in objects if x["game_object_path_id"] == oid], "object")
    one([c for c in obj["components"] if c["path_id"] == row["_path_id"]
         and c.get("qualified_type") == "PWC.Level." + kind], "object component")
    return {"game_object_path_id": oid, "name": obj["name"], "active_self": obj["active_self"],
            "enabled": row["m_Enabled"]}


def reconcile(data):
    world = one([x for x in data["world"] if x["_file"] == "level4" and x["_buildingType"] == 88],
                "hospital building")
    levels = [world["_defaultLevelType"], *world["_moreValidLevelTypes"]]
    if set(levels) != {147, 148, 149} or len(levels) != 3 or levels[0] != 147:
        raise ValueError("hospital building level set changed")
    targets = {}
    for build, level, suffix in ((139, 147, "F1_L157"), (140, 148, "F2_L158"), (141, 149, "F3_L159")):
        scene = one([x for x in data["crosswalk"]["scenes"] if x["build_index"] == build], "build index")
        actual = scene["catalog"]["level_type"] if scene["catalog"] else one(
            scene["exact_uncovered_level_types"], "candidate level type")
        if actual != level or not scene["path"].endswith(f"/Level_Hospital_{suffix}.unity"):
            raise ValueError("hospital crosswalk mismatch")
        world_level = one([x for x in data["world_levels"] if x["_file"] == "level4"
                           and x["_levelType"] == level], "world level")
        targets[level] = {"build_index_candidate": build, "scene": scene["path"],
                          "binding": scene["t015_binding"], "world_component_path_id": world_level["_path_id"]}
    floors = []
    for build in (139, 140):
        file = f"level{build}"
        objects = data["objects"][build]
        elevator = one(list(index(data["elevators"], file).values()), "elevator")
        elevator_id = elevator["_path_id"]
        elevator_obj = check_object(objects, elevator, "LevelElevator")
        drop = index(data["dropareas"], file).get(local(elevator["_crossDropArea"]))
        if drop is None:
            raise ValueError("missing cross-drop component")
        drop_obj = check_object(objects, drop, "LevelCrossLevelDropArea")
        ordered_levels = drop["_levelType"]
        if len(ordered_levels) != 3 or set(ordered_levels) != set(levels):
            raise ValueError("cross-drop level set mismatch")
        button_index = index(data["buttons"], file)
        registered = [local(p) for p in elevator["_buttons"]]
        if len(registered) != len(set(registered)) or not set(registered) <= button_index.keys():
            raise ValueError("invalid or duplicate registered button")
        # Keep components omitted by the array, but do not infer an active route.
        attached = [b for b in button_index.values() if local(b["_elevator"]) == elevator_id]
        if not set(registered) <= {b["_path_id"] for b in attached}:
            raise ValueError("registered button backref mismatch")
        records = []
        ordered = registered + sorted(b["_path_id"] for b in attached if b["_path_id"] not in registered)
        for pid in ordered:
            b = button_index[pid]
            obj = check_object(objects, b, "LevelElevatorButton")
            floor_index = b["_floorIndex"]
            if type(floor_index) is not int or not 0 <= floor_index < len(ordered_levels):
                raise ValueError("floor index outside cross-drop level list")
            records.append({"path_id": pid, **obj, "floor_index": floor_index,
                            "registered": pid in registered,
                            "candidate_level_type": ordered_levels[floor_index] if pid in registered else None})
        floors.append({"build_index": build, "elevator_path_id": elevator_id,
                       "elevator_object": elevator_obj, "elevator_is_enabled": elevator["_isEnabled"],
                       "cross_drop_path_id": drop["_path_id"], "cross_drop_object": drop_obj,
                       "cross_drop_levels": ordered_levels, "buttons": records})
    return {"scope": "static_candidate_only", "runtime_verified": False,
            "world": {"file": "level4", "building_type": 88, "path_id": world["_path_id"],
                      "default_level": levels[0], "more_valid_levels": levels[1:],
                      "serialized_is_free": world["_isFree"]},
            "targets": targets, "floors": floors,
            "limitation": "floor index to cross-drop array is a candidate interpretation, not verified runtime navigation"}


if __name__ == "__main__":
    import argparse
    import hashlib
    from pathlib import Path
    parser = argparse.ArgumentParser(description="Static hospital elevator evidence, not game acceptance")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    result = reconcile(load_inputs(root))
    files = [
        "reports/parity/scene-inventory-crosswalk.json",
        *(f"out/mb/{name}.jsonl.gz" for name in ("PWC.Level.LevelElevator",
           "PWC.Level.LevelElevatorButton", "PWC.Level.LevelCrossLevelDropArea",
           "PWC.World.Buildings.WorldBuilding", "PWC.World.Buildings.WorldBuildingLevel")),
        *(f"out/recon/tasks/T042/scene-contracts/level{n}/objects.jsonl" for n in (139, 140)),
    ]
    result["sources_sha256"] = {p: hashlib.sha256((root / p).read_bytes()).hexdigest() for p in files}
    raw = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    destination = root / "reports/parity/hospital-elevator-static.json"
    if args.check:
        if destination.read_text(encoding="utf-8") != raw:
            parser.exit(1, "hospital evidence is stale\n")
        print("hospital elevator static evidence matches")
    else:
        destination.write_text(raw, encoding="utf-8")
