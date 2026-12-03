import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import classify_missing_drop_pieces as cmdp


class CategoryOf(unittest.TestCase):
    def test_strips_trailing_number(self):
        self.assertEqual(cmdp.category_of("accessories_body_bags_105"), "accessories_body_bags")

    def test_id_without_trailing_number_is_unchanged(self):
        self.assertEqual(cmdp.category_of("hat_a"), "hat_a")


class AllDropPieceIds(unittest.TestCase):
    def test_collects_items_across_stores_and_drops(self):
        drops = {"stores": [
            {"drops": [{"items": ["shirt_1", "hat_a_2"]}, {"items": ["hat_a_2", "legs_socks_3"]}]},
            {"drops": [{"items": ["jacket_special_4"]}]},
        ]}
        self.assertEqual(cmdp.all_drop_piece_ids(drops),
                          {"shirt_1", "hat_a_2", "legs_socks_3", "jacket_special_4"})


class ClassifyMissing(unittest.TestCase):
    def test_groups_only_missing_ids_by_category(self):
        drop_ids = {"shirt_1", "hat_a_2", "legs_socks_3"}
        catalog_ids = {"shirt_1"}
        result = cmdp.classify_missing(drop_ids, catalog_ids)
        self.assertEqual(result, {"hat_a": ["hat_a_2"], "legs_socks": ["legs_socks_3"]})

    def test_nothing_missing_produces_empty_result(self):
        drop_ids = {"shirt_1"}
        catalog_ids = {"shirt_1"}
        self.assertEqual(cmdp.classify_missing(drop_ids, catalog_ids), {})


if __name__ == "__main__":
    unittest.main()
