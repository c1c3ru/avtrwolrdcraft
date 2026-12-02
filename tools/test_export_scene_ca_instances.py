import json, sys, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import export_scene_ca_instances as eca

LINKS = {
    "assets": [
        {
            "kind": "data",
            "name": "LevelCAHatItemHandler",
            "spine_type": 1,
            "users": [
                {"class": "Game.Level.ContextualAnimation.LevelCAClothingItemHandlerWithData",
                 "file": "level15", "path_id": 4886, "field": "Data"},
                {"class": "Game.Level.ContextualAnimation.LevelCAClothingItemHandlerWithData",
                 "file": "level15", "path_id": 4887, "field": "Data"},
                {"class": "Game.Level.ContextualAnimation.LevelCAClothingItemHandlerWithData",
                 "file": "level33", "path_id": 999, "field": "Data"},
            ],
        },
        {
            "kind": "reaction",  # reacoes nao sao instancias de handler de item; nunca entram aqui
            "name": "SomeReaction",
            "users": [{"class": "X", "file": "level15", "path_id": 1}],
        },
    ]
}


class ResolvedInstancesForLevel(unittest.TestCase):
    def test_collects_unique_catalog_names_for_the_given_level(self):
        names = eca.resolved_names_for_level(LINKS, "level15")
        self.assertEqual(names, [{"catalogName": "LevelCAHatItemHandler", "spineType": 1, "count": 2}])

    def test_level_with_no_matches_returns_empty(self):
        self.assertEqual(eca.resolved_names_for_level(LINKS, "level999"), [])

    def test_reaction_assets_are_never_included(self):
        names = eca.resolved_names_for_level(LINKS, "level15")
        self.assertTrue(all(n["catalogName"] != "SomeReaction" for n in names))

    def test_other_level_only_sees_its_own_instance(self):
        names = eca.resolved_names_for_level(LINKS, "level33")
        self.assertEqual(names, [{"catalogName": "LevelCAHatItemHandler", "spineType": 1, "count": 1}])


ANIMATIONS = ["CA/Cashier/Greet_Customer", "CA/Cashier/Typing_Expert", "CA/Drinking_Fountain/Drink"]


class InferredFoldersForLevel(unittest.TestCase):
    def test_matches_a_class_to_its_real_folder_with_real_animations(self):
        folder_index = eca.cfm.build_folder_index(ANIMATIONS)
        counts = {"Game.Level.ContextualAnimation.LevelCACashierDropAreaHandler": 2}
        out = eca.inferred_folders_for_level(counts, folder_index, ANIMATIONS)
        self.assertEqual(out, [{
            "className": "Game.Level.ContextualAnimation.LevelCACashierDropAreaHandler",
            "folderName": "Cashier",
            "animations": ["Greet_Customer", "Typing_Expert"],
            "count": 2,
        }])

    def test_unmatched_class_is_skipped_not_guessed(self):
        folder_index = eca.cfm.build_folder_index(ANIMATIONS)
        counts = {"Game.Level.ContextualAnimation.LevelCATotallyUnknownDropAreaHandler": 1}
        self.assertEqual(eca.inferred_folders_for_level(counts, folder_index, ANIMATIONS), [])

    def test_empty_counts_returns_empty(self):
        folder_index = eca.cfm.build_folder_index(ANIMATIONS)
        self.assertEqual(eca.inferred_folders_for_level({}, folder_index, ANIMATIONS), [])


if __name__ == "__main__":
    unittest.main()
