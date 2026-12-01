import unittest, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import merge_kind_npcs as mkn

PREMADE = {
    100001: {"ID": 100001, "SpineType": 1, "SkinsData": []},  # adulto: nunca entra (ja tratado por outro script)
    100002: {"ID": 100002, "SpineType": 2, "SkinsData": [{"SkinName": "Mouth/Mouth_1"}]},  # baby
    100003: {"ID": 100003, "SpineType": 13, "SkinsData": [{"SkinName": "Mouth/Mouth_2"}]},  # toddler
    100004: {"ID": 100004, "SpineType": 3, "SkinsData": []},  # cat: sem manifesto, nunca entra
}
SKIN_INDEX = {
    "Baby": {"Mouth/Mouth_1": "baby_mouth_1"},
    "Toddler": {"Mouth/Mouth_2": "tdl_mouth_2"},
}


class MergeNewKindNpcs(unittest.TestCase):
    def test_adds_baby_and_toddler_not_in_existing_file(self):
        interior_avatars = [{"id": 100001, "x": 0.0, "y": 0.0}, {"id": 100002, "x": 1.0, "y": 1.0},
                             {"id": 100003, "x": 2.0, "y": 2.0}, {"id": 100004, "x": 3.0, "y": 3.0}]
        existing = {"npcs": [{"id": 100001, "x": 0.0, "y": 0.0, "look": {"Hair": "none"}}]}
        merged, added = mkn.add_missing_kind_npcs(existing, interior_avatars, PREMADE, SKIN_INDEX)
        ids = [n["id"] for n in merged["npcs"]]
        self.assertEqual(ids, [100001, 100002, 100003])  # cat (100004) nao entra: sem indice de skin
        self.assertEqual(added, [100002, 100003])

    def test_existing_entries_are_left_byte_for_byte_untouched(self):
        existing = {"npcs": [{"id": 100001, "x": 0.0, "y": 0.0, "look": {"Hair": "something_specific"}}]}
        merged, _ = mkn.add_missing_kind_npcs(existing, [{"id": 100001, "x": 0.0, "y": 0.0}], PREMADE, SKIN_INDEX)
        self.assertEqual(merged["npcs"][0], existing["npcs"][0])

    def test_already_present_kind_npc_is_not_duplicated(self):
        existing = {"npcs": [{"id": 100002, "x": 1.0, "y": 1.0, "kind": "Baby", "look": {"Mouth": "baby_mouth_1"}}]}
        merged, added = mkn.add_missing_kind_npcs(existing, [{"id": 100002, "x": 1.0, "y": 1.0}], PREMADE, SKIN_INDEX)
        self.assertEqual(len(merged["npcs"]), 1)
        self.assertEqual(added, [])

    def test_new_entry_has_kind_and_resolved_look(self):
        existing = {"npcs": []}
        merged, added = mkn.add_missing_kind_npcs(existing, [{"id": 100002, "x": 1.0, "y": 1.0}], PREMADE, SKIN_INDEX)
        self.assertEqual(added, [100002])
        n = merged["npcs"][0]
        self.assertEqual(n["kind"], "Baby")
        self.assertEqual(n["look"]["Mouth"], "baby_mouth_1")

    def test_avatar_without_premade_entry_is_skipped(self):
        existing = {"npcs": []}
        merged, added = mkn.add_missing_kind_npcs(existing, [{"id": 900999, "x": 0.0, "y": 0.0}], PREMADE, SKIN_INDEX)
        self.assertEqual(added, [])
        self.assertEqual(merged["npcs"], [])


if __name__ == "__main__":
    unittest.main()
