import unittest
from types import SimpleNamespace as NS

from UnityPy.enums import ClassIDType

from reconcile_image_priority_targets import check_directory, collect, compare_objects


def image(name, slot, target):
    return {"_file": name, "m_Sprite": {"m_FileID": slot, "m_PathID": target}}


class ImagePriorityTargetsTest(unittest.TestCase):
    def test_same_id_in_different_files_is_not_combined(self):
        rows = [image("X", 1, 42), image("X", 2, 42), image("Y", 1, 42),
                image("Y", 2, 0), image("Z", 1, 42)]
        counts, src = collect(rows, {"X": ["a", "b"], "Y": ["b", "a"]},
                              {"a": (2, 100), "b": (3, 100)})
        self.assertEqual(counts, {"a": {42: 1}, "b": {42: 2}})
        self.assertEqual(src, {"a": {"X"}, "b": {"X", "Y"}})

    def test_weighted_resolutions_keep_missing_and_wrong_class_distinct(self):
        result = compare_objects({1: 3, 2: 11, 3: 2},
                                 {1: NS(type=ClassIDType.Sprite), 2: NS(type=ClassIDType.Material)})
        self.assertEqual(result["targets_by_status"], {"sprite": 1, "other_class": 1, "missing_object": 1})
        self.assertEqual(result["references_by_status"], {"sprite": 3, "other_class": 11, "missing_object": 2})

    def test_directory_requires_case_exact_unique_index_and_size(self):
        entries = [{"path": "a", "size": 10}, {"path": "b", "size": 20}]
        check_directory(entries, {"a": (0, 10), "b": (1, 20)})
        for rows, files in [(entries, {"A": (0, 10)}),
                            (entries, {"a": (1, 10)}),
                            (entries, {"a": (0, 11)}),
                            (entries + [entries[0]], {"a": (0, 10)})]:
            with self.subTest(files=files), self.assertRaisesRegex(ValueError, "unexpected datapack"):
                check_directory(rows, files)

    def test_remaining_uses_exact_matches_and_excludes_priority(self):
        from reconcile_image_priority_targets import remaining_files

        summary = {"external_targets": [
            {"path": "sharedassets5.assets", "status": "exact_datapack_path", "datapack_indices": [0]},
            {"path": "sharedassets21.assets", "status": "exact_datapack_path", "datapack_indices": [1]},
            {"path": "unknown", "status": "no_exact_datapack_path", "datapack_indices": []},
        ]}
        directory = [{"path": "sharedassets21.assets", "index": 1, "size": 10}]
        self.assertEqual(remaining_files(summary, directory), {"sharedassets21.assets": (1, 10)})
        for invalid in [[], directory * 2, [{**directory[0], "index": 2}]]:
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, "directory disagree"):
                remaining_files(summary, invalid)
        summary["external_targets"].pop(1)
        with self.assertRaisesRegex(ValueError, "no remaining external"):
            remaining_files(summary, directory)
