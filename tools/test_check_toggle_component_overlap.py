import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import check_toggle_component_overlap as ctco


class MatchingClasses(unittest.TestCase):
    def test_matches_when_the_item_itself_owns_the_component(self):
        item = {"goId": 10, "descendants": [10]}
        toggle_ids_by_class = {"PWC.Level.LevelToggleableSprite": {10}}
        self.assertEqual(ctco.matching_classes(item, toggle_ids_by_class), ["PWC.Level.LevelToggleableSprite"])

    def test_matches_when_a_descendant_owns_the_component(self):
        item = {"goId": 10, "descendants": [10, 20, 30]}
        toggle_ids_by_class = {"Game.Level.LevelSafePermutationSprite": {30}}
        self.assertEqual(ctco.matching_classes(item, toggle_ids_by_class),
                          ["Game.Level.LevelSafePermutationSprite"])

    def test_no_match_when_nothing_overlaps(self):
        item = {"goId": 10, "descendants": [10, 20]}
        toggle_ids_by_class = {"PWC.Level.LevelToggleableSprite": {999}}
        self.assertEqual(ctco.matching_classes(item, toggle_ids_by_class), [])

    def test_missing_descendants_field_falls_back_to_the_item_id_alone(self):
        item = {"goId": 10}
        toggle_ids_by_class = {"PWC.Level.LevelToggleableSprite": {10}}
        self.assertEqual(ctco.matching_classes(item, toggle_ids_by_class), ["PWC.Level.LevelToggleableSprite"])

    def test_multiple_classes_can_match_at_once(self):
        item = {"goId": 10, "descendants": [10]}
        toggle_ids_by_class = {"PWC.Level.LevelToggleableSprite": {10}, "Game.Level.LevelSafePermutationSprite": {10}}
        self.assertEqual(ctco.matching_classes(item, toggle_ids_by_class),
                          ["Game.Level.LevelSafePermutationSprite", "PWC.Level.LevelToggleableSprite"])


if __name__ == "__main__":
    unittest.main()
