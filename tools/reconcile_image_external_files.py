#!/usr/bin/env python3
"""Census of UI.Image.m_Sprite file references, not object or runtime resolution."""
import argparse
from collections import Counter, defaultdict
import gzip
from hashlib import sha256
import json
from pathlib import Path

DUMP = Path("out/mb/UnityEngine.UI.Image.jsonl.gz")
DIRECTORY = Path("reports/recon/t014_datapack_paths.json")
CONTRACTS = Path("out/recon/tasks/T042/scene-contracts")


def classify(pointer, externals, directory):
    if (not isinstance(pointer, dict) or type(pointer.get("m_FileID")) is not int
            or type(pointer.get("m_PathID")) is not int):
        return "invalid_or_missing_pointer", None
    slot, target = pointer["m_FileID"], pointer["m_PathID"]
    if target == 0:
        return "null_pointer", None
    if slot == 0:
        return "local_pointer_not_checked", None
    if externals is None:
        return "unmapped_source_file", None
    if not 1 <= slot <= len(externals):
        return "invalid_external_slot", None
    path = externals[slot - 1]
    hits = len(directory.get(path, ()))
    status = ("exact_datapack_path" if hits == 1 else
              "ambiguous_datapack_path" if hits > 1 else "no_exact_datapack_path")
    return status, (path, target)


def scan(rows, contracts, directory):
    seen, totals, levels = set(), Counter(), defaultdict(Counter)
    targets = defaultdict(lambda: {"path_ids": set(), "source_files": set(), "references": 0})
    for row in rows:
        name, image_id = row["_file"], row["_path_id"]
        key = name, image_id
        if not isinstance(name, str) or not name or type(image_id) is not int or not image_id or key in seen:
            raise ValueError(f"invalid or duplicate Image identity: {key}")
        seen.add(key)
        status, result = classify(row.get("m_Sprite"), contracts.get(name), directory)
        levels[name][status] += 1
        totals[status] += 1
        if result:
            path, target = result
            entry = targets[path]
            entry["path_ids"].add(target)
            entry["source_files"].add(name)
            entry["references"] += 1
            entry["status"] = status
    return {
        "image_records": len(seen), "source_files_with_records": len(levels),
        "source_files_with_contract": len(levels.keys() & contracts.keys()),
        "source_files_without_contract": sorted(levels.keys() - contracts.keys()),
        "contracts_without_image_records": sorted(contracts.keys() - levels.keys()),
        "by_status": dict(totals),
        "by_source_file": {name: dict(counts) for name, counts in levels.items()},
        "external_targets": [
            {"path": path, "reference_count": entry["references"],
             "distinct_path_ids": len(entry["path_ids"]), "source_files": len(entry["source_files"]),
             "status": entry["status"], "datapack_indices": directory.get(path, [])}
            for path, entry in sorted(targets.items(), key=lambda kv: (-kv[1]["references"], kv[0]))
        ],
    }


def build(root):
    source, index = ((root / p).read_bytes() for p in (DUMP, DIRECTORY))
    baseline = json.loads(index)
    directory = defaultdict(list)
    for item in baseline["entries"]:
        directory[item["path"]].append(item["index"])
    paths = sorted((root / CONTRACTS).glob("*/scene-contract.json"))
    if not paths:
        raise ValueError("T042 contracts missing")
    contracts = {}
    hashes = {}
    for path in paths:
        raw = path.read_bytes()
        contract = json.loads(raw)
        level = path.parent.name
        container = contract["source"]["container"]
        if (contract["serialized_payload"] != level or level in contracts or
                len(directory.get(level, ())) != 1 or
                container["sha256"] != baseline["apk_sha256"] or
                container["member"] != baseline["member"]["path"]):
            raise ValueError(f"incompatible T042 contract: {level}")
        externals = contract["external_files_declared_by_scene"]
        if not isinstance(externals, list) or any(not isinstance(x, str) for x in externals):
            raise ValueError(f"invalid external table: {level}")
        contracts[level] = externals
        hashes[str(path.relative_to(root))] = sha256(raw).hexdigest()
    contract_manifest = json.dumps(hashes, sort_keys=True, separators=(",", ":")).encode()
    rows = (json.loads(line) for line in gzip.decompress(source).splitlines() if line.strip())
    result = scan(rows, contracts, directory)
    if not result["image_records"]:
        raise ValueError("UI.Image dump is empty")
    return {
        "schema_version": 1, "scope": "static_ui_image_dump_external_file_paths_only",
        "contracts": len(contracts), "t042_contract_manifest_sha256": sha256(contract_manifest).hexdigest(),
        "source_sha256": sha256(source).hexdigest(), "directory_sha256": sha256(index).hexdigest(),
        **result,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    try:
        text = json.dumps(build(args.root), indent=2, sort_keys=True, ensure_ascii=False) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != text:
                raise ValueError("Image external files report is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, EOFError) as exc:
        p.exit(1, f"T017: {exc}\n")


if __name__ == "__main__":
    main()
