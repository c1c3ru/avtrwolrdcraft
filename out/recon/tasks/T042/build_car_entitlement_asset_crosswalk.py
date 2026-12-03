#!/usr/bin/env python3
"""Join serialized CarMaker appearance data to the native car breed/flag map."""
from __future__ import annotations

import gzip
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
LEVEL_APPEARANCE = ROOT / "out/mb/PWC.CarsMaker.LevelCarAppearance.jsonl.gz"
CAR_VIEW = ROOT / "out/mb/PWC.CarsMaker.CarView.jsonl.gz"
ENTITLEMENT = ROOT / "out/recon/tasks/T042/vehicle-pet-entitlement-runtime/report.json"
EXPANSION_CROSSWALK = ROOT / "out/recon/tasks/T033/clothing-gates-crosswalk.json"
OUT = ROOT / "out/recon/tasks/T042/car-entitlement-asset-crosswalk.json"
PACK_SUFFIX = re.compile(r"_P(\d+)$")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def rows(path: Path) -> list[dict]:
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def main() -> None:
    appearance_rows = rows(LEVEL_APPEARANCE)
    view_by_id = {row["_path_id"]: row for row in rows(CAR_VIEW)}
    entitlement = json.loads(ENTITLEMENT.read_text(encoding="utf-8"))
    native_by_pack = {}
    for row in entitlement["breed_flag_map_initializer"]["entries"]:
        if row["spine"] == "Car":
            match = re.search(r"P(\d+)$", row["flag"])
            if match:
                native_by_pack[match.group(1)] = row
    serialized = json.loads(EXPANSION_CROSSWALK.read_text(encoding="utf-8"))
    expansion_flags = sorted({row["flag"] for row in serialized["rows"]
                              if row.get("spine") == "Car" and row.get("dataset") == "expansion"})
    results = []
    for appearance in appearance_rows:
        view_id = appearance.get("_carView", {}).get("m_PathID")
        view = view_by_id.get(view_id)
        skins = view.get("_defaultSkins", []) if view else []
        pack_rows = []
        for skin in skins:
            skin_name = skin.get("SkinName", "")
            match = PACK_SUFFIX.search(skin_name)
            if not match:
                continue
            pack = match.group(1)
            native = native_by_pack.get(pack)
            pack_rows.append({
                "skin_name": skin_name,
                "category_enum": skin.get("Category"),
                "pack_suffix": pack,
                "native_car_breed_key": native.get("breed_key") if native else None,
                "native_inventory_flag": native.get("flag") if native else None,
                "flag_present_in_serialized_expansion_crosswalk": bool(native and native["flag"] in expansion_flags),
                "association_evidence": "STATIC_skin_name_suffix_to_native_flag_suffix_join",
            })
        results.append({
            "serialized_file": appearance["_file"],
            "level_car_appearance_component_path_id": appearance["_path_id"],
            "game_object_path_id": appearance.get("m_GameObject", {}).get("m_PathID"),
            "car_view_component_path_id": view_id,
            "car_view_game_object_path_id": view.get("m_GameObject", {}).get("m_PathID") if view else None,
            "car_view_lookup_status": "exact_file_and_path_id_match" if view else "unresolved",
            "default_skin_count": len(skins),
            "default_skins_with_pack_suffix": pack_rows,
            "inventory_flag_mapping_basis": "Car breed map initializer from shipped native code; serialized CarView skin suffix is a separate data join",
        })
    results.sort(key=lambda x: (x["serialized_file"], x["level_car_appearance_component_path_id"]))
    out = {
        "status": "static_car_view_to_native_flag_suffix_crosswalk_runtime_unobserved",
        "sources": {
            "level_car_appearance": {"path": str(LEVEL_APPEARANCE.relative_to(ROOT)), "sha256": sha256(LEVEL_APPEARANCE)},
            "car_view": {"path": str(CAR_VIEW.relative_to(ROOT)), "sha256": sha256(CAR_VIEW)},
            "native_entitlement_report": {"path": str(ENTITLEMENT.relative_to(ROOT)), "sha256": sha256(ENTITLEMENT)},
            "serialized_car_expansion_crosswalk": {"path": str(EXPANSION_CROSSWALK.relative_to(ROOT)), "sha256": sha256(EXPANSION_CROSSWALK)},
        },
        "summary": {
            "level_car_appearance_rows": len(appearance_rows),
            "car_views_exactly_joined": sum(row["car_view_lookup_status"] == "exact_file_and_path_id_match" for row in results),
            "car_view_pack_suffixes": sorted({skin["pack_suffix"] for row in results for skin in row["default_skins_with_pack_suffix"]}),
            "native_car_flags_joined": sorted({skin["native_inventory_flag"] for row in results for skin in row["default_skins_with_pack_suffix"] if skin["native_inventory_flag"]}),
            "native_car_flags_also_in_serialized_expansion_crosswalk": expansion_flags,
        },
        "limitations": ["The CarView skin suffix to car pack flag relationship is a static suffix join; the native breed/flag map and expansion crosswalk independently support the same pack IDs.",
                        "PrefabGuidPaths.flags is unrelated metadata and is not used as an entitlement value.",
                        "No maker UI click, ownership result, selected appearance persistence, or in-world vehicle use was observed."],
        "appearances": results,
    }
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(OUT.relative_to(ROOT)), **out["summary"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
