"""Tests for tools/recon_t022_methods_jsonl.py (#187)."""
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t022_methods_jsonl as tool  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PINNED = all((ROOT / p).is_file() for p in base.PINNED)


class StartTests(unittest.TestCase):
    def test_lowest_index_is_canonical_and_aliases_have_no_address(self):
        rows = {5: {"image": "A", "_ptr": 0x100}, 2: {"image": "A", "_ptr": 0x100},
                7: {"image": "A", "_ptr": 0}, 9: {"image": "B", "_ptr": 0x200}}
        lines = tool.assign_starts(rows, lambda ptr: (ptr - 0x10, bytes(16)))
        by = {i: r for i, r in zip(sorted(rows), lines)}
        self.assertEqual((by[2]["pointer_status"], by[2]["aliases"], by[2]["vaddr"]), ("start", [5], "0x100"))
        self.assertEqual((by[5]["pointer_status"], by[5]["alias_of"]), ("alias", 2))
        self.assertNotIn("vaddr", by[5])
        self.assertEqual(by[7]["pointer_status"], "null")
        self.assertEqual(by[9]["file_offset"], "0x1f0")
        self.assertTrue(all(r["body_extent"] == "not_claimed" for r in lines))


@unittest.skipUnless(PINNED, "pinned IL2CPP inputs not bootstrapped")
class PinnedTests(unittest.TestCase):
    def test_counts_and_pilots(self):
        lines = tool.build(ROOT)
        counts, checks = tool.reconcile(ROOT, lines)
        self.assertTrue(checks["counts_all_equal"], checks["counts_equal_proposal"])
        self.assertEqual(checks["pilots_match"], 5)
        self.assertEqual(counts["duplicate_addresses_outside_aliases"], 0)
        self.assertEqual(counts["lines_claiming_body_extent"], 0)

    def test_deliverable_up_to_date(self):
        self.assertEqual(tool.main(["--check"]), 0)

    def test_result_records_inputs(self):
        r = json.loads((ROOT / tool.OUT / "result_187.json").read_text(encoding="utf-8"))
        self.assertEqual(r["deliverables"]["methods.jsonl"]["rows"], 120743)
        self.assertEqual(set(r["inputs"]), set(base.PINNED))


if __name__ == "__main__":
    unittest.main()
