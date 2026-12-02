import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import classify_missing_items as cmi

LEVEL_ITEMS = [
    {"goId": 1, "go": "Fork_Z2B5L1 (1)"},
    {"goId": 2, "go": "Fork_Z2B5L1 (2)"},
    {"goId": 3, "go": "Torch_Z2B5L1"},
    {"goId": 4, "go": "Mop_Z2B5L1"},
]


class IsNumberedDuplicate(unittest.TestCase):
    def test_detects_trailing_parenthesized_number(self):
        self.assertTrue(cmi.is_numbered_duplicate("Fork_Z2B5L1 (3)"))

    def test_plain_name_is_not_a_duplicate(self):
        self.assertFalse(cmi.is_numbered_duplicate("Torch_Z2B5L1"))

    def test_number_not_at_the_end_does_not_count(self):
        self.assertFalse(cmi.is_numbered_duplicate("Office_Build_T1S3 (1)_Lobby"))


class ClassifyMissingForLevel(unittest.TestCase):
    def test_splits_numbered_from_single(self):
        result = cmi.classify_missing_for_level([1, 2, 3], LEVEL_ITEMS)
        self.assertEqual(result["numbered_duplicate"], [1, 2])
        self.assertEqual(result["single"], [3])

    def test_unmatched_id_is_reported_not_dropped(self):
        result = cmi.classify_missing_for_level([999], LEVEL_ITEMS)
        self.assertEqual(result["unknown_id"], [999])

    def test_empty_missing_list_returns_empty_groups(self):
        result = cmi.classify_missing_for_level([], LEVEL_ITEMS)
        self.assertEqual(result, {"numbered_duplicate": [], "single": [], "unknown_id": []})


if __name__ == "__main__":
    unittest.main()
