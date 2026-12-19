import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from reconcile_datapack_render_sample import MEMBER, PACKAGE, build, member_identity, select


class DatapackRenderSampleTests(unittest.TestCase):
    def test_selection_keeps_directory_order_identity(self):
        rows = [{"path": "a", "size": 6}, {"path": "b", "size": 7}]
        self.assertEqual(select(rows, [("b", 1, 7)])[0]["index"], 1)

    def test_duplicate_path_is_rejected(self):
        rows = [{"path": "a", "size": 6}] * 2
        with self.assertRaisesRegex(ValueError, "directory identity"):
            select(rows, [("a", 0, 6)])

    def test_wrong_index_or_size_is_rejected(self):
        rows = [{"path": "a", "size": 6}]
        for example in [("a", 1, 6), ("a", 0, 7), ("b", 0, 6)]:
            with self.subTest(example=example), self.assertRaises(ValueError):
                select(rows, [example])

    def test_mismatched_payload_is_rejected_before_directory_parse(self):
        with TemporaryDirectory() as tmp:
            bundle = Path(tmp) / "datapack"
            bundle.write_bytes(b"not unityfs")
            report = Path(tmp) / "t013.json"
            record = {"name": PACKAGE, "status": "inventoried", "members": [
                {"path": MEMBER, "kind": "unityfs", "bytes": 11, "sha256": "0" * 64}
            ]}
            report.write_text(json.dumps({"apks": [record]}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "identity differs"):
                build(bundle, report)
            with self.assertRaisesRegex(ValueError, "expected one"):
                member_identity([record, record])
