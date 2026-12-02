import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import scene_music_match as smm

MUSIC = ["Bakery_Loop", "Garage_Loop", "Daycare_Loop", "Daycare_Loop_2", "Barbershop_Loop", "Barbershop_Loop_2"]


class StripZoneSuffix(unittest.TestCase):
    def test_strips_t_zone_code(self):
        self.assertEqual(smm.strip_zone_suffix("Fashion_Shop_T1S4"), "Fashion_Shop")

    def test_strips_z_block_code(self):
        self.assertEqual(smm.strip_zone_suffix("Campsite_Z2B1"), "Campsite")

    def test_strips_l_code(self):
        self.assertEqual(smm.strip_zone_suffix("ShopBoulevard_L59"), "ShopBoulevard")

    def test_leaves_name_without_zone_code_untouched(self):
        self.assertEqual(smm.strip_zone_suffix("Garage"), "Garage")


class BuildMusicIndex(unittest.TestCase):
    def test_strips_loop_and_numeric_suffix(self):
        idx = smm.build_music_index(["Garage_Loop"])
        self.assertEqual(idx[smm.cfm.words("Garage")], ["Garage_Loop"])

    def test_groups_multiple_variants_under_same_words(self):
        idx = smm.build_music_index(MUSIC)
        self.assertEqual(idx[smm.cfm.words("Daycare")], ["Daycare_Loop", "Daycare_Loop_2"])


class MatchMusic(unittest.TestCase):
    def test_exact_match_after_stripping_zone_suffix(self):
        idx = smm.build_music_index(MUSIC)
        self.assertEqual(smm.match_music("Garage", idx), "Garage_Loop")

    def test_multiple_variants_for_same_name_is_not_a_single_match(self):
        idx = smm.build_music_index(MUSIC)
        self.assertIsNone(smm.match_music("Daycare_T1Z2", idx))

    def test_generic_building_word_is_dropped_when_exact_fails(self):
        idx = smm.build_music_index(MUSIC)
        self.assertEqual(smm.match_music("Bakery_Build_T1S3", idx), "Bakery_Loop")

    def test_no_match_returns_none_not_a_guess(self):
        idx = smm.build_music_index(MUSIC)
        self.assertIsNone(smm.match_music("TotallyUnknownPlace", idx))

    def test_exact_match_preferred_over_generic_word_removal(self):
        # "Fashion_Shop" (sem sufixo _Loop) existe tal e qual no catalogo real; aqui simulamos uma
        # trilha cujo nome JA inclui a palavra generica, pra confirmar que a tentativa exata roda
        # primeiro e nao e mascarada pela remocao.
        idx = smm.build_music_index(["Fashion_Shop_Loop"])
        self.assertEqual(smm.match_music("Fashion_Shop", idx), "Fashion_Shop_Loop")


if __name__ == "__main__":
    unittest.main()
