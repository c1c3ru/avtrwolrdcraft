import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import classify_uncovered_scenes as cus


class BaseName(unittest.TestCase):
    def test_strips_floor_and_level_suffix(self):
        self.assertEqual(cus.base_name("Mall_F2_L9"), "Mall")

    def test_strips_zone_suffix(self):
        self.assertEqual(cus.base_name("Cabin_Z2B5L1"), "Cabin")

    def test_strips_bare_level_suffix_without_floor(self):
        self.assertEqual(cus.base_name("Bakery_L20"), "Bakery")

    def test_leaves_name_without_any_suffix_untouched(self):
        self.assertEqual(cus.base_name("Mall"), "Mall")


class ClassifyBaseName(unittest.TestCase):
    def test_transport_keyword(self):
        self.assertEqual(cus.classify_base_name("MetroStation"), "transporte")

    def test_inventory_keyword(self):
        self.assertEqual(cus.classify_base_name("LivingRoomInventory"), "inventario_showroom")

    def test_vacation_keyword(self):
        self.assertEqual(cus.classify_base_name("Island_HM"), "vacation_island")

    def test_unmatched_name_is_generic(self):
        self.assertEqual(cus.classify_base_name("Hatshop"), "predio_generico")


class ClassifyUncovered(unittest.TestCase):
    def test_groups_extra_floor_separately_from_new_building(self):
        all_levels = {1: "Mall_F1_L1", 2: "Mall_F2_L2", 3: "Hatshop_L3"}
        mapped = {1}
        result = cus.classify_uncovered(all_levels, mapped)
        self.assertEqual(result["extra_floor_of_covered_building"],
                          [{"base": "Mall", "covered": [1], "uncovered": [2]}])
        self.assertEqual(result["new_groups_by_category"]["predio_generico"],
                          [{"base": "Hatshop", "uncovered": [3]}])

    def test_fully_covered_group_produces_no_entry(self):
        all_levels = {1: "Mall_F1_L1", 2: "Mall_F2_L2"}
        mapped = {1, 2}
        result = cus.classify_uncovered(all_levels, mapped)
        self.assertEqual(result["extra_floor_of_covered_building"], [])
        self.assertEqual(result["new_groups_by_category"], {})


if __name__ == "__main__":
    unittest.main()
