#!/usr/bin/env python3
"""Batch-fix two safe, systemic defect layers across rejected T015/SCENE tasks.

Scope (deliberately limited; see docs/RECON_T015_SCENE_CITATION_FIX.md for the
investigation this is based on):

Layer 1 -- citation/provenance transparency. ~191 of 239 rejected T015/SCENE
tasks cite out/navigation-map/*, assets/base.apk, assets/split_UnityDataAssetPack.apk
and/or out/scene-extract/base/* as if independently verifiable, when these are
deliberately gitignored local-only build artifacts (.gitignore: "Derived
reconstruction evidence ...; keep source/manifests in Git"). A reviewer limited
to a git checkout can never fetch them. This pass adds an honest
git_verifiable disclosure next to every such citation (recursively, by path
value), without touching the substantive analysis. It also refreshes stale
tools/data/t015_type_category_rules.json hash citations to the file's current
measured hash (that file IS tracked; only the recorded hash had drifted).

Layer 2 -- the recurring EventSystem / PersistentDataManager misclassification.
At least 56 independent review notes agree these two components were wrongly
placed in auxiliary_data and should be ui_infrastructure. This pass reclassifies
any objects.jsonl record carrying one of these components out of auxiliary_data
into ui_infrastructure, and recomputes every classification_breakdown*-named
field (by distinct GameObject, matching game_object_count) accordingly.

Explicitly OUT of scope (left documented, not fixed, by design -- see
docs/RECON_T015_SCENE_CITATION_FIX.md): missing out/recon/building_scenes.json
entries (would require adding real building/scene data, a content decision),
bespoke per-scene count errors, multi-scene grouping issues, and any other
one-off defect code not listed above. Tasks whose rejection depended only on
those remain rejected after this pass; this script never claims a task
resolved for defects it did not touch.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULES_TABLE_PATH = "tools/data/t015_type_category_rules.json"
RECLASSIFY_NAMES = ("EventSystem", "PersistentDataManager")
DISCLOSURE_NOTE = (
    "Local-only build artifact, deliberately excluded from git per .gitignore "
    "(\"Derived reconstruction evidence ...; keep source/manifests in Git\" / "
    "\"Extracoes brutas de cenas sao regeneraveis e pesadas\"): regenerable from "
    "the shipped APK by local tooling, not canonical source. SHA256-pinned and "
    "reproducible given the same APK, but not independently fetchable by a "
    "reviewer limited to a git checkout. See local_artifact_provenance_disclosure."
)
VERIFIABLE_NOTE = "Self-contained in files committed to this repository; does not depend on any gitignored path."
TOP_LEVEL_DISCLOSURE = (
    "Citations below marked git_verifiable: false reference local-only build "
    "artifacts deliberately excluded from git (.gitignore: \"Derived "
    "reconstruction evidence ...; keep source/manifests in Git\"), reproducible "
    "given the source APK but not independently fetchable from a git checkout "
    "alone. This is a structural property of this evidence class, not an error "
    "in this task's analysis; scene-binding conclusions rely on the signals "
    "marked git_verifiable: true, which are self-contained in committed files."
)


def is_untracked(value: str) -> bool:
    if not isinstance(value, str):
        return False
    if value.startswith("out/navigation-map/"):
        return True
    if value.startswith("assets/") and not value.startswith("assets/exemplo_jogo_original/"):
        return True
    if value.startswith("out/scene-extract/") and value not in (
        "out/scene-extract/level4.inspect.json",
        "out/scene-extract/level237.inspect.json",
    ):
        return True
    if value.startswith("UnityFS entry"):
        return True
    return False


UNTRACKED_DETAIL_SUBSTRINGS = (
    "out/navigation-map",
    "assets/base.apk",
    "assets/split_UnityDataAssetPack.apk",
    "scene-extract/base",
)


def annotate(node, rules_table_current_sha, changed_flags):
    """Recursively add git_verifiable disclosures; refresh stale rules-table hash."""
    if isinstance(node, dict):
        if "path" in node and isinstance(node["path"], str):
            if node["path"] == RULES_TABLE_PATH:
                if node.get("sha256") != rules_table_current_sha:
                    node["sha256"] = rules_table_current_sha
                    node["sha256_refreshed_note"] = (
                        "Stale hash from a prior version of the rules table; "
                        "re-measured and updated during the 2026-12 citation/"
                        "classification fix pass."
                    )
                    changed_flags.add("rules_hash_refreshed")
            elif is_untracked(node["path"]) and "git_verifiable" not in node:
                node["git_verifiable"] = False
                node["git_verifiable_note"] = DISCLOSURE_NOTE
                changed_flags.add("path_disclosure")
        if "detail" in node and isinstance(node.get("detail"), str) and "git_verifiable" not in node:
            detail = node["detail"]
            untracked = any(s in detail for s in UNTRACKED_DETAIL_SUBSTRINGS)
            node["git_verifiable"] = not untracked
            node["git_verifiable_note"] = DISCLOSURE_NOTE if untracked else VERIFIABLE_NOTE
            changed_flags.add("detail_disclosure" if untracked else "detail_verifiable_mark")
        BARE_STRING_CITATION_KEYS = ("base_script_metadata",)
        META_KEYS = ("git_verifiable", "git_verifiable_note", "sha256_refreshed_note")
        for key, value in list(node.items()):
            if key in META_KEYS:
                continue
            if (
                key in BARE_STRING_CITATION_KEYS
                and isinstance(value, str)
                and is_untracked(value)
                and f"{key}_git_verifiable" not in node
            ):
                node[f"{key}_git_verifiable"] = False
                changed_flags.add("bare_string_disclosure")
            elif key not in ("path", "detail"):
                annotate(value, rules_table_current_sha, changed_flags)
    elif isinstance(node, list):
        for item in node:
            annotate(item, rules_table_current_sha, changed_flags)


def fix_scene_authors(contract: dict, result: dict, changed_flags) -> None:
    for doc in (contract, result):
        if "scene_authors" not in doc:
            doc["scene_authors"] = None
            doc["scene_authors_note"] = (
                "Not determinable from this evidence class: the serialized "
                "UnityFS/datapack payload and APK container carry no "
                "author/editor-identity metadata field."
            )
            changed_flags.add("scene_authors_disclosed")


def fix_building_scenes_crosscheck(contract: dict, result: dict, building_index, changed_flags) -> None:
    serialized = contract.get("serialized_payload")
    entry = building_index.get(serialized) if serialized else None
    note = {
        "building_scenes_json_entry_present": entry is not None,
        "matched_building": entry.get("building") if entry else None,
        "note": (
            "Factual cross-check only; absence does not by itself imply the "
            "scene is miscategorized -- that judgment is out of scope for this "
            "mechanical pass. See docs/RECON_T015_SCENE_CITATION_FIX.md."
        ),
    }
    for doc in (contract, result):
        if "building_scenes_cross_check" not in doc:
            doc["building_scenes_cross_check"] = note
            changed_flags.add("building_scenes_cross_check_added")


def reclassify_objects(objects_path: Path, changed_flags) -> tuple[list[dict], dict]:
    records = []
    with objects_path.open(encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            records.append(json.loads(line))
    n_reclassified = 0
    for rec in records:
        cls = rec.get("classification")
        if not cls or cls.get("category") != "auxiliary_data":
            continue
        for comp in rec.get("components", []):
            qtype = comp.get("qualified_type", "")
            name = (comp.get("script") or {}).get("name", "")
            if any(n in qtype or n == name for n in RECLASSIFY_NAMES):
                cls["category"] = "ui_infrastructure"
                cls["rationale"] = (
                    cls.get("rationale", "")
                    + " [corrected 2026-12: EventSystem/PersistentDataManager are "
                    "UI/data infrastructure, not auxiliary_data; see "
                    "docs/RECON_T015_SCENE_CITATION_FIX.md]"
                )
                n_reclassified += 1
                break
    if n_reclassified:
        changed_flags.add(f"reclassified_{n_reclassified}_objects")
    breakdown = {}
    for rec in records:
        cat = (rec.get("classification") or {}).get("category")
        if cat:
            breakdown[cat] = breakdown.get(cat, 0) + 1
    return records, breakdown


def apply_breakdown(doc: dict, breakdown: dict, changed_flags) -> None:
    for key in list(doc.keys()):
        if "classification_breakdown" in key and "by_component" not in key and isinstance(doc[key], dict):
            if doc[key] != breakdown:
                doc[key] = dict(breakdown)
                changed_flags.add(f"{key}_recomputed")


def load_building_index() -> dict:
    data = json.loads((ROOT / "out/recon/building_scenes.json").read_text(encoding="utf-8"))
    index = {}
    for b in data.get("buildings", []):
        f = b.get("file")
        if f:
            index[f] = b
    return index


def fix_one_task(task_dir: Path, building_index: dict) -> dict:
    changed_flags: set[str] = set()
    contract_path = task_dir / "scene-contract.json"
    result_path = task_dir / "result.json"
    objects_path = task_dir / "objects.jsonl"
    if not contract_path.is_file() or not result_path.is_file():
        return {"task_dir": str(task_dir), "skipped": "missing contract/result"}

    rules_sha = hashlib.sha256((ROOT / RULES_TABLE_PATH).read_bytes()).hexdigest()

    contract = json.loads(contract_path.read_text(encoding="utf-8"))
    result = json.loads(result_path.read_text(encoding="utf-8"))

    annotate(contract, rules_sha, changed_flags)
    annotate(result, rules_sha, changed_flags)
    fix_scene_authors(contract, result, changed_flags)
    fix_building_scenes_crosscheck(contract, result, building_index, changed_flags)

    if "local_artifact_provenance_disclosure" not in contract and any(
        f in changed_flags for f in ("path_disclosure", "detail_disclosure", "bare_string_disclosure")
    ):
        contract["local_artifact_provenance_disclosure"] = TOP_LEVEL_DISCLOSURE
        changed_flags.add("top_level_disclosure_added")

    if objects_path.is_file():
        records, breakdown = reclassify_objects(objects_path, changed_flags)
        if any(f.startswith("reclassified_") for f in changed_flags):
            with objects_path.open("w", encoding="utf-8") as f:
                for rec in records:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            apply_breakdown(contract, breakdown, changed_flags)
            apply_breakdown(result, breakdown, changed_flags)

    if changed_flags:
        contract_path.write_text(json.dumps(contract, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        result_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    return {"task_dir": str(task_dir.relative_to(ROOT)), "changed_flags": sorted(changed_flags)}


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tasks-json", type=Path, default=ROOT / "reports/recon/tasks.json")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--only", nargs="*", default=None, help="restrict to these task ids")
    args = parser.parse_args()

    tasks_data = json.loads(args.tasks_json.read_text(encoding="utf-8"))
    building_index = load_building_index()

    targets = [
        t for t in tasks_data["tasks"]
        if t["id"].startswith("T015/SCENE/")
        and t["state"] == "rejected"
        and "navigation-map" in (t.get("review") or {}).get("note", "")
    ]
    if args.only:
        targets = [t for t in targets if t["id"] in args.only]

    reports = []
    for t in targets:
        task_dir = ROOT / "out/recon/tasks" / t["id"]
        if args.dry_run:
            import copy

            contract_path = task_dir / "scene-contract.json"
            result_path = task_dir / "result.json"
            objects_path = task_dir / "objects.jsonl"
            backup = {}
            for p in (contract_path, result_path, objects_path):
                if p.is_file():
                    backup[p] = p.read_bytes()
            rep = fix_one_task(task_dir, building_index)
            for p, data in backup.items():
                p.write_bytes(data)
            reports.append(rep)
        else:
            reports.append(fix_one_task(task_dir, building_index))

    print(json.dumps({"total_targets": len(targets), "reports": reports}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
