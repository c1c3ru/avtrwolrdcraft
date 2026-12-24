"""Tests for tools/recon_t022_native_nonmeta.py (#187)."""
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t022_exec_intervals as ei  # noqa: E402
import recon_t022_native_nonmeta as tool  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PINNED = (all((ROOT / p).is_file() for p in base.PINNED) and (ROOT / ei.METHODS).is_file()
          and (ROOT / tool.SPLIT).is_file() and (ROOT / tool.BASE_APK).is_file())

SIGNATURE = ("Unity.Collections.FixedString, Unity.Collections, Version=0.0.0.0, Culture=neutral, "
             "PublicKeyToken=null.Format(Unity.Collections.FixedString128Bytes, Unity.Collections, Version=0.0.0.0, "
             "Culture=neutral, PublicKeyToken=null formatString) -> Unity.Collections.FixedString128Bytes, "
             "Unity.Collections, Version=0.0.0.0, Culture=neutral, PublicKeyToken=null_5c5a2f4ad626e1d9 from "
             "Unity.Networking.Transport, Version=0.0.0.0, Culture=neutral, PublicKeyToken=null")


def fn(*names):
    return {"elf": "lib_burst_generated.so", "kind": "function", "names": list(names)}


class BurstTests(unittest.TestCase):
    def test_signature_pattern(self):
        m = tool.BURST_SIGNATURE.match(SIGNATURE)
        self.assertIsNotNone(m)
        self.assertEqual(m.group("from"), "Unity.Networking.Transport")
        self.assertEqual(m.group("method"), "Format")

    def test_verdict_kinds(self):
        rows = [fn(SIGNATURE), fn("da6b9d2478611a043fbc5d791ae132b1"), fn("burst.memcpy.inline.ARMV8A_AARCH64.i64"),
                fn("atexit"), {"elf": "lib_burst_generated.so", "kind": "function"},
                {"elf": "libunity.so", "kind": "function", "names": [SIGNATURE]}]
        v = tool.burst_verdict(rows)
        self.assertEqual(v["functions_by_name_kind"], {"burst_runtime": 1, "csharp_signature": 1, "hash_named": 1,
                                                       "other_named": 1, "unnamed": 1})
        self.assertEqual(v["csharp_signature_by_assembly"], {"Unity.Networking.Transport": 1})
        self.assertEqual(v["verdict"], "name_only")


@unittest.skipUnless(PINNED, "pinned inputs or APKs not bootstrapped")
class PinnedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.per_elf = tool.build(ROOT)
        cls.counts, cls.checks = tool.summarize(cls.rows, cls.per_elf)

    def test_counts_and_reconciliation(self):
        self.assertTrue(self.checks["counts_all_equal"], self.checks["counts_equal_proposal"])
        self.assertTrue(self.checks["rows_reconciled_per_elf"])
        self.assertTrue(self.checks["every_function_has_start_and_offset"])
        self.assertTrue(self.checks["every_unknown_has_reason"])

    def test_libil2cpp_agrees_with_exec_intervals(self):
        il = self.per_elf["libil2cpp.so"]
        self.assertEqual(il["metadata_method_starts_left_out"], 110407)
        exec_result = json.loads((ROOT / ei.OUT / "result_187.json").read_text(encoding="utf-8"))
        self.assertEqual(il["unknown_code_bytes"], exec_result["counts"]["unknown_bytes"])
        starts = {int(r["start"], 16) for r in self.rows if r["elf"] == "libil2cpp.so" and r["kind"] == "function"}
        self.assertEqual(len(starts), il["functions_listed"])

    def test_outputs_up_to_date(self):
        self.assertEqual(tool.main(["--check"]), 0)
        result = json.loads((ROOT / tool.OUT / "result_187.json").read_text(encoding="utf-8"))
        self.assertFalse(result["classes_dex"]["mapped"])
        self.assertFalse(result["queue_modified"])


if __name__ == "__main__":
    unittest.main()
