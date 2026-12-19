#!/usr/bin/env python3
"""Locate language-named JSON TextAssets and compare their keys to T019 AFC."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

import UnityPy
from UnityPy.enums import ClassIDType

from reconcile_apk_members import digest

RESOURCE_SIZE = 327041532
RESOURCE_SHA256 = "e6365c794ebb90a94dd59f9e6508612f4064067f00f7b4c9261b5b684d49a2dd"
MEMBER = Path("reports/recon/t019_localization_key_refs.json")
MAX_ASSET_BYTES = 16 * 1024 * 1024
LANGUAGE_NAME = re.compile(r"[a-z]{2}(?:[-_][A-Za-z]{2,8})*")


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON member: {key}")
        result[key] = value
    return result


def locale_table(name, data):
    if not LANGUAGE_NAME.fullmatch(name):
        return None
    try:
        value = json.loads(data, object_pairs_hook=unique_pairs)
    except (ValueError, UnicodeError):
        return None
    if not isinstance(value, dict) or value.keys() != {name}:
        return None
    strings = value[name]
    if not isinstance(strings, dict) or not strings or any(
        not key.strip() or not isinstance(text, str) for key, text in strings.items()
    ):
        return None
    return strings


def measure(strings, keys):
    found = keys & strings.keys()
    return {
        "table_keys": len(strings),
        "afc_keys_present": len(found),
        "afc_keys_with_nonblank_value": sum(bool(strings[key].strip()) for key in found),
        "afc_keys_with_blank_value": sorted(k for k in found if not strings[k].strip()),
        "afc_keys_not_in_this_table": sorted(keys - strings.keys()),
    }


def build(resources, key_report):
    raw = key_report.read_bytes()
    report = json.loads(raw)
    keys = set().union(*(report["components"][name]["key_references"] for name in
                         ("afc_localized_text", "afc_localized_text_mesh_pro")))
    if not keys or len(keys) != report["afc_distinct_nonblank_keys_union"]:
        raise ValueError("AFC key denominator differs from T019")
    with resources.open("rb") as stream:
        if stream.seek(0, 2) != RESOURCE_SIZE:
            raise ValueError("resources.assets size differs from T017")
        stream.seek(0)
        if digest(stream)[1] != RESOURCE_SHA256:
            raise ValueError("resources.assets hash differs from T017")

    env = UnityPy.load(str(resources))
    if len(env.files) != 1:
        raise ValueError("expected one serialized asset file")
    parsed, = env.files.values()
    census = Counter()
    matches = []
    for path_id, reader in sorted(parsed.objects.items()):
        if reader.type != ClassIDType.TextAsset:
            continue
        census["text_asset_headers"] += 1
        if reader.byte_size > MAX_ASSET_BYTES:
            census["above_size_limit"] += 1
            continue
        asset = reader.read()
        census["text_assets_read"] += 1
        if not LANGUAGE_NAME.fullmatch(asset.m_Name):
            continue
        census["language_named_assets"] += 1
        payload = asset.m_Script
        strings = locale_table(asset.m_Name, payload)
        if strings is None:
            census["language_named_without_expected_envelope"] += 1
            continue
        if isinstance(payload, str):
            payload = payload.encode("utf-8", "surrogateescape")
        matches.append({"path_id": str(path_id), "language": asset.m_Name,
                        "table_sha256": sha256(payload).hexdigest(), **measure(strings, keys)})
    if not matches:
        raise ValueError("no locale tables found in the scope scanned")
    return {"schema_version": 1, "scope": "static_language_named_textassets_in_t001_resources_only",
            "resources_sha256": RESOURCE_SHA256, "t019_key_report_sha256": sha256(raw).hexdigest(),
            "afc_distinct_keys": len(keys), "scan": dict(census),
            "tables": sorted(matches, key=lambda row: (row["language"], int(row["path_id"])))}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--resources", type=Path, required=True)
    p.add_argument("--keys", type=Path, default=MEMBER)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    try:
        text = json.dumps(build(args.resources, args.keys), indent=2, sort_keys=True,
                          ensure_ascii=False) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != text:
                raise ValueError("AFC locale table report is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, EOFError) as exc:
        p.exit(1, f"T019: {exc}\n")


if __name__ == "__main__":
    main()
