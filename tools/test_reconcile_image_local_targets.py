from hashlib import sha256
import json
import unittest

from reconcile_image_local_targets import collect_local, select_files, summarize


def image(name, slot, target):
    return {"_file": name, "m_Sprite": {"m_FileID": slot, "m_PathID": target}}


class LocalImageTargetsTest(unittest.TestCase):
    def test_local_targets_exclude_external_and_null_and_keep_file_scope(self):
        rows = [image("a", 0, 5), image("a", 0, 5), image("b", 0, 5),
                image("b", 1, 5), image("a", 0, 0)]
        self.assertEqual(collect_local(rows, {"a": 2, "b": 1}), {"a": {5: 2}, "b": {5: 1}})
        with self.assertRaisesRegex(ValueError, "counts differ"):
            collect_local(rows, {"a": 3, "b": 1})

    def test_file_is_exact_unique_and_bounds_are_checked(self):
        a = {"path": "sharedassets5.assets", "size": 4}
        self.assertEqual(select_files([a], [a["path"]]), {a["path"]: (0, 4)})
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            select_files([a, a], [a["path"]])
        with self.assertRaisesRegex(ValueError, "unavailable"):
            select_files([a], [a["path"].upper()])
        with self.assertRaisesRegex(ValueError, "unavailable"):
            select_files([{**a, "size": 350000001}], [a["path"]])

    def test_summary_keeps_all_exceptions_and_hashes_exact_detail(self):
        ok = {"path_id": "1", "status": "sprite"}
        missing = {"path_id": "2", "status": "missing_object"}
        rows = [ok, missing]
        result = summarize({"targets": rows, "path": "a"})
        self.assertEqual(result["distinct_targets"], 2)
        self.assertEqual(result["exceptions"], [missing])
        self.assertEqual(result["target_rows_sha256"],
                         sha256(json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()).hexdigest())
        self.assertNotIn("targets", result)
