"""Tests for tools/reconcile_t020_editorapp.py (#187). Fixture files only."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reconcile_t020_editorapp as tool  # noqa: E402


class HeaderTests(unittest.TestCase):
    def test_empty_name_is_32_bytes(self):
        self.assertEqual(tool.monobehaviour_header(""), 32)

    def test_name_is_aligned_to_four(self):
        self.assertEqual(tool.monobehaviour_header("PTLSimpleBackground_LevelMaker"), 64)  # 30 chars
        self.assertEqual(tool.monobehaviour_header("abcd"), 36)


class BuildTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.pair = dict(tool.PAIR)
        self.addCleanup(lambda: tool.PAIR.update(self.pair))

    def write(self, rel, data):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data if isinstance(data, bytes) else json.dumps(data).encode())

    def make(self, metadata=b"nothing here", objects=None, err=1, cause="Expected to read 56 bytes, but only read 32 bytes"):
        self.write(tool.METADATA, metadata)
        self.write(tool.BINARY, b"\x7fELF")
        self.write(tool.DIFFABLE + "/A.cs", b"class Other {}")
        task = {"id": "T020/CLASS/x", "state": "blocked_external",
                "scope": {"class_name": "PWC.EditorApp.EAFoo", "failure_cause": cause, "declared_counts": {"err": err}}}
        self.write(tool.SHARD, {"tasks": [task]})
        if objects is None:
            objects = [{"class": "PWC.EditorApp.EAFoo", "path_id": 1, "file": "resources.assets", "size": 56, "m_Name": ""}]
        self.write(tool.DECODE, objects)
        tool.PAIR.update({tool.METADATA: tool.sha256(self.root / tool.METADATA),
                          tool.BINARY: tool.sha256(self.root / tool.BINARY)})
        return tool.build(self.root)

    def test_confirmed(self):
        report = self.make()
        self.assertEqual(report["summary"]["root_cause_confirmed"], 1)
        self.assertFalse(report["writes_queue"])
        self.assertTrue(all(v["matches_reviewed_pair"] for v in report["pair"].values()))

    def test_name_present_in_metadata_is_not_confirmed(self):
        row = self.make(metadata=b"..EAFoo..")["classes"][0]
        self.assertFalse(row["checks"]["name_absent_from_metadata_and_binary"])
        self.assertFalse(row["root_cause_confirmed"])

    def test_count_mismatch(self):
        row = self.make(err=2)["classes"][0]
        self.assertFalse(row["checks"]["located_objects_equal_err"])

    def test_read_bytes_must_match_header(self):
        row = self.make(cause="Expected to read 56 bytes, but only read 40 bytes")["classes"][0]
        self.assertFalse(row["checks"]["read_bytes_is_monobehaviour_header"])


class CommittedReportTests(unittest.TestCase):
    def test_committed_report_is_current(self):
        self.assertEqual(tool.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
