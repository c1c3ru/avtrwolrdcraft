"""Tests for tools/recon_t022_review_t013x.py (#187)."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t022_review_t013x as tool  # noqa: E402
import recon_t022_zip_unknowns as zu  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PINNED = all((ROOT / "apk" / n).is_file() and (ROOT / "apk" / n).stat().st_size == v[0]
             for n, v in zu.APKS.items())


def member(index, path, data, method):
    import zlib
    comp = zlib.compressobj(-1, zlib.DEFLATED, -15)
    compressed = len(comp.compress(data) + comp.flush()) if method == 8 else len(data)
    return {"index": index, "path": path, "bytes": len(data), "compressed_bytes": compressed,
            "crc32": f"{zlib.crc32(data):08x}", "zip_method": method, "sha256": hashlib.sha256(data).hexdigest()}


class RehashTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "a.apk"
        with zipfile.ZipFile(self.path, "w") as z:
            z.writestr(zipfile.ZipInfo("a.txt"), b"hello")
            z.writestr(zipfile.ZipInfo("b.bin"), b"\0" * 10)

    def tearDown(self):
        self.tmp.cleanup()

    def test_match_and_divergence(self):
        members = [member(0, "a.txt", b"hello", 0), member(1, "b.bin", b"\0" * 10, 0)]
        summary, rows, div = tool.rehash_apk(self.path, members)
        self.assertEqual(div, [])
        self.assertEqual(summary["entries"], 2)
        self.assertEqual(rows[1]["local_header_offset"] > 0, True)
        members[1]["sha256"] = "0" * 64
        _, _, div = tool.rehash_apk(self.path, members + [member(2, "c", b"x", 0)])
        fields = sorted(d["field"] for d in div)
        self.assertEqual(fields, ["missing_in_apk", "sha256"])


class VerdictTests(unittest.TestCase):
    def checks(self, ok=True):
        return {"input_refs_match": {"x": ok}, "t022_inputs_match": {"a": ok}, "apks_match_baseline": {"b": ok},
                "entries_match_inventory": ok, "elfs_match_baseline": ok, "entry_kinds_equal_inventory": ok,
                "counts_all_equal": ok}

    def test_all_good(self):
        v = tool.verdict_table(self.checks(), {"split_UnityDataAssetPack.apk": {"matches": True}}, {},
                               {"sha256": "ab" * 32, "bytes": 1}, None)
        self.assertEqual([v[k]["verdict"] for k in sorted(v)],
                         ["accept", "accept", "accept", "accept-partial", "accept-partial"])

    def test_divergence_turns_pending(self):
        v = tool.verdict_table(self.checks(False), {"split_UnityDataAssetPack.apk": {"matches": False}}, {},
                               {"sha256": "ab" * 32, "bytes": 1}, None)
        self.assertTrue(all(x["verdict"] == "pending" for x in v.values()))


@unittest.skipUnless(PINNED, "the three T001 APKs are not all present (git lfs pull)")
class PinnedTests(unittest.TestCase):
    def test_outputs_up_to_date(self):
        self.assertEqual(tool.main(["--check"]), 0)
        result = json.loads((ROOT / tool.OUT / "result_187.json").read_text(encoding="utf-8"))
        self.assertEqual(result["divergences"], [])
        self.assertTrue(result["checks"]["counts_all_equal"])
        self.assertFalse(result["queue_modified"])


if __name__ == "__main__":
    unittest.main()
