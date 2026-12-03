import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import classify_uncovered_scene_avatars as cusa


class AvatarCountFor(unittest.TestCase):
    def setUp(self):
        self.all_levels = {1: "Hatshop_L3", 2: "Mall_F2_L2", 3: "DogPark_L165"}

    def test_scene_with_avatars(self):
        maps = {"Level_Hatshop_L3": {"avatars": [{"id": 1}, {"id": 2}]}}
        self.assertEqual(cusa.avatar_count_for(1, self.all_levels, maps), 2)

    def test_scene_with_empty_avatar_list(self):
        maps = {"Level_Mall_F2_L2": {"avatars": []}}
        self.assertEqual(cusa.avatar_count_for(2, self.all_levels, maps), 0)

    def test_scene_with_avatar_map_missing_the_field_entirely(self):
        maps = {"Level_Mall_F2_L2": {}}
        self.assertEqual(cusa.avatar_count_for(2, self.all_levels, maps), 0)

    def test_scene_without_any_avatar_map_object(self):
        maps = {"Level_Hatshop_L3": {"avatars": [{"id": 1}]}}
        self.assertIsNone(cusa.avatar_count_for(3, self.all_levels, maps))

    def test_unknown_level_value(self):
        self.assertIsNone(cusa.avatar_count_for(99, self.all_levels, {}))


class TagLevels(unittest.TestCase):
    def test_splits_into_the_three_buckets(self):
        all_levels = {1: "A_L1", 2: "B_L2", 3: "C_L3"}
        maps = {"Level_A_L1": {"avatars": [{"id": 1}]}, "Level_B_L2": {"avatars": []}}
        tagged = cusa.tag_levels([1, 2, 3], all_levels, maps)
        self.assertEqual(tagged["with_avatars"], [{"level": 1, "avatars": 1}])
        self.assertEqual(tagged["zero_avatars"], [2])
        self.assertEqual(tagged["no_avatar_map"], [3])


class Classify(unittest.TestCase):
    def test_tags_both_floor_variants_and_new_building_groups(self):
        all_levels = {1: "Mall_F1_L1", 2: "Mall_F2_L2", 3: "Hatshop_L3"}
        maps = {"Level_Mall_F2_L2": {"avatars": [{"id": 1}]}, "Level_Hatshop_L3": {"avatars": []}}
        uncovered = {
            "extra_floor_of_covered_building": [{"base": "Mall", "covered": [1], "uncovered": [2]}],
            "new_groups_by_category": {"predio_generico": [{"base": "Hatshop", "uncovered": [3]}]},
        }
        result = cusa.classify(uncovered, all_levels, maps)
        self.assertEqual(result["extra_floor_of_covered_building"][0]["uncovered_avatars"]["with_avatars"],
                          [{"level": 2, "avatars": 1}])
        self.assertEqual(result["new_groups_by_category"]["predio_generico"][0]["uncovered_avatars"]["zero_avatars"],
                          [3])


if __name__ == "__main__":
    unittest.main()
