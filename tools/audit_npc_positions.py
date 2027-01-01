#!/usr/bin/env python3
"""Compare committed NPC position records, not runtime presence or animation (#203)."""
import json
from collections import Counter
from pathlib import Path

from classify_npc_look_coverage import INTERIOR_NPCS, INTERIORS_DIR


def load_manifests(root: Path) -> dict:
    return {
        path.parent.name: json.loads(path.read_text())["npcs"]
        for path in sorted(root.glob("*/*_npcs.json"))
        if path.name == f"{path.parent.name}_npcs.json"
    }


def _records(scenes: dict) -> Counter:
    return Counter(
        (scene, entry["id"], entry["x"], entry["y"])
        for scene, entries in scenes.items()
        for entry in entries
    )


def _report_records(records: Counter) -> list:
    return [
        {"scene": scene, "id": id_, "x": x, "y": y, "count": count}
        for (scene, id_, x, y), count in sorted(records.items())
    ]


def _repeated_ids(records: Counter) -> list:
    identities = Counter()
    for (scene, id_, _, _), count in records.items():
        identities[scene, id_] += count
    return [
        {"scene": scene, "id": id_, "count": count}
        for (scene, id_), count in sorted(identities.items()) if count > 1
    ]


def compare_positions(source: dict, manifests: dict) -> dict:
    expected = _records({scene: data["avatars"] for scene, data in source.items()})
    actual = _records(manifests)
    return {
        "basis": "scene_id_xy_multiset_static_only",
        "source_records": sum(expected.values()),
        "client_records": sum(actual.values()),
        "matched_records": sum((expected & actual).values()),
        "source_only": _report_records(expected - actual),
        "client_only": _report_records(actual - expected),
        "source_repeated_ids": _repeated_ids(expected),
        "client_repeated_ids": _repeated_ids(actual),
        "source_origin_records": sum(n for (_, _, x, y), n in expected.items() if x == y == 0),
        "client_origin_records": sum(n for (_, _, x, y), n in actual.items() if x == y == 0),
        "scenes_without_manifest": sorted(source.keys() - manifests.keys()),
        "manifest_scenes_without_source": sorted(manifests.keys() - source.keys()),
    }


if __name__ == "__main__":
    source = json.loads(INTERIOR_NPCS.read_text())
    report = compare_positions(source, load_manifests(INTERIORS_DIR))
    print(json.dumps(report, indent=2, ensure_ascii=False))
