import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import audit_interior_catalog_completeness as aicc


class ParseCatalog(unittest.TestCase):
    def test_parses_key_building_and_level(self):
        text = '{ 7, "cabin" }, // Cabin -> level15\n'
        self.assertEqual(aicc.parse_catalog(text), [("cabin", "Cabin", "level15")])

    def test_raises_when_no_rows_match(self):
        with self.assertRaises(ValueError):
            aicc.parse_catalog("no catalog lines here")


class Audit(unittest.TestCase):
    def test_complete_interior_has_no_gaps(self):
        report = aicc.audit([("cabin", "Cabin", "level15")])
        self.assertEqual(report["incomplete"], [])
        self.assertEqual(report["complete"], 1)


class RealCatalogData(unittest.TestCase):
    """Pins the audit against the real committed InteriorCatalog.cs and Resources/Interiors tree."""

    def test_only_office_build_t1s3_1_is_missing_its_npcs_file(self):
        rows = aicc.parse_catalog(aicc.CATALOG.read_text())
        self.assertEqual(len(rows), 58)
        report = aicc.audit(rows)

        self.assertEqual(report["total_interiors"], 58)
        self.assertEqual(report["complete"], 57)
        self.assertEqual(len(report["incomplete"]), 1)
        gap = report["incomplete"][0]
        self.assertEqual(gap["key"], "office_build_t1s3_1")
        self.assertEqual(gap["level"], "level59")
        self.assertEqual(gap["missing_files"], ["office_build_t1s3_1_npcs.json"])

    def test_office_build_t1s3_1_does_have_its_other_four_files(self):
        base = aicc.INTERIORS / "office_build_t1s3_1"
        for suffix in ("", "_items", "_ca", "_music"):
            with self.subTest(suffix=suffix):
                self.assertTrue((base / f"office_build_t1s3_1{suffix}.json").exists())

    def test_output_file_matches_a_fresh_run(self):
        saved = json.loads((aicc.ROOT / "out/recon/interior_catalog_completeness.json").read_text())
        fresh = aicc.audit(aicc.parse_catalog(aicc.CATALOG.read_text()))
        self.assertEqual(saved, fresh)


if __name__ == "__main__":
    unittest.main()
