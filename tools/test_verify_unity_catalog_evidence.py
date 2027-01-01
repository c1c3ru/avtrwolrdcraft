import json
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

import verify_unity_catalog_evidence as gate


# Explicit names from the seven [Test] methods in the checkout (not from the
# validator). Keep synthetic XML independent of the production allowlist.
CATALOG_CASES = (
    "NormalizeLowersCaseRemovesAccentsAndTreatsUnderscoreAsSpace",
    "MatchesNeedsEveryTermInAnyOrderIgnoringAccents",
    "ViewFiltersByQueryAndCategoryAndResetsThePage",
    "SearchAlsoMatchesTheCategoryAndTheId",
    "MoveWrapsAroundAndSetPageClamps",
    "TopCategoriesOrdersByCountThenName",
    "RealAvatarCatalogIsSearchableByCategoryAndTerm",
)


def xml(mode, statuses, catalog=True):
    counts = {key: statuses.count(value) for key, value in
              {"passed": "Passed", "failed": "Failed", "skipped": "Skipped", "inconclusive": "Inconclusive"}.items()}
    run = ET.Element("test-run", total=str(len(statuses)), result="Failed" if counts["failed"] else "Passed",
                     **{k: str(v) for k, v in counts.items()})
    asm = ET.SubElement(run, "test-suite", type="Assembly", name=gate.ASSEMBLIES[mode] + ".dll")
    prefix = gate.CATALOG if mode == "EditMode" and catalog else "Sample.Other"
    for i, status in enumerate(statuses):
        name = CATALOG_CASES[i] if prefix == gate.CATALOG and i < len(CATALOG_CASES) else f"Case{i}"
        ET.SubElement(asm, "test-case", fullname=f"{prefix}.{name}", result=status)
    return ET.tostring(run)


class VerifyUnityCatalogEvidence(unittest.TestCase):
    def test_accepts_both_modes_and_preserves_skip_count(self):
        edit = gate.parse(xml("EditMode", ["Passed"] * 7), "EditMode")
        play = gate.parse(xml("PlayMode", ["Passed", "Skipped"]), "PlayMode")
        self.assertEqual(edit["catalog_tests_passed"], 7)
        self.assertEqual(play["skipped"], 1)

    def test_partial_or_missing_catalog_run_is_rejected(self):
        for body in (xml("EditMode", ["Passed"]), xml("EditMode", ["Passed"] * 7, False),
                     xml("EditMode", ["Passed"] * 7 + ["Skipped"])):
            with self.subTest(body=body), self.assertRaisesRegex(ValueError, "CatalogSearchTests"):
                gate.parse(body, "EditMode")

    def test_same_count_with_substituted_catalog_case_is_rejected(self):
        report = xml("EditMode", ["Passed"] * 7)
        for name in CATALOG_CASES:
            with self.subTest(missing=name), self.assertRaisesRegex(ValueError, "CatalogSearchTests"):
                gate.parse(report.replace(name.encode(), b"UnrelatedOldTest"), "EditMode")

    def test_all_required_cases_survive_additional_passing_cases(self):
        summary = gate.parse(xml("EditMode", ["Passed"] * 8), "EditMode")
        self.assertEqual(summary["catalog_tests_passed"], 8)

    def test_required_catalog_names_agree_with_current_source(self):
        source = (Path(__file__).resolve().parents[1] /
                  "client/AvatarWorldClient/Assets/Tests/EditMode/CatalogSearchTests.cs")
        methods = re.findall(r"\[Test\]\s+public void (\w+)\(", source.read_text(encoding="utf-8"))
        self.assertCountEqual(methods, CATALOG_CASES)
        self.assertEqual({f"{gate.CATALOG}.{name}" for name in methods}, gate.REQUIRED_CATALOG_CASES)

    def test_wrong_mode_or_no_executed_tests_are_rejected(self):
        for body in (xml("EditMode", ["Passed"]), xml("PlayMode", []), xml("PlayMode", ["Skipped"])):
            with self.subTest(body=body), self.assertRaises(ValueError):
                gate.parse(body, "PlayMode")

    def test_failures_and_inconclusive_results_are_rejected(self):
        for status in ("Failed", "Inconclusive"):
            with self.subTest(status=status), self.assertRaises(ValueError):
                gate.parse(xml("PlayMode", ["Passed", status]), "PlayMode")

    def test_inconsistent_summary_or_non_nunit_is_rejected(self):
        for body in (xml("PlayMode", ["Passed"]).replace(b'passed="1"', b'passed="2"'),
                     b"<html>ok</html>", b"<test-run"):
            with self.subTest(body=body), self.assertRaises(ValueError):
                gate.parse(body, "PlayMode")

    def test_mixed_mode_reports_are_not_separate_evidence(self):
        run = ET.fromstring(xml("EditMode", ["Passed"] * 7))
        run.append(ET.fromstring(xml("PlayMode", ["Passed"])).find("test-suite"))
        run.set("total", "8")
        run.set("passed", "8")
        report = ET.tostring(run)
        # Merely changing formatting gives different hashes without independent runs.
        for mode, raw in (("EditMode", report), ("PlayMode", report + b"\n")):
            with self.subTest(mode=mode), self.assertRaisesRegex(ValueError, "opposite"):
                gate.parse(raw, mode)

    def test_nested_foreign_assembly_cannot_supply_catalog_cases(self):
        run = ET.fromstring(xml("EditMode", ["Passed"] * 7))
        asm = run.find("test-suite")
        foreign = ET.SubElement(asm, "test-suite", type="Assembly", name="Other.Tests.dll")
        for case in list(asm.findall("test-case")):
            asm.remove(case)
            foreign.append(case)
        with self.assertRaisesRegex(ValueError, "nested"):
            gate.parse(ET.tostring(run), "EditMode")

    def test_target_nested_in_foreign_assembly_is_rejected(self):
        run = ET.fromstring(xml("PlayMode", ["Passed"]))
        target = run.find("test-suite")
        run.remove(target)
        foreign = ET.SubElement(run, "test-suite", type="Assembly", name="Other.Tests.dll")
        foreign.append(target)
        with self.assertRaisesRegex(ValueError, "nested"):
            gate.parse(ET.tostring(run), "PlayMode")

    def test_duplicate_target_assembly_is_rejected(self):
        run = ET.fromstring(xml("PlayMode", ["Passed"]))
        run.append(ET.fromstring(xml("PlayMode", ["Passed"])).find("test-suite"))
        run.set("total", "2")
        run.set("passed", "2")
        with self.assertRaisesRegex(ValueError, "duplicate"):
            gate.parse(ET.tostring(run), "PlayMode")

    def test_separate_unrelated_assembly_keeps_existing_skip_policy(self):
        run = ET.fromstring(xml("PlayMode", ["Passed"]))
        other = ET.SubElement(run, "test-suite", type="Assembly", name="Other.Tests.dll")
        ET.SubElement(other, "test-case", fullname="Other.Tests.Case", result="Skipped")
        run.set("total", "2")
        run.set("skipped", "1")
        self.assertEqual(gate.parse(ET.tostring(run), "PlayMode")["skipped"], 1)

    def test_cli_hashes_both_reports_and_refuses_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            edit, play = (Path(tmp) / filename for filename in ("edit.xml", "play.xml"))
            edit.write_bytes(xml("EditMode", ["Passed"] * 7))
            play.write_bytes(xml("PlayMode", ["Passed"]))
            argv = [sys.executable, str(Path(gate.__file__)), "--edit-mode", str(edit),
                    "--play-mode", str(play), "--source-commit", "a" * 40]
            passed = subprocess.run(argv, capture_output=True, text=True, check=True)
            result = json.loads(passed.stdout)
            self.assertEqual(result["source_commit"], "a" * 40)
            self.assertEqual(len(result["EditMode"]["sha256"]), 64)
            play.unlink()
            self.assertNotEqual(subprocess.run(argv, capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main()
