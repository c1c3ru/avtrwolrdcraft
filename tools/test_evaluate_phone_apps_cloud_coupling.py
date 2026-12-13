import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import evaluate_phone_apps_cloud_coupling as epa


class CloudTypeReferences(unittest.TestCase):
    def test_finds_every_distinct_awacloud_type(self):
        text = "AWACloudWorthResponse a; void M(AWACloudClaimResponse b) {} AWACloudWorthResponse c;"
        self.assertEqual(epa.cloud_type_references(text), ["AWACloudClaimResponse", "AWACloudWorthResponse"])

    def test_does_not_match_unrelated_cloud_words(self):
        text = "public class CloudSaveWidget { public Cloudy field; }"
        self.assertEqual(epa.cloud_type_references(text), [])


class CloudNamedMethods(unittest.TestCase):
    def test_finds_method_with_cloud_in_its_own_name(self):
        text = "private bool AssertCloudOperation() { }\npublic void ClaimAchievements() { }"
        self.assertEqual(epa.cloud_named_methods(text), ["AssertCloudOperation"])


class ScanGroup(unittest.TestCase):
    def test_vehicle_app_files_have_zero_cloud_references(self):
        result = epa.scan_group(epa.VEHICLE_APP_FILES)
        self.assertEqual(result["files_scanned"], 10)
        self.assertEqual(result["files_with_cloud_reference"], 0)
        self.assertEqual(result["detail"], {})

    def test_achievements_app_display_files_have_zero_cloud_references(self):
        result = epa.scan_group(epa.ACHIEVEMENTS_APP_FILES)
        self.assertEqual(result["files_scanned"], 12)
        self.assertEqual(result["files_with_cloud_reference"], 0)
        self.assertEqual(result["detail"], {})

    def test_achievements_cloud_service_files_are_fully_cloud_coupled(self):
        result = epa.scan_group(epa.ACHIEVEMENTS_CLOUD_SERVICE_FILES)
        self.assertEqual(result["files_scanned"], 5)
        self.assertEqual(result["files_with_cloud_reference"], 5)
        self.assertIn("PWC/Achievements/AWAManager.cs", result["detail"])
        self.assertIn("AssertCloudOperation", result["detail"]["PWC/Achievements/AWAManager.cs"]["cloud_named_methods"])


class RealReport(unittest.TestCase):
    """Pin against the real build(): the isolation between display/data and the cloud claim
    service must hold, and it must be AWAManager (not the UI/data classes) carrying the coupling."""

    def test_build_matches_the_isolation_found_by_static_analysis(self):
        report = epa.build()
        self.assertEqual(report["vehicle_app"]["files_with_cloud_reference"], 0)
        self.assertEqual(report["achievements_app"]["files_with_cloud_reference"], 0)
        self.assertEqual(report["achievements_cloud_service"]["files_with_cloud_reference"], 5)


if __name__ == "__main__":
    unittest.main()
