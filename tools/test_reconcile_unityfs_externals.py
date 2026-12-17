from types import SimpleNamespace as Obj
import unittest
from unittest.mock import patch

import reconcile_unityfs_externals as t


class FakeSerialized:
    def __init__(self, paths=(), size=20):
        self.header = Obj(file_size=size, version=22)
        self.externals = [Obj(path=path, guid=bytes(16), type=0) for path in paths]


class ExternalsTests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            {"path": "level0", "index": 0, "size": 20},
            {"path": "Resources/shared.assets", "index": 1, "size": 20},
        ]

    @patch.object(t, "SerializedFile", FakeSerialized)
    def test_file_ids_preserve_occurrences_without_basename_matching(self):
        files = {
            "level0": FakeSerialized(["Resources/shared.assets", "shared.assets",
                                     "Resources/shared.assets"]),
            "Resources/shared.assets": FakeSerialized(),
        }
        report = t.inventory(self.rows, files)
        refs = report["files"][0]["externals"]
        self.assertEqual([r["file_id"] for r in refs], [1, 2, 3])
        self.assertEqual([r["directory_index"] for r in refs], [1, None, 1])
        self.assertEqual(refs[0]["guid_hex"], "0" * 32)
        self.assertEqual(report["by_status"],
                         {"same_bundle_path": 2, "not_in_this_directory": 1})
        self.assertEqual(report["files"][1]["externals"], [])

    def test_duplicate_and_missing_paths_fail_closed(self):
        with self.assertRaisesRegex(ValueError, "duplicate path"):
            t.inventory([self.rows[0]] * 2, {})
        with self.assertRaisesRegex(ValueError, "paths differ"):
            t.inventory(self.rows, {"level0": FakeSerialized()})

    @patch.object(t, "SerializedFile", FakeSerialized)
    def test_wrong_serialized_length_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "size differs"):
            t.inventory(self.rows, {"level0": FakeSerialized(size=19),
                                    "Resources/shared.assets": FakeSerialized()})
