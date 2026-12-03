#!/usr/bin/env python3
"""Recover explicit CarMaker/pet breed entitlement mappings from IL2CPP metadata and native code."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
DATA = ROOT / "out/recon/il2cpp"
CS = ROOT / "out/cpp2il/DiffableCs/Assembly-CSharp/PWC"
OUTPUT = ROOT / "out/recon/tasks/T042/vehicle-pet-entitlement-runtime"
DISASM = ROOT / "tools/recon_disasm.py"
CALLERS = ROOT / "tools/recon_callers.py"


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def enum_values(path: Path) -> dict[int, str]:
    text = path.read_text(encoding="utf-8")
    body = text[text.index("{") + 1 : text.rindex("}")]
    values: dict[int, str] = {}
    current = -1
    for raw in body.splitlines():
        line = raw.split("//", 1)[0].strip().rstrip(",")
        m = re.fullmatch(r"([A-Za-z_]\w*)\s*(?:=\s*(-?\d+))?", line)
        if m:
            current = int(m.group(2)) if m.group(2) else current + 1
            values[current] = m.group(1)
    return values


def run(*args: str) -> str:
    return subprocess.run(args, cwd=ROOT, check=True, text=True, capture_output=True).stdout


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    methods = [json.loads(line) for line in (DATA / "assembly_csharp_methods.jsonl").open()]

    def address(suffix: str) -> str:
        hits = [m for m in methods if m.get("vaddr") and
                (m["declaring_type"] + "." + m["name"]).endswith(suffix)]
        if len(hits) != 1:
            raise ValueError(f"expected one native method for {suffix}, found {len(hits)}")
        return hits[0]["vaddr"]

    enum_path = CS / "Inventory/InventoryFlagType.cs"
    spine_path = CS / "AvatarSpine/SpineType.cs"
    flags = enum_values(enum_path)
    spines = enum_values(spine_path)
    cctor = address("AvatarSpineBreedWithInventoryFlagsMap..cctor")
    cctor_text = run("tools/venv/bin/python", str(DISASM), "@" + cctor, "--data", str(DATA), "--cap", "32768")
    (OUTPUT / "breed-flag-map-initializer.asm.txt").write_text(cctor_text, encoding="utf-8")

    # In this initializer, Add(key, flag) is the call at 0x28f6a3c and the
    # enclosing Add(spineType, dictionary) is the call at 0x28b1c1c.
    symbols: dict[str, str] = {}
    value = None
    pending: list[dict] = []
    groups: list[dict] = []
    last_w1 = None
    for line in cctor_text.splitlines():
        m = re.search(r'ldr\s+(x\w+),.*; "([^"]+)"', line)
        if m:
            symbols[m.group(1)] = m.group(2)
        else:
            m = re.search(r"ldr\s+(x\w+),\s*\[(x\w+)(?:,|\])", line)
            if m and m.group(2) in symbols:
                symbols[m.group(1)] = symbols[m.group(2)]
        m = re.search(r"mov\s+w1, #(?:0x([0-9a-fA-F]+)|(\d+))", line)
        if m:
            last_w1 = int(m.group(1), 16) if m.group(1) else int(m.group(2))
        m = re.search(r"mov\s+w2, #(?:0x([0-9a-fA-F]+)|(\d+))", line)
        if m:
            value = int(m.group(1), 16) if m.group(1) else int(m.group(2))
        if "bl     #0x28f6a3c" in line:
            if symbols.get("x1") is None or value is None:
                raise ValueError(f"incomplete breed/flag insertion near: {line}")
            pending.append({"breed_key": symbols["x1"], "flag_value": value, "instruction": line.strip()})
            value = None
        if "bl     #0x28b1c1c" in line:
            if last_w1 is None or not pending:
                raise ValueError(f"incomplete spine map insertion near: {line}")
            groups.append({"spine_value": last_w1, "entries": pending})
            pending = []
    if pending or not groups:
        raise ValueError("initializer parsing left ungrouped breed/flag entries")

    mapping = []
    for group in groups:
        spine = spines[group["spine_value"]]
        for item in group["entries"]:
            mapping.append({**item, "spine_value": group["spine_value"], "spine": spine,
                            "flag": flags[item["flag_value"]]})
    if len(mapping) != 27 or len({(r["spine"], r["breed_key"]) for r in mapping}) != len(mapping):
        raise ValueError("unexpected number of breed/flag pairs or duplicate breed keys")
    expected_counts = {"Cat": 6, "Dog": 16, "Horse": 2, "Car": 3}
    actual_counts = {name: sum(row["spine"] == name for row in mapping) for name in expected_counts}
    if actual_counts != expected_counts:
        raise ValueError(f"unexpected breed/flag table shape: {actual_counts}")

    asset_report_path = ROOT / "out/recon/tasks/T042/world-vehicles-accessories-pets.json"
    asset_report = json.loads(asset_report_path.read_text(encoding="utf-8"))
    preset_breeds = {(spine, breed) for spine, data in asset_report["pets"]["breed_preset_data"].items()
                     for breed in data["unique_breeds"]}
    for row in mapping:
        row["preset_name_matches_breed_key"] = (row["spine"], row["breed_key"]) in preset_breeds
    pet_breed_gate_coverage = {}
    for spine in ("Cat", "Dog", "Horse"):
        presets = sorted(breed for pet_spine, breed in preset_breeds if pet_spine == spine)
        gated = sorted(row["breed_key"] for row in mapping if row["spine"] == spine)
        pet_breed_gate_coverage[spine] = {
            "preset_breeds": presets,
            "mapped_to_inventory_flags": gated,
            "no_inventory_flag_mapping": sorted(set(presets) - set(gated)),
        }

    crosswalk_path = ROOT / "out/recon/tasks/T033/clothing-gates-crosswalk.json"
    crosswalk = json.loads(crosswalk_path.read_text(encoding="utf-8"))
    car_crosswalk = [r for r in crosswalk["rows"] if r.get("spine") == "Car"]
    mapped_car_flags = {r["flag"] for r in mapping if r["spine"] == "Car"}
    crosswalk_car_flags = sorted({r["flag"] for r in car_crosswalk})
    if not all(r["preset_name_matches_breed_key"] for r in mapping if r["spine"] != "Car"):
        raise ValueError("native pet breed keys do not all match the extracted preset breed names")
    if mapped_car_flags != set(crosswalk_car_flags) or any(r["dataset"] != "expansion" for r in car_crosswalk):
        raise ValueError("native car flags do not match only the serialized expansion crosswalk")

    methods_of_interest = [
        "AvatarSpineBreedWithInventoryFlagsMap.CanUseBreed",
        "AvatarSpineBreedWithInventoryFlagsMap.TryGetBreedForFlag",
        "AvatarSpineBreedWithInventoryFlagsMap.GetFirstValidBreed",
        "InventorySkinsUtils.ForEachOwnedPremiumSkinFlag",
        "AvatarMakerExpansionPackManager.InitAvailableExpansionPacks",
        "AvatarMakerThumbsManager.GetOwnedPackFlagsInTabOrder",
        "AvatarMakerThumbsManager.FilterByClaimedInventoryFlags",
        "CarMakerManager.OnExpansionPackCategoryButtonClick",
        "DisplayClass2_0.<OnExpansionPackCategoryButtonClick>b__0",
        "DisplayClass40_0.<AfterThumbsScaleDownAnimation>b__4",
        "DisplayClass40_0.<AfterThumbsScaleDownAnimation>g__GetBreedName|3",
        "InventoryFlagTypeExtensionMethods.SetCarBreedPackData",
        "CarAppearance.IsBreedOwned",
        "AvatarMakerCarManager.OnThumbClick",
        "AvatarMakerCatManager.OnThumbClick",
        "AvatarMakerDogManager.OnThumbClick",
        "AvatarMakerHorseManager.OnThumbClick",
        "AvatarMakerManager.ChangeBreedType",
        "AvatarMakerManager.SaveCharacterData",
        "AvatarMakerManager.DoneButton",
        "AvatarMakerManager.LeaveToLobby",
        "AvatarMakerManager.OnApplicationPause",
    ]
    flow = {}
    for suffix in methods_of_interest:
        hits = [m for m in methods if m.get("vaddr") and
                (m["declaring_type"] + "." + m["name"]).endswith(suffix)]
        if not hits:
            continue
        method = hits[0]
        full_name = method["declaring_type"] + "." + method["name"]
        text = run("tools/venv/bin/python", str(DISASM), "@" + method["vaddr"],
                   "--data", str(DATA), "--cap", "16384")
        file_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", full_name) + ".asm.txt"
        (OUTPUT / file_name).write_text(text, encoding="utf-8")
        calls = re.findall(r"; -> ([A-Za-z0-9_.$<>`]+)", text)
        flow[full_name] = {"address": method["vaddr"], "evidence_file": file_name,
                           "direct_calls_observed": calls}

    caller_targets = [
        "AvatarSpineBreedWithInventoryFlagsMap.CanUseBreed",
        "AvatarSpineBreedWithInventoryFlagsMap.TryGetBreedForFlag",
        "InventorySkinsUtils.ForEachOwnedPremiumSkinFlag",
        "AvatarMakerManager.ChangeBreedType",
        "AvatarMakerManager.SaveCharacterData",
    ]
    callers_text = run("tools/venv/bin/python", str(CALLERS), *caller_targets, "--data", str(DATA))
    (OUTPUT / "direct-callers.txt").write_text(callers_text, encoding="utf-8")
    scene_index_path = ROOT / "out/recon/tasks/T042/scene-child-index.json"
    scene_index = json.loads(scene_index_path.read_text(encoding="utf-8")) if scene_index_path.exists() else None

    report = {
        "status": "static_entitlement_mapping_and_flow_recovered_runtime_unobserved",
        "analysis_boundary": "IL2CPP native disassembly and serialized data; not an execution of the target app",
        "sources": {
            "libil2cpp": {"path": str((DATA / "libil2cpp.so").relative_to(ROOT)), "sha256": digest(DATA / "libil2cpp.so")},
            "method_metadata": {"path": str((DATA / "assembly_csharp_methods.jsonl").relative_to(ROOT)), "sha256": digest(DATA / "assembly_csharp_methods.jsonl")},
            "spine_enum": {"path": str(spine_path.relative_to(ROOT)), "sha256": digest(spine_path)},
            "inventory_flag_enum": {"path": str(enum_path.relative_to(ROOT)), "sha256": digest(enum_path)},
            "pet_breed_presets": {"path": str(asset_report_path.relative_to(ROOT)), "sha256": digest(asset_report_path),
                                  "original_text_asset_sha256": asset_report["inputs"]["petmaker_breeds_data"]["sha256"]},
            "car_expansion_crosswalk": {"path": str(crosswalk_path.relative_to(ROOT)), "sha256": digest(crosswalk_path)},
            **({"scene_child_index": {"path": str(scene_index_path.relative_to(ROOT)), "sha256": digest(scene_index_path)}}
               if scene_index is not None else {}),
        },
        "breed_flag_map_initializer": {"address": cctor, "target": "PWC.AvatarSpine.AvatarSpineBreedWithInventoryFlagsMap..cctor",
                                        "native_calls_decoded": "Dictionary.Add(breed, InventoryFlagType), then Dictionary.Add(SpineType, breedMap)",
                                        "entries": mapping},
        "breed_flag_entry_counts": actual_counts,
        "pet_breed_gate_coverage": pet_breed_gate_coverage,
        "unmapped_breed_gate_semantics": "CanUseBreed returns true on the native dictionary-miss branch; mapped breeds call InventoryManager.ContainsFlagType.",
        "car_crosswalk_reconciliation": {"initializer_flags": sorted(mapped_car_flags),
                                         "serialized_expansion_table_flags": crosswalk_car_flags,
                                         "exact_flag_sets_match": mapped_car_flags == set(crosswalk_car_flags),
                                         "serialized_car_skin_rows": len(car_crosswalk),
                                         "serialized_car_skin_dataset_counts": {
                                             name: sum(r["dataset"] == name for r in car_crosswalk)
                                             for name in sorted({r["dataset"] for r in car_crosswalk})}},
        "runtime_flow_static_evidence": flow,
        "direct_caller_evidence": {"evidence_file": "direct-callers.txt",
                                    "coverage": "direct BL/B callers from AArch64; virtual/interface/delegate invocations are not counted"},
        "scene_roster_progress": ({"buildsettings_paths": scene_index["summary"]["unique_paths"],
                                   "deterministic_scene_children": scene_index["summary"]["deterministic_scene_child_ids"],
                                   "static_path_classification_only": True,
                                   "scene_contracts_pending": scene_index["summary"]["all_scene_contracts_pending"],
                                   "cached_root_inventory_payload_candidates": scene_index["summary"].get("cached_root_inventory_payload_candidates", 0),
                                   "cached_root_inventory_total_roots": scene_index["summary"].get("cached_root_inventory_total_roots", 0),
                                   "locally_inspected_payload_candidates": scene_index["summary"].get("locally_inspected_payload_candidates", 0),
                                   "raw_payloads_exactly_crosschecked_against_cached_roots": scene_index["summary"].get("raw_payloads_exactly_crosschecked_against_cached_roots", 0),
                                   "vehicle_pet_root_name_candidates": scene_index["summary"].get("vehicle_pet_root_name_candidates", 0),
                                   "serialized_PDPrefab_component_joins": scene_index["summary"].get("serialized_PDPrefab_component_joins", 0),
                                   "serialized_PDSceneObject_component_joins": scene_index["summary"].get("serialized_PDSceneObject_component_joins", 0),
                                   "PDPrefab_scene_object_references": scene_index["summary"].get("PDPrefab_scene_object_references", 0),
                                   "PDPrefab_scene_object_references_resolved": scene_index["summary"].get("PDPrefab_scene_object_references_resolved", 0),
                                   "child_status_counts": scene_index["summary"].get("child_status_counts", {})}
                                  if scene_index is not None else None),
        "runtime_observation": {"status": "not_observed", "reason": "REA ADB device inventory returned no attached devices",
                                "evidence_id": "ev_d271bcd7bd54a9dc8c6887e5f5f4e0ad35bcadda309eb4e2469ac402"},
        "remaining_unknowns": [
            "No in-app click-through, gate denial/allowance, persistence across relaunch, or actual world-scene vehicle/pet use was observed during this run.",
            "The 254 BuildSettings paths have deterministic child records and path-based categories. Static scene inventories cover 253 packaged level payload candidates; 252 cached root inventories match exactly. There are 8,050 exact PDPrefab component joins, 14,817 resolved PDSceneObject references, and 180 vehicle/pet token-name candidates. BuildSettings index-to-payload binding, external references, behavior-field semantics, access and runtime behavior, and per-scene acceptance remain pending; level0 is absent from the datapack. This report closes only the static vehicle/pet entitlement mapping and maker flow slice.",
            "Direct-call census excludes virtual, interface, and delegate edges; inspect the retained method bodies for those dispatch paths.",
        ],
    }
    (OUTPUT / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"report": str((OUTPUT / "report.json").relative_to(ROOT)),
                      "breed_flag_entries": len(mapping), "spines": sorted({r["spine"] for r in mapping}),
                      "car_flags_exactly_match_expansion_crosswalk": report["car_crosswalk_reconciliation"]["exact_flag_sets_match"],
                      "flow_methods": len(flow), "runtime_observed": False}, ensure_ascii=False))


if __name__ == "__main__":
    main()
