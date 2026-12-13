import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import classify_uncovered_scenes as cus


class CatalogKeys(unittest.TestCase):
    def test_catalog_and_report_partition_the_enum(self):
        import json
        levels = cus.load_all_levels()
        mapped = cus.load_mapped_levels()
        self.assertTrue(mapped <= levels.keys())
        report = json.loads((cus.ROOT / "out/recon/uncovered_scenes_classification.json").read_text())
        self.assertEqual(report, cus.classify_uncovered(levels, mapped))
        groups = list(report["extra_floor_of_covered_building"])
        for category in report["new_groups_by_category"].values():
            groups.extend(category)
        self.assertCountEqual([v for g in groups for v in g["uncovered"]], levels.keys() - mapped)

    def test_level_type_is_independent_of_build_index(self):
        catalog = '''Keys = new Dictionary<int, string> {
            { 7, "cabin" }, // Cabin_Z2B5 -> level15
            // { 99, "disabled" },
            { 8, "second" }
        };'''
        self.assertEqual(cus.catalog_level_types(catalog), {7, 8})

    def test_rejects_incomplete_or_duplicate_entries(self):
        for entries in ('', '{ key, "unknown" }', '{ 7, "a" },\n{ 7, "b" }'):
            with self.subTest(entries=entries), self.assertRaises(ValueError):
                cus.catalog_level_types('Keys = new Dictionary<int, string> {' + entries + '};')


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
