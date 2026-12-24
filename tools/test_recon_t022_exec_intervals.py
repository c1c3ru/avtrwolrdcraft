"""Tests for tools/recon_t022_exec_intervals.py (#187)."""
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t022_exec_intervals as tool  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PINNED = all((ROOT / p).is_file() for p in base.PINNED) and (ROOT / tool.METHODS).is_file()


class CodeShapeTests(unittest.TestCase):
    def test_ldr_b_pairs_and_rets(self):
        # ldr x9, [x9, #0x1c8]; b +0 ; ret
        data = bytes.fromhex("29e540f9" "00000014" "c0035fd6")
        shape = tool.code_shape(0x1000, data)
        self.assertEqual(shape["words"], 3)
        self.assertEqual(shape["decoded_instructions"], 3)
        self.assertEqual(shape["ldr_b_pairs"], 1)
        self.assertEqual(shape["rets"], 1)
        self.assertTrue(shape["first_instruction"].startswith("ldr"))

    def test_undecodable(self):
        shape = tool.code_shape(0x1000, b"\xff\xff\xff\xff")
        self.assertEqual(shape["words"], 1)
        self.assertLessEqual(shape["decoded_instructions"], 1)


@unittest.skipUnless(PINNED, "pinned IL2CPP inputs not bootstrapped")
class PinnedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = tool.build(ROOT)
        cls.summary = tool.summarize(*cls.built)

    def test_partition_is_exact(self):
        counts, _, bytes_by_class, _, checks = self.summary
        self.assertTrue(checks["counts_all_equal"], checks["counts_equal_proposal"])
        self.assertTrue(checks["sum_of_classes_equals_total"])
        self.assertTrue(checks["no_gap_no_overlap_inside_loads"])
        self.assertEqual(sum(bytes_by_class.values()), 40378388)

    def test_every_registered_start_is_an_fde_start(self):
        counts, _, _, _, checks = self.summary
        self.assertEqual(counts["method_starts_at_fde_start"], counts["method_starts"])
        self.assertTrue(all(v == 0 for v in checks["role_starts_not_at_fde_start"].values()))

    def test_unknowns_have_their_own_records(self):
        rows = self.built[0]
        unknown = [r for r in rows if r["class"] == "unknown"]
        self.assertEqual(len(unknown), self.summary[0]["unknown_intervals"])
        for r in unknown:
            for key in ("start", "end", "file_offset", "bytes", "first_bytes", "decoded_instructions"):
                self.assertIn(key, r)

    def test_outputs_up_to_date(self):
        self.assertEqual(tool.main(["--check"]), 0)
        result = json.loads((ROOT / tool.OUT / "result_187.json").read_text(encoding="utf-8"))
        self.assertFalse(result["queue_modified"])


if __name__ == "__main__":
    unittest.main()
