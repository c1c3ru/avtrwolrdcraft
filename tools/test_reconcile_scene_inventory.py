import json
import unittest
from pathlib import Path

from reconcile_scene_inventory import OUTPUT, ROOT, audit, join_levels, index_unique


class SceneInventoryTest(unittest.TestCase):
    def test_unique_exact_name_does_not_use_enum_number(self):
        paths = {4: "Town/Level_Test_L35.unity", 35: "Scenes/Home.unity"}
        self.assertEqual(join_levels(paths, [{"level": 99, "level_name": "Test_L35"}], {})[99],
                         {"status": "exact_path_name", "candidate_indices": [4]})

    def test_multiple_names_are_not_assigned(self):
        paths = {4: "TownA/Level_Test.unity", 7: "TownB/Level_Test.unity"}
        self.assertEqual(join_levels(paths, [{"level": 4, "level_name": "Test"}], {})[4],
                         {"status": "ambiguous_path_name", "candidate_indices": [4, 7]})

    def test_missing_name_is_neither_inferred_nor_external(self):
        paths = {4: "Town/Level_Test_02.unity"}
        self.assertEqual(join_levels(paths, [{"level": 4, "level_name": "Test_01"}], {})[4],
                         {"status": "no_exact_path_name", "candidate_indices": []})

    def test_contract_conflict_is_not_counted_as_new_scene(self):
        self.assertEqual(join_levels({4: "Town/Level_Test.unity"}, [{"level": 9, "level_name": "Test"}], {4: 8})[9],
                         {"status": "catalog_conflict", "candidate_indices": [4]})

    def test_invalid_or_duplicate_keys_fail(self):
        for rows in ([{"id": 5}, {"id": 5}], [{"id": True}], [{"id": -1}]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                index_unique(rows, "id")

    def test_repo_snapshot(self):
        report = audit(ROOT)
        self.assertEqual(report, json.loads((ROOT / OUTPUT).read_text()))
        s = report["summary"]
        self.assertEqual((s["build_indices"], s["with_contract"], s["without_contract"]), (254, 58, 196))
        self.assertEqual(s["uncovered_level_type_joins"], {"exact_path_name": 164, "no_exact_path_name": 7})
        self.assertEqual(s["no_exact_level_type_on_uncontracted_index"], 32)
        rows = {r["build_index"]: r for r in report["scenes"]}
        self.assertEqual(rows[15]["catalog"], {"key": "cabin", "level_type": 7})
        self.assertEqual(rows[59]["catalog"], {"key": "office_build_t1s3_1", "level_type": 61})
        self.assertFalse(rows[0]["payload_candidate_present"])
        self.assertEqual(len(report["buildings_without_scene"]), 6)


if __name__ == "__main__":
    unittest.main()
