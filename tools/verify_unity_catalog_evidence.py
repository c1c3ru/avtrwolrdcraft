#!/usr/bin/env python3
"""Check NUnit XML from Unity EditMode and PlayMode for the Android catalog smoke gate."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import xml.etree.ElementTree as ET


ASSEMBLIES = {"EditMode": "AvatarWorld.Core.Tests", "PlayMode": "AvatarWorld.PlayModeTests"}
CATALOG = "AvatarWorld.Core.Tests.CatalogSearchTests"
# Required cases from Assets/Tests/EditMode/CatalogSearchTests.cs at this
# revision. A count alone can accept an old or substituted set of tests.
REQUIRED_CATALOG_CASES = frozenset(f"{CATALOG}.{name}" for name in (
    "NormalizeLowersCaseRemovesAccentsAndTreatsUnderscoreAsSpace",
    "MatchesNeedsEveryTermInAnyOrderIgnoringAccents",
    "ViewFiltersByQueryAndCategoryAndResetsThePage",
    "SearchAlsoMatchesTheCategoryAndTheId",
    "MoveWrapsAroundAndSetPageClamps",
    "TopCategoriesOrdersByCountThenName",
    "RealAvatarCatalogIsSearchableByCategoryAndTerm",
))
MIN_CATALOG_CASES = len(REQUIRED_CATALOG_CASES)
MAX_XML_BYTES = 32 * 1024 * 1024
RESULTS = {"Passed": "passed", "Failed": "failed", "Skipped": "skipped", "Inconclusive": "inconclusive"}


def parse(raw, mode):
    """Check reported counts against cases, and mode against the project's assembly."""
    try:
        xml = raw.decode("utf-8-sig")
        if "<!DOCTYPE" in xml:
            raise ValueError("DOCTYPE is not allowed")
        run = ET.fromstring(xml)
    except (ET.ParseError, UnicodeError) as exc:
        raise ValueError(f"invalid NUnit XML: {exc}") from exc
    if run.tag != "test-run" or run.get("result") != "Passed":
        raise ValueError("expected a passing NUnit test-run from Unity")

    cases = tuple(run.iter("test-case"))
    results = Counter(case.get("result") for case in cases)
    counts = {label: results[status] for status, label in RESULTS.items()}
    declared = {"total": len(cases), **counts}
    if results.keys() - RESULTS.keys() or any(run.get(k) != str(v) for k, v in declared.items()):
        raise ValueError("test counts differ from the reported cases")
    if counts["passed"] == 0 or counts["failed"] or counts["inconclusive"]:
        raise ValueError("no tests passed, or failed/inconclusive tests were reported")

    matching = []
    matched_assemblies = 0
    opposite = {name for key, name in ASSEMBLIES.items() if key != mode}
    for suite in run.iter("test-suite"):
        if suite.get("type") != "Assembly":
            continue
        if any(child is not suite and child.get("type") == "Assembly" for child in suite.iter("test-suite")):
            raise ValueError("nested assembly inside another assembly")
        name = PurePosixPath(suite.get("name", "").replace("\\", "/")).name.removesuffix(".dll")
        if name in opposite:
            raise ValueError(f"XML contains the opposite project assembly for {mode}")
        if name != ASSEMBLIES[mode]:
            continue
        matched_assemblies += 1
        if matched_assemblies > 1:
            raise ValueError(f"duplicate project assembly for {mode}")
        modes = {p.get("value") for p in suite.findall("properties/property") if p.get("name") == "platform"}
        if modes.intersection(ASSEMBLIES) - {mode}:
            raise ValueError(f"XML records the wrong test platform for {mode}")
        matching.extend(suite.iter("test-case"))
    if not any(case.get("result") == "Passed" for case in matching):
        raise ValueError(f"no passing {mode} tests in {ASSEMBLIES[mode]}")

    summary = {**declared, "sha256": hashlib.sha256(raw).hexdigest()}
    if mode == "EditMode":
        catalog = [case for case in matching if case.get("fullname", "").startswith(CATALOG + ".")]
        names = {case.get("fullname") for case in catalog}
        if len(names) < MIN_CATALOG_CASES or len(names) != len(catalog) or any(
            case.get("result") != "Passed" for case in catalog
        ):
            raise ValueError(f"need at least {MIN_CATALOG_CASES} distinct passing CatalogSearchTests and no skipped ones")
        missing = REQUIRED_CATALOG_CASES - names
        if missing:
            raise ValueError("missing required CatalogSearchTests: " + ", ".join(sorted(missing)))
        summary["catalog_tests_passed"] = len(catalog)
    return summary


def read_report(path, mode):
    with path.open("rb") as stream:
        raw = stream.read(MAX_XML_BYTES + 1)
    if len(raw) > MAX_XML_BYTES:
        raise ValueError(f"{mode} XML is larger than {MAX_XML_BYTES} bytes")
    try:
        return parse(raw, mode)
    except ValueError as exc:
        raise ValueError(f"{mode}: {exc}") from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--edit-mode", type=Path, required=True)
    parser.add_argument("--play-mode", type=Path, required=True)
    parser.add_argument("--source-commit", required=True, help="SHA from the fresh test checkout")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-f0-9]{40}", args.source_commit):
        parser.error("--source-commit must be a full Git SHA")
    try:
        edit = read_report(args.edit_mode, "EditMode")
        play = read_report(args.play_mode, "PlayMode")
        if edit["sha256"] == play["sha256"]:
            raise ValueError("EditMode and PlayMode must have separate results")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    print(json.dumps({
        "source_commit": args.source_commit,
        "EditMode": edit,
        "PlayMode": play,
        "scope": "unity_xml_only",
    }, indent=2))


if __name__ == "__main__":
    main()
