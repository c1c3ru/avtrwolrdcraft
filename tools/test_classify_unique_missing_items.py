import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import classify_unique_missing_items as cumi


class ClassifyName(unittest.TestCase):
    def test_kitchen_keyword(self):
        self.assertEqual(cumi.classify_name("Sugar_Pack_L20"), "cozinha_comida")

    def test_hygiene_keyword(self):
        self.assertEqual(cumi.classify_name("Toothbrush_01_Z2B5L1"), "higiene")

    def test_toy_keyword(self):
        self.assertEqual(cumi.classify_name("Hula_Hoop_01_L19"), "brinquedo_e_lazer")

    def test_pet_shop_keyword(self):
        self.assertEqual(cumi.classify_name("Small_Pet_House_01_L21"), "pet_shop")

    def test_bag_keyword(self):
        self.assertEqual(cumi.classify_name("Backpack_01_Z2B5L1"), "bolsa_mochila")

    def test_office_document_keyword(self):
        self.assertEqual(cumi.classify_name("Police_Badge_L145"), "oficina_documento")

    def test_medical_keyword(self):
        self.assertEqual(cumi.classify_name("Blood_Pressure_Monitor_L17"), "medico")

    def test_unmatched_name_is_outros(self):
        self.assertEqual(cumi.classify_name("Lamp_04_L47"), "outros")


class ClassifyUniqueItems(unittest.TestCase):
    def test_groups_across_scenarios_by_category(self):
        unique_by_scenario = {
            "bakery": [{"id": 1, "go": "Sugar_Pack_L20"}, {"id": 2, "go": "Lamp_04_L47"}],
            "pharmacy": [{"id": 3, "go": "Toothbrush_01_Z1B1L1"}],
        }
        result = cumi.classify_unique_items(unique_by_scenario)
        self.assertEqual(result["cozinha_comida"], [{"scenario": "bakery", "id": 1, "go": "Sugar_Pack_L20"}])
        self.assertEqual(result["outros"], [{"scenario": "bakery", "id": 2, "go": "Lamp_04_L47"}])
        self.assertEqual(result["higiene"], [{"scenario": "pharmacy", "id": 3, "go": "Toothbrush_01_Z1B1L1"}])

    def test_empty_scenarios_produce_no_groups(self):
        self.assertEqual(cumi.classify_unique_items({}), {})


if __name__ == "__main__":
    unittest.main()
