#!/usr/bin/env python3
"""Compare the bundled AFC pt/en entries without exporting their text values."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

import UnityPy
from UnityPy.enums import ClassIDType

from reconcile_afc_locale_tables import RESOURCE_SHA256, RESOURCE_SIZE, locale_table
from reconcile_apk_members import digest

LOCALE_REPORT = Path("reports/recon/t019_afc_locale_tables.json")
KEY_REPORT = Path("reports/recon/t019_localization_key_refs.json")
TOKENS = re.compile(
    r"\{\{|\}\}|%%"
    r"|\{(?:\d+|[A-Za-z_][A-Za-z0-9_.]*)(?:,-?\d+)?(?::[^{}\r\n]+)?\}"
    r"|%(?:[1-9][0-9]*\$)?[-+#0']*\d*(?:\.\d+)?[diouxXfFeEgGaAcsp]"
)
INDEXED_PRINTF = re.compile(r"^%[1-9][0-9]*\$")
RICH_TAGS = re.compile(r"</?[A-Za-z][^<>\r\n]*>|<#[0-9A-Fa-f]{3,8}>")


def markers(value):
    reorderable = Counter()
    ordered = []
    for match in TOKENS.finditer(value):
        token = match.group()
        if token in {"{{", "}}", "%%"}:
            continue
        if token.startswith("{") or INDEXED_PRINTF.match(token):
            reorderable[token] += 1
        else:
            ordered.append(token)
    return {"named_or_indexed": dict(reorderable), "implicit_printf_order": ordered}


def comparison(en, pt, wanted):
    present = wanted & en.keys() & pt.keys()
    comparable = {k for k in present if en[k].strip() and pt[k].strip()}
    keys_with_markers, differences, tag_keys, tag_differences = [], {}, [], {}
    for key in sorted(comparable):
        en_tokens, pt_tokens = markers(en[key]), markers(pt[key])
        if any(en_tokens.values()) or any(pt_tokens.values()):
            keys_with_markers.append(key)
        if en_tokens != pt_tokens:
            differences[key] = {"en": en_tokens, "pt": pt_tokens}
        en_tags, pt_tags = RICH_TAGS.findall(en[key]), RICH_TAGS.findall(pt[key])
        if en_tags or pt_tags:
            tag_keys.append(key)
        if en_tags != pt_tags:
            tag_differences[key] = {"en": en_tags, "pt": pt_tags}
    return {
        "compared_nonblank_keys": len(comparable),
        "missing_en_keys": sorted(wanted - en.keys()),
        "missing_pt_keys": sorted(wanted - pt.keys()),
        "blank_en_keys": sorted(k for k in wanted & en.keys() if not en[k].strip()),
        "blank_pt_keys": sorted(k for k in wanted & pt.keys() if not pt[k].strip()),
        "identical_text_keys": sorted(k for k in comparable if en[k] == pt[k]),
        "marker_keys": keys_with_markers, "marker_differences": differences,
        "rich_tag_keys": tag_keys, "rich_tag_differences": tag_differences,
    }


def read_tables(parsed, reports, wanted):
    result, provenance = {}, {}
    for language in ("en", "pt"):
        selected, = (row for row in reports if row["language"] == language)
        reader = parsed.objects[int(selected["path_id"])]
        if reader.type != ClassIDType.TextAsset:
            raise ValueError(f"expected a TextAsset for {language}")
        asset = reader.read()
        payload = asset.m_Script if isinstance(asset.m_Script, bytes) else asset.m_Script.encode(
            "utf-8", "surrogateescape")
        hashed = sha256(payload).hexdigest()
        strings = locale_table(asset.m_Name, payload)
        if (strings is None or asset.m_Name != language or hashed != selected["table_sha256"]
                or len(strings) != selected["table_keys"]
                or set(selected["afc_keys_not_in_this_table"]) != wanted - strings.keys()):
            raise ValueError(f"locale evidence differs for {language}")
        result[language] = strings
        provenance[language] = {"path_id": selected["path_id"], "table_sha256": hashed}
    return result, provenance


def build(root, resources):
    raw = (root / LOCALE_REPORT).read_bytes()
    keys_data = (root / KEY_REPORT).read_bytes()
    reference, key_report = json.loads(raw), json.loads(keys_data)
    keys = set().union(*(x["key_references"] for name, x in key_report["components"].items()
                         if name.startswith("afc_")))
    if (reference["resources_sha256"] != RESOURCE_SHA256
            or reference["t019_key_report_sha256"] != sha256(keys_data).hexdigest()
            or len(keys) != reference["afc_distinct_keys"] or not keys):
        raise ValueError("T019 input provenance differs")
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
    tables, provenance = read_tables(parsed, reference["tables"], keys)
    return {"schema_version": 1, "scope": "static_afc_pt_en_exact_equality_and_format_markers",
            "resources_sha256": RESOURCE_SHA256, "locale_report_sha256": sha256(raw).hexdigest(),
            "locales": provenance, "afc_distinct_keys": len(keys),
            **comparison(tables["en"], tables["pt"], keys)}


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
                raise ValueError("pt/en comparison is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, EOFError) as exc:
        p.exit(1, f"T019: {exc}\n")


if __name__ == "__main__":
    main()
