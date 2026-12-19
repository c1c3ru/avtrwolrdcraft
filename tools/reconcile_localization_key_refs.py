#!/usr/bin/env python3
"""Compare serialized localization key references to the recorded English core table."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path

TABLE = Path("out/recon/localization/core_text_en.json")
DUMPS = {
    "core_localized_text": ("PazuCore.LocalizedText", "key"),
    "afc_localized_text": ("PazuCore.PazuCoreAddressables.AFC.AFCLocalizedText", "_key"),
    "afc_localized_text_mesh_pro": ("PazuCore.PazuCoreAddressables.AFC.AFCLocalizedTextMeshPro", "_key"),
}


def table_keys(items):
    keys = set()
    for item in items:
        key = item["key"]
        if not isinstance(key, str) or not key.strip() or key in keys:
            raise ValueError("invalid or duplicate English core table key")
        keys.add(key)
    if not keys:
        raise ValueError("English core table is empty")
    return keys


def inspect(rows, field, glossary):
    seen = set()
    source_files = set()
    counts = Counter()
    keys = Counter()
    for row in rows:
        path, path_id = row["_file"], row["_path_id"]
        if (not isinstance(path, str) or not path or type(path_id) is not int
                or path_id == 0 or (path, path_id) in seen):
            raise ValueError("invalid or duplicate localization component identity")
        seen.add((path, path_id))
        source_files.add(path)
        value = row.get(field)
        if not isinstance(value, str):
            counts["missing_or_invalid_field"] += 1
        elif not value.strip():
            counts["blank_field"] += 1
        else:
            keys[value] += 1
            counts["exact_core_en_key" if value in glossary else "not_in_core_en_table"] += 1
    if not seen:
        raise ValueError("localization component dump is empty")
    return {
        "records": len(seen), "source_files": len(source_files), "distinct_nonblank_keys": len(keys),
        "by_status": dict(counts),
        "key_references": dict(keys), "exact_key_matches": sorted(glossary & keys.keys()),
    }


def build(root):
    raw = (root / TABLE).read_bytes()
    glossary = table_keys(json.loads(raw)["items"])
    data, ids = {}, Counter()
    for name, (component, field) in DUMPS.items():
        path = Path("out/mb") / (component + ".jsonl.gz")
        raw_dump = (root / path).read_bytes()
        rows = (json.loads(line) for line in gzip.decompress(raw_dump).splitlines() if line.strip())
        result = inspect(rows, field, glossary)
        if name.startswith("afc_"):
            ids.update(result["key_references"])
        data[name] = {"source": str(path), "sha256": sha256(raw_dump).hexdigest(),
                      "field": field, **result}
    return {
        "schema_version": 1, "scope": "static_localization_key_crosswalk_to_english_core_only",
        "english_core": {"source": str(TABLE), "sha256": sha256(raw).hexdigest(), "distinct_keys": len(glossary)},
        "afc_distinct_nonblank_keys_union": len(ids), "components": data,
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
                raise ValueError("localization key report is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, EOFError) as exc:
        p.exit(1, f"T019: {exc}\n")


if __name__ == "__main__":
    main()
