#!/usr/bin/env python3
"""Index T019 evidence without asserting APK provenance or runtime semantics."""
import argparse
import hashlib
import json
from pathlib import Path

from compare_speech_and_framework_languages import compare

REPORT = Path("reports/recon/t019_data_inventory.json")
BASELINE = Path("reports/recon/baseline.json")
CONTRACTS = {
    "remote_config": ("remote_config_contract", "remote_payload_declaration",
                      "Runtime cloud values, local defaults and fallback order are unknown."),
    "world_maker": ("world_maker_data_contract", "local_playerprefs_declaration",
                    "Prefixes are declared; exact serialization, migrations and runtime writes are unverified."),
    "persistent_data": ("persistent_data_schema", "persistent_schema_declaration",
                        "Declared payloads do not establish bytes, versioning, migrations or default values."),
    "json_converters": ("json_converter_contract", "format_adapter_declaration",
                        "Converter declarations do not establish a save store or read/write behavior."),
}
LOCALE = Path("out/recon/localization")
SPEECH = Path("out/recon/avatar_speech/character.json")


def read_evidence(root, path):
    raw = (root / path).read_bytes()
    return json.loads(raw), {"path": path.as_posix(), "sha256": hashlib.sha256(raw).hexdigest()}


def validate_counts(domain, artifact):
    types = artifact["types"]
    expected = {"types": len(types)}
    if domain == "persistent_data":
        payloads = [row for row in types if row["name"].endswith("PD")
                    and row["kind"] in ("class", "struct")]
        expected.update(payload_pd_types=len(payloads),
                        interfaces=sum(row["kind"] == "interface" for row in types),
                        enums=sum(row["kind"] == "enum" for row in types),
                        payload_fields=sum(len(row["fields"]) for row in payloads))
    else:
        expected["fields"] = sum(len(row["fields"]) for row in types)
        if domain == "world_maker":
            expected.update(enum_values=sum(len(row.get("values", [])) for row in types),
                            save_keys=len(artifact["save_keys"]))
    for key, value in expected.items():
        declared = artifact["counts"].get(key)
        if type(declared) is not int or declared != value:
            label = "declared type count" if key == "types" else f"declared {key} count"
            raise ValueError(f"{domain}: {label} does not match the artifact")
    if artifact["counts"].keys() != expected.keys():
        raise ValueError(f"{domain}: unexpected count fields")


def inventory(root):
    baseline, source = read_evidence(root, BASELINE)
    base = [apk for apk in baseline["apks"] if not apk["package"].get("split")]
    if len(base) != 1:
        raise ValueError("T001 must identify exactly one base APK")
    apk = base[0]
    identity = {
        "source": source,
        "package": apk["package"]["name"],
        "version_name": apk["package"]["versionName"],
        "version_code": apk["package"]["versionCode"],
        "sha256": apk["sha256"],
        "scope": "Recorded T001 baseline identity only; not automatically attributed to T019 extracts.",
    }

    domains = {}
    for domain, (name, kind, unknown) in CONTRACTS.items():
        artifact, source = read_evidence(root, Path("reports/recon") / (name + ".json"))
        validate_counts(domain, artifact)
        domains[domain] = {
            "source": source, "kind": kind, "schema_version": artifact["schema_version"],
            "source_apk_version": None, "scope": artifact["scope"],
            "counts_in_artifact": artifact["counts"], "unknown": unknown,
        }
        if domain == "remote_config":
            domains[domain]["remote_sourced_types"] = artifact["remote_sourced_types"]
        if domain == "world_maker":
            domains[domain]["declared_playerprefs_prefixes"] = [row["value"] for row in artifact["save_keys"]]

    core, core_source = read_evidence(root, LOCALE / "core_text_en.json")
    countries, country_source = read_evidence(root, LOCALE / "country_supported_languages.json")
    comparison, compare_source = read_evidence(root, LOCALE / "speech_vs_framework_languages.json")
    speech_artifact, speech_source = read_evidence(root, SPEECH)
    if comparison != compare(speech_artifact["availableLanguages"], countries):
        raise ValueError("localization: comparison does not match speech and framework sources")
    speech = set(comparison["speech_languages"])
    covered = set(comparison["covered_by_framework"])
    uncovered = set(comparison["uncovered_by_framework"])
    if covered & uncovered or covered | uncovered != speech:
        raise ValueError("localization: inconsistent speech/framework partition")
    domains["localization"] = {
        "sources": [core_source, country_source, compare_source, speech_source],
        "kind": "extracted_framework_data_and_static_comparison",
        "source_apk_version": None,
        "english_framework_entries": len(core["items"]),
        "country_rows": len(countries),
        "declared_framework_language_keys": len({
            lang["languageKey"] for row in countries for lang in row["languages"]
        }),
        "speech_codes_compared": sorted(speech),
        "speech_codes_with_framework_counterpart_in_comparison": sorted(covered),
        "speech_codes_without_framework_counterpart_in_comparison": sorted(uncovered),
        "unknown": "Declared framework counterparts do not prove real UI translations are available; the game text catalog is unverified.",
    }
    return {
        "schema_version": 1,
        "issue": 97,
        "task": "T019",
        "baseline_identity": identity,
        "domains": domains,
        "limits": [
            "Each count is scoped to its artifact. Do not sum overlapping types, fields or language tables.",
            "A report hash pins the repository evidence, not an APK identity or a transfer from a server.",
            "No runtime or Android validation; no implementation or queue completion inferred.",
            "T013–T018 physical assets, bundles, navigation and catalog gaps are outside this T019 report.",
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--check", action="store_true", help="Fail if the committed report is missing or stale.")
    args = parser.parse_args(argv)
    try:
        result = json.dumps(inventory(args.root), indent=2, ensure_ascii=False) + "\n"
        report = args.root / REPORT
        if args.check:
            if report.read_text(encoding="utf-8") != result:
                parser.exit(1, f"stale report: {REPORT}\n")
        else:
            report.write_text(result, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, f"T019 inventory not produced: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
