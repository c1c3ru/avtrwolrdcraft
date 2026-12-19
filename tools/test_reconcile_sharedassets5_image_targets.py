from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace as NS
import unittest

from reconcile_sharedassets5_image_targets import CENSUS, TARGET, build, object_evidence, references


def image(source, slot, target):
    return {"_file": source, "m_Sprite": {"m_FileID": slot, "m_PathID": target}}


class Sharedassets5TargetsTests(unittest.TestCase):
    def test_external_slot_is_scoped_to_source(self):
        rows = [image("A", 1, 7), image("A", 2, 7), image("B", 2, 7),
                image("B", 1, 7), image("C", 1, 7), image("A", 1, 0)]
        counts, files = references(rows, {"A": [TARGET, "other"], "B": ["other", TARGET]})
        self.assertEqual(counts, {7: 2})
        self.assertEqual(files, {"A", "B"})

    def test_separate_missing_and_wrong_class_and_keep_weights(self):
        reader = lambda kind: NS(type=NS(name=kind))
        rows = object_evidence({3: 4, 4: 5, 5: 6}, {3: reader("Sprite"), 5: reader("Material")})
        self.assertEqual([(r["path_id"], r["status"], r["reference_count"]) for r in rows],
                         [("3", "sprite", 4), ("4", "missing_object", 5), ("5", "other_class", 6)])

    def test_stale_census_stops_before_opening_bundle(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / CENSUS.parent).mkdir(parents=True)
            (root / CENSUS).write_text("{}", encoding="utf-8")
            from unittest.mock import patch
            with patch("reconcile_sharedassets5_image_targets.census", return_value={"changed": 1}):
                with self.assertRaisesRegex(ValueError, "census is stale"):
                    build(root, root / "not-present")
