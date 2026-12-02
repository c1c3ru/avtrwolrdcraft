import sys, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import export_scenario_contract as esc


class HumanAvatarIds(unittest.TestCase):
    def test_keeps_avatar_not_listed_as_pet(self):
        entry = {"avatars": [{"id": 100029}, {"id": 100030}], "pets": []}
        kept = esc._human_avatars(entry)
        self.assertEqual([a["id"] for a in kept], [100029, 100030])

    def test_drops_avatar_id_that_is_also_a_pet(self):
        # LevelSceneAvatarMap original lista pets junto com humanos (visto em family_house_t1s1:
        # id 900005 aparece em avatars E em pets, nome "Cat_A_1"); o cliente so modela humanos.
        entry = {
            "avatars": [{"id": 100029}, {"id": 100030}, {"id": 900005}],
            "pets": [{"id": 900005, "name": "Cat_A_1", "spineType": 3}],
        }
        kept = esc._human_avatars(entry)
        self.assertEqual([a["id"] for a in kept], [100029, 100030])

    def test_no_pets_field_keeps_everyone(self):
        entry = {"avatars": [{"id": 1}]}
        self.assertEqual(len(esc._human_avatars(entry)), 1)

    def test_all_pets_returns_empty(self):
        entry = {"avatars": [{"id": 900005}], "pets": [{"id": 900005, "name": "Cat_A_1", "spineType": 3}]}
        self.assertEqual(esc._human_avatars(entry), [])


if __name__ == "__main__":
    unittest.main()
