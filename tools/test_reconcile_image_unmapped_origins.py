from types import SimpleNamespace as NS
import unittest

from UnityPy.enums import ClassIDType

from reconcile_image_unmapped_origins import data_entry, rows_from_source, select_rows


def image(name, image_id, slot, target):
    return {"_file": name, "_path_id": image_id, "m_Sprite": {"m_FileID": slot, "m_PathID": target}}


class UnmappedOriginsTests(unittest.TestCase):
    def test_only_external_non_null_rows_of_selected_origins(self):
        hit = image("a", 1, 2, 9)
        rows = [hit, image("a", 2, 0, 8), image("a", 3, 2, 0), image("b", 1, 2, 9)]
        self.assertEqual(select_rows(rows, {"a": 1}), {"a": [hit]})
        with self.assertRaisesRegex(ValueError, "counts differ"):
            select_rows(rows, {"a": 2})

    def test_source_table_is_one_based_and_invalid_slot_stays_unresolved(self):
        rows = [image("a", 1, 2, 9), image("a", 2, 3, 9)]
        objects = dict.fromkeys((1, 2), NS(type=ClassIDType.MonoBehaviour))
        results = rows_from_source("a", rows, ["resources.assets", "sharedassets5.assets"], objects)
        self.assertEqual([row["target_file"] for row in results], ["sharedassets5.assets", None])
        self.assertEqual(results[0]["target_path_id"], "9")

    def test_source_identity_rejects_missing_or_other_object_type(self):
        rows = [image("a", 1, 1, 9)]
        for objects in [{}, {1: NS(type=ClassIDType.Sprite)}]:
            with self.subTest(objects=objects), self.assertRaisesRegex(ValueError, "origin object"):
                rows_from_source("a", rows, ["t"], objects)

    def test_directory_requires_safe_exact_unique_bounded_target(self):
        filename = "resources.assets"
        self.assertEqual(data_entry(filename, {filename: [(735, 327041532)]}), (735, 327041532))
        for name, directory in [(filename.upper(), {filename: [(0, 1)]}),
                                (filename, {filename: [(0, 1), (1, 1)]}),
                                (filename, {filename: [(0, 350000001)]}),
                                ("../resources.assets", {"../resources.assets": [(0, 1)]})]:
            with self.subTest(name=name):
                self.assertIsNone(data_entry(name, directory))
