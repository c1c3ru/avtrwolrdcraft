import unittest, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ca_folder_match as cfm

ANIMATIONS = [
    "CA/Cashier/Greet_Customer",
    "CA/Cashier/Typing_Expert",
    "CA/Drinking_Fountain/Drink",
    "CA/Sanitizer_Area/Sanitize_Hands",
    "Idle_Stand_1",  # nao-CA, nunca entra numa pasta
]


class Words(unittest.TestCase):
    def test_splits_camel_case(self):
        self.assertEqual(cfm.words("DrinkingFountain"), frozenset({"drinking", "fountain"}))

    def test_splits_underscores_case_insensitive(self):
        self.assertEqual(cfm.words("Drinking_Fountain"), frozenset({"drinking", "fountain"}))

    def test_camel_case_and_underscore_produce_the_same_set(self):
        self.assertEqual(cfm.words("DrinkingFountain"), cfm.words("Drinking_Fountain"))


class StripHandlerClass(unittest.TestCase):
    def test_strips_level_ca_prefix_and_droparea_suffix(self):
        self.assertEqual(cfm.strip_handler_class("LevelCACashierDropAreaHandler"), "Cashier")

    def test_handles_class_without_ca_infix(self):
        self.assertEqual(cfm.strip_handler_class("LevelAirportSecurityConveyorDropAreaHandler"), "AirportSecurityConveyor")


class FolderIndex(unittest.TestCase):
    def test_groups_ca_animations_by_folder_ignoring_non_ca(self):
        idx = cfm.build_folder_index(ANIMATIONS)
        all_folders = {f for folders in idx.values() for f in folders}
        self.assertEqual(all_folders, {"Cashier", "Drinking_Fountain", "Sanitizer_Area"})

    def test_exact_unambiguous_match_resolves(self):
        idx = cfm.build_folder_index(ANIMATIONS)
        self.assertEqual(cfm.match_folder("Cashier", idx), "Cashier")

    def test_underscore_vs_camelcase_still_matches(self):
        idx = cfm.build_folder_index(ANIMATIONS)
        self.assertEqual(cfm.match_folder("DrinkingFountain", idx), "Drinking_Fountain")

    def test_no_match_returns_none(self):
        idx = cfm.build_folder_index(ANIMATIONS)
        self.assertIsNone(cfm.match_folder("TotallyUnrelatedThing", idx))

    def test_ambiguous_match_returns_none_not_a_guess(self):
        idx = cfm.build_folder_index(ANIMATIONS + ["CA/Sanitizer/Spray"])
        # "Sanitizer_Area" e "Sanitizer" tem palavras diferentes (Area extra), entao nao devem colidir;
        # construir um caso real de ambiguidade: duas pastas com o EXATO mesmo conjunto de palavras.
        idx2 = cfm.build_folder_index(["CA/Fountain_Drinking/A", "CA/Drinking_Fountain/B"])
        self.assertIsNone(cfm.match_folder("DrinkingFountain", idx2))

    def test_animations_for_folder_lists_real_names(self):
        idx = cfm.build_folder_index(ANIMATIONS)
        self.assertEqual(sorted(cfm.animations_for_folder("Cashier", ANIMATIONS)),
                          ["Greet_Customer", "Typing_Expert"])


if __name__ == "__main__":
    unittest.main()
