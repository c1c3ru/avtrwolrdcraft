import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import prioritize_uncovered_scenes as pus


class Prioritize(unittest.TestCase):
    def setUp(self):
        self.all_levels = {1: "Mall_F2_L2", 2: "Hatshop_L3", 3: "Showroom_L9", 4: "MetroStation_L7"}
        self.classification = {
            "extra_floor_of_covered_building": [
                {"base": "Mall", "covered": [0], "uncovered": [1],
                 "uncovered_avatars": {"with_avatars": [{"level": 1, "avatars": 2}],
                                        "zero_avatars": [], "no_avatar_map": []}},
            ],
            "new_groups_by_category": {
                "predio_generico": [
                    {"base": "Hatshop", "uncovered": [2],
                     "uncovered_avatars": {"with_avatars": [], "zero_avatars": [2], "no_avatar_map": []}},
                ],
                "inventario_showroom": [
                    {"base": "Showroom", "uncovered": [3],
                     "uncovered_avatars": {"with_avatars": [{"level": 3, "avatars": 1, "roles": ["Showroom_L9_HostCallerConfig"]}],
                                            "zero_avatars": [], "no_avatar_map": []}},
                ],
                "transporte": [
                    {"base": "MetroStation", "uncovered": [4],
                     "uncovered_avatars": {"with_avatars": [], "zero_avatars": [], "no_avatar_map": [4]}},
                ],
            },
        }

    def test_real_avatar_outranks_extra_floor_infra_reuse(self):
        rows = pus.prioritize(self.classification, self.all_levels)
        tiers_by_level = {row["level"]: row["tier"] for row in rows}
        # Both "with_avatars" tiers (level 1: extra_floor, level 3: new_building) outrank any
        # "zero_avatars" (level 2) or "no_avatar_map" (level 4) row, regardless of building status.
        self.assertLess(tiers_by_level[1], tiers_by_level[2])  # extra_floor+avatar < new_building+zero_avatars
        self.assertLess(tiers_by_level[3], tiers_by_level[2])  # new_building+avatar < new_building+zero_avatars
        self.assertLess(tiers_by_level[2], tiers_by_level[4])  # new_building+zero_avatars < new_building+no_avatar_map

    def test_rows_carry_level_name_category_and_avatar_evidence(self):
        rows = pus.prioritize(self.classification, self.all_levels)
        by_level = {row["level"]: row for row in rows}
        self.assertEqual(by_level[1]["level_name"], "Mall_F2_L2")
        self.assertEqual(by_level[1]["avatars"], 2)
        self.assertEqual(by_level[3]["roles"], ["Showroom_L9_HostCallerConfig"])
        self.assertNotIn("roles", by_level[2])
        self.assertNotIn("avatars", by_level[4])
        self.assertEqual(by_level[4]["category"], "transporte")

    def test_within_a_tier_more_avatars_sort_first(self):
        classification = {
            "extra_floor_of_covered_building": [],
            "new_groups_by_category": {"predio_generico": [
                {"base": "A", "uncovered": [1],
                 "uncovered_avatars": {"with_avatars": [{"level": 1, "avatars": 1}], "zero_avatars": [], "no_avatar_map": []}},
                {"base": "B", "uncovered": [2],
                 "uncovered_avatars": {"with_avatars": [{"level": 2, "avatars": 5}], "zero_avatars": [], "no_avatar_map": []}},
            ]},
        }
        all_levels = {1: "A_L1", 2: "B_L2"}
        rows = pus.prioritize(classification, all_levels)
        self.assertEqual([row["level"] for row in rows], [2, 1])

    def test_row_count_matches_input_regardless_of_bucket(self):
        rows = pus.prioritize(self.classification, self.all_levels)
        self.assertEqual(len(rows), 4)


class RealData(unittest.TestCase):
    """Pins the consolidated backlog against the real committed classification."""

    def test_flattens_every_uncovered_level_exactly_once(self):
        all_levels = pus.cus.load_all_levels()
        classification = json.loads((pus.ROOT / "out/recon/uncovered_scenes_avatar_classification.json").read_text())
        rows = pus.prioritize(classification, all_levels)
        levels = [row["level"] for row in rows]
        self.assertEqual(len(levels), len(set(levels)))

        def count_bucket(entries, key):
            return sum(len(g["uncovered_avatars"][key]) for g in entries)

        groups = list(classification["extra_floor_of_covered_building"])
        for category_groups in classification["new_groups_by_category"].values():
            groups.extend(category_groups)
        expected = sum(count_bucket(groups, key) for key in ("with_avatars", "zero_avatars", "no_avatar_map"))
        self.assertEqual(len(rows), expected)

    def test_output_file_matches_a_fresh_run(self):
        backlog = json.loads((pus.ROOT / "out/recon/uncovered_scenes_priority_backlog.json").read_text())
        all_levels = pus.cus.load_all_levels()
        classification = json.loads((pus.ROOT / "out/recon/uncovered_scenes_avatar_classification.json").read_text())
        self.assertEqual(backlog["rows"], pus.prioritize(classification, all_levels))


if __name__ == "__main__":
    unittest.main()
