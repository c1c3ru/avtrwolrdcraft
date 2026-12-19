#!/usr/bin/env python3
"""Link AFC keys not in the locale candidates to text stored on the same GameObject."""
import argparse
from collections import Counter, defaultdict
import gzip
from hashlib import sha256
import json
from pathlib import Path
import struct

import UnityPy
from UnityPy.enums import ClassIDType

from reconcile_afc_locale_tables import RESOURCE_SHA256, RESOURCE_SIZE
from reconcile_apk_members import digest

LOCALES = Path("reports/recon/t019_afc_locale_tables.json")
DUMPS = (
    ("AFCLocalizedText", "UnityEngine.UI.Text", "m_Text"),
    ("AFCLocalizedTextMeshPro", "TMPro.TextMeshProUGUI", "m_text"),
)
SOURCE = "resources.assets"


def game_object(row):
    pointer = row.get("m_GameObject")
    if (isinstance(pointer, dict) and pointer.get("m_FileID") == 0
            and type(pointer.get("m_PathID")) is int and pointer["m_PathID"] != 0):
        return row["_file"], pointer["m_PathID"]
    return None


def join(afc_rows, text_rows, field, keys):
    by_owner = defaultdict(list)
    for row in text_rows:
        owner = game_object(row)
        if owner is not None:
            by_owner[owner].append(row)
    for row in afc_rows:
        key = row.get("_key")
        if key not in keys:
            continue
        owner = game_object(row)
        if owner is None or owner[0] != SOURCE:
            raise ValueError("AFC owner outside the verified local resources scope")
        matches = by_owner.get(owner, [])
        if len(matches) != 1:
            raise ValueError(f"expected one text component on GameObject {owner[1]}")
        text = matches[0].get(field)
        if not isinstance(text, str) or not text.strip():
            raise ValueError(f"missing nonblank serialized text on GameObject {owner[1]}")
        yield key, owner[1], row["_path_id"], matches[0]["_path_id"], text


def string_field(value):
    raw = value.encode("utf-8", "surrogateescape")
    return struct.pack("<i", len(raw)) + raw


def raw_check(objects, owner, path_id, value):
    obj = objects.get(path_id)
    if obj is None or obj.type != ClassIDType.MonoBehaviour:
        raise ValueError(f"missing serialized MonoBehaviour {path_id}")
    data = obj.get_raw_data()
    if not data.startswith(struct.pack("<iq", 0, owner)) or string_field(value) not in data:
        raise ValueError(f"owner or length-prefixed field differs from dump: {path_id}")


def dump(root, name, checksums):
    path = Path("out/mb") / (name + ".jsonl.gz")
    raw = (root / path).read_bytes()
    checksums[str(path)] = sha256(raw).hexdigest()
    return (json.loads(line) for line in gzip.decompress(raw).splitlines() if line.strip())


def build(root, resources):
    raw_report = (root / LOCALES).read_bytes()
    locale = json.loads(raw_report)
    if locale["resources_sha256"] != RESOURCE_SHA256 or not locale["tables"]:
        raise ValueError("locale report provenance differs")
    keys = set(locale["tables"][0]["afc_keys_not_in_this_table"])
    if not keys or any(set(t["afc_keys_not_in_this_table"]) != keys for t in locale["tables"]):
        raise ValueError("locale tables do not agree on the missing key set")
    with resources.open("rb") as source:
        if source.seek(0, 2) != RESOURCE_SIZE:
            raise ValueError("resources.assets size differs from T017")
        source.seek(0)
        if digest(source)[1] != RESOURCE_SHA256:
            raise ValueError("resources.assets hash differs from T017")
    env = UnityPy.load(str(resources))
    if len(env.files) != 1:
        raise ValueError("expected one serialized asset file")
    parsed, = env.files.values()
    checksums, records = {}, []
    seen = set()
    for afc, text_type, field in DUMPS:
        afc_rows = dump(root, "PazuCore.PazuCoreAddressables.AFC." + afc, checksums)
        text_rows = dump(root, text_type, checksums)
        for key, owner, afc_id, text_id, value in join(afc_rows, text_rows, field, keys):
            if afc_id in seen:
                raise ValueError("duplicate AFC instance")
            seen.add(afc_id)
            raw_check(parsed.objects, owner, afc_id, key)
            raw_check(parsed.objects, owner, text_id, value)
            records.append({"key": key, "game_object": str(owner), "afc_path_id": str(afc_id),
                            "text_path_id": str(text_id), "text_type": text_type,
                            "serialized_text_sha256": sha256(value.encode("utf-8", "surrogateescape")).hexdigest()})
    if {r["key"] for r in records} != keys:
        raise ValueError("not all missing keys have a checked serialized text counterpart")
    examples = {}
    for record in records:
        examples.setdefault(record["key"], record)
    return {"schema_version": 1, "scope": "static_same_gameobject_serialized_afc_text",
            "source": SOURCE, "resources_sha256": RESOURCE_SHA256, "locale_report_sha256": sha256(raw_report).hexdigest(),
            "dump_sha256": checksums, "keys": len(keys), "references": len(records),
            "by_text_type": dict(Counter(r["text_type"] for r in records)),
            "by_key": dict(Counter(r["key"] for r in records)), "example_by_key": examples,
            "links_sha256": sha256(json.dumps(records, sort_keys=True, separators=(",", ":")).encode()).hexdigest()}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--resources", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    try:
        text = json.dumps(build(args.root, args.resources), indent=2, sort_keys=True,
                          ensure_ascii=False) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != text:
                raise ValueError("AFC serialized text report is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, EOFError) as exc:
        p.exit(1, f"T019: {exc}\n")


if __name__ == "__main__":
    main()
