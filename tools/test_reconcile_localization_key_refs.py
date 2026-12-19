import unittest

from reconcile_localization_key_refs import inspect, table_keys


def row(path, path_id, **fields):
    return {"_file": path, "_path_id": path_id, **fields}


class LocalizationKeyRefsTest(unittest.TestCase):
    def test_case_and_whitespace_are_not_normalized_to_a_key(self):
        rows = [row("a", 1, key="hello"), row("a", 2, key="Hello"),
                row("a", 3, key="hello "), row("a", 4, key="  "), row("a", 5)]
        result = inspect(rows, "key", {"hello"})
        self.assertEqual(result["by_status"], {"exact_core_en_key": 1,
            "not_in_core_en_table": 2, "blank_field": 1, "missing_or_invalid_field": 1})
        self.assertEqual(result["exact_key_matches"], ["hello"])

    def test_key_field_is_explicit_for_each_component(self):
        result = inspect([row("a", 1, key="hello", _key="afc")], "_key", {"hello"})
        self.assertEqual(result["by_status"], {"not_in_core_en_table": 1})

    def test_identity_is_local_to_file_and_duplicates_are_errors(self):
        rows = [row("a", 1, key="x"), row("b", 1, key="x")]
        result = inspect(rows, "key", set())
        self.assertEqual((result["records"], result["source_files"], result["distinct_nonblank_keys"]),
                         (2, 2, 1))
        with self.assertRaisesRegex(ValueError, "duplicate localization component"):
            inspect(rows + [rows[0]], "key", set())

    def test_table_rejects_duplicate_blank_or_empty_keys(self):
        self.assertEqual(table_keys([{"key": "x"}]), {"x"})
        for data in [[], [{"key": " "}], [{"key": "x"}] * 2]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                table_keys(data)
