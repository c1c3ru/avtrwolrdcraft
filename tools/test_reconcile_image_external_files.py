import unittest

from reconcile_image_external_files import classify, scan


def pointer(file_id, path_id):
    return {"m_FileID": file_id, "m_PathID": path_id}


def image(name, image_id, file_id, path_id):
    return {"_file": name, "_path_id": image_id, "m_Sprite": pointer(file_id, path_id)}


class ImageExternalFilesTests(unittest.TestCase):
    def test_file_id_uses_each_source_table(self):
        index = {"one": [0], "two": [1]}
        first = classify(pointer(1, 6), ["one", "two"], index)
        second = classify(pointer(1, 6), ["two", "one"], index)
        self.assertEqual(first, ("exact_datapack_path", ("one", 6)))
        self.assertEqual(second, ("exact_datapack_path", ("two", 6)))

    def test_unknown_absent_and_ambiguous_are_distinct(self):
        self.assertEqual(classify(pointer(1, 6), None, {})[0], "unmapped_source_file")
        self.assertEqual(classify(pointer(1, 6), [], {})[0], "invalid_external_slot")
        self.assertEqual(classify(pointer(1, 6), ["A/file"], {"file": [3]})[0],
                         "no_exact_datapack_path")
        self.assertEqual(classify(pointer(1, 6), ["file"], {"file": [1, 3]})[0],
                         "ambiguous_datapack_path")

    def test_local_and_null_references_do_not_need_external_table(self):
        self.assertEqual(classify(pointer(0, 6), None, {})[0], "local_pointer_not_checked")
        self.assertEqual(classify(pointer(1, 0), None, {})[0], "null_pointer")
        self.assertEqual(classify(pointer(True, 1), [], {})[0], "invalid_or_missing_pointer")

    def test_counts_distinguish_references_and_distinct_path_ids(self):
        report = scan([image("a", 1, 1, 6), image("b", 1, 1, 6), image("b", 2, 1, 7)],
                      {"a": ["file"], "b": ["file"], "c": []}, {"file": [4]})
        top, = report["external_targets"]
        self.assertEqual((top["reference_count"], top["distinct_path_ids"], top["source_files"]),
                         (3, 2, 2))
        self.assertEqual(report["contracts_without_image_records"], ["c"])

    def test_duplicate_image_id_in_same_file_is_an_error(self):
        record = image("a", 1, 1, 6)
        with self.assertRaisesRegex(ValueError, "duplicate Image identity"):
            scan([record, record], {"a": ["file"]}, {"file": [4]})
