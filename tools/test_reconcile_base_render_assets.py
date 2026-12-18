from types import SimpleNamespace as Obj
import unittest
from unittest.mock import patch

from UnityPy.enums import ClassIDType as Class
import reconcile_base_render_assets as t
import reconcile_unityfs_externals as base


class RenderAssetsTests(unittest.TestCase):
    @patch.object(base, "SerializedFile", Obj)
    def test_file_scoped_ids_and_explicit_zero_counts(self):
        rows = [{"path": f, "index": i, "size": 32} for i, f in enumerate(("a", "b"))]
        big = (1 << 63) - 1
        files = {
            "a": Obj(header=Obj(file_size=32),
                     objects={big: Obj(type=Class.Sprite), -5: Obj(type=Class.Material),
                              10: Obj(type=Class.SpriteRenderer)}),
            "b": Obj(header=Obj(file_size=32), objects={big: Obj(type=Class.Shader)}),
        }
        report = t.inventory(rows, files)
        self.assertEqual((report["parsed_objects"], report["render_objects"]), (4, 3))
        self.assertEqual([o["path_id"] for o in report["files"][0]["render_objects"]],
                         ["-5", str(big)])
        self.assertEqual(report["files"][1]["render_objects"][0]["path_id"], str(big))
        counts = {row["name"]: row["count"] for row in report["classes"]}
        self.assertEqual(counts["Sprite"], 1)
        self.assertEqual(counts["SpriteAtlas"], 0)
        self.assertNotIn("SpriteRenderer", counts)

    def test_expected_file_cannot_be_skipped(self):
        with self.assertRaisesRegex(ValueError, "paths differ"):
            t.inventory([{"path": "level0", "index": 0, "size": 10}], {})

    def test_non_serialized_entry_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "not a serialized file"):
            t.inventory([{"path": "level0", "index": 0, "size": 10}], {"level0": b"opaque"})
