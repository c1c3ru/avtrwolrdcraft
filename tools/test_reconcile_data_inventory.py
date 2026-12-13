import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

import reconcile_data_inventory as subject


ROOT = Path(__file__).resolve().parents[1]


class DataInventoryTests(unittest.TestCase):
    def test_versioned_evidence_is_not_attributed_to_t001(self):
        result = subject.inventory(ROOT)
        self.assertEqual(result["baseline_identity"]["version_name"], "1.227")
        self.assertTrue(all(row["source_apk_version"] is None for row in result["domains"].values()))
        self.assertTrue(all(row.get("unknown") for row in result["domains"].values()))

    def test_separates_declared_local_keys_from_remote_payloads(self):
        domains = subject.inventory(ROOT)["domains"]
        self.assertIn("WorldMakerHouseData_", domains["world_maker"]["declared_playerprefs_prefixes"])
        self.assertEqual(domains["remote_config"]["kind"], "remote_payload_declaration")
        self.assertIn("ConfigData", domains["remote_config"]["remote_sourced_types"])
        self.assertEqual(domains["json_converters"]["kind"], "format_adapter_declaration")

    def test_localization_denominators_and_uncovered_speech(self):
        loc = subject.inventory(ROOT)["domains"]["localization"]
        self.assertEqual((loc["english_framework_entries"], loc["country_rows"],
                          loc["declared_framework_language_keys"]), (48, 26, 19))
        self.assertEqual(loc["speech_codes_without_framework_counterpart_in_comparison"], ["id"])

    def test_refuses_inconsistent_source_denominator(self):
        read = subject.read_evidence

        def inconsistent(root, path):
            document, provenance = read(root, path)
            if path.name == "persistent_data_schema.json":
                document["counts"]["types"] += 1
            return document, provenance

        with patch.object(subject, "read_evidence", side_effect=inconsistent):
            with self.assertRaisesRegex(ValueError, "declared type count"):
                subject.inventory(ROOT)

    def test_published_report_matches_cli(self):
        command = [sys.executable, str(ROOT / "tools/reconcile_data_inventory.py"), "--check"]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads((ROOT / subject.REPORT).read_bytes())
        self.assertEqual(report, subject.inventory(ROOT))
        self.assertEqual(len(report["domains"]["world_maker"]["source"]["sha256"]), 64)


if __name__ == "__main__":
    unittest.main()
