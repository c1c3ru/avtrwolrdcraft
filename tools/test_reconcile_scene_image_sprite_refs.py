import unittest

from reconcile_scene_image_sprite_refs import SHARED, join, route


def pointer(slot, target):
    return {"m_FileID": slot, "m_PathID": target}


class SceneImageSpriteTests(unittest.TestCase):
    def test_exact_external_slot_and_sprite_identity(self):
        paths = ["resources.assets", SHARED]
        self.assertEqual(route(pointer(2, 31), paths, {"31"})["status"], "matched_sampled_sprite")
        self.assertEqual(route(pointer(1, 31), paths, {"31"})["status"], "other_external_file")
        self.assertEqual(route(pointer(2, 32), paths, {"31"})["status"],
                         "target_not_in_sampled_sprite_table")

    def test_no_basename_guessing_or_file_zero_match(self):
        ids = {"31"}
        self.assertEqual(route(pointer(1, 31), ["archive:/" + SHARED], ids)["status"],
                         "other_external_file")
        self.assertEqual(route(pointer(0, 31), [SHARED], ids)["status"], "local_not_checked")

    def test_null_and_invalid_slots_are_not_matches(self):
        self.assertEqual(route(pointer(1, 0), [], set())["status"], "null")
        self.assertEqual(route(pointer(2, 31), [SHARED], {"31"})["status"], "invalid_external_slot")
        self.assertEqual(route(pointer(True, 31), [SHARED], {"31"})["status"],
                         "missing_or_invalid_pointer")

    def test_image_ids_are_file_local_and_duplicates_fail(self):
        left = {"_file": "level1", "_path_id": 7, "m_Sprite": pointer(1, 31)}
        right = {**left, "_file": "level2"}
        routes = {"level1": [SHARED], "level2": ["resources.assets"]}
        joined = join([left, right], routes, {"31"})
        self.assertEqual(joined["level1"]["by_status"], {"matched_sampled_sprite": 1})
        self.assertEqual(joined["level2"]["by_status"], {"other_external_file": 1})
        with self.assertRaisesRegex(ValueError, "duplicate"):
            join([left, left, right], routes, {"31"})
        with self.assertRaisesRegex(ValueError, "missing UI.Image"):
            join([left], routes, {"31"})
