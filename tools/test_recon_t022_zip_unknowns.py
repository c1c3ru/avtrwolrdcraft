"""Tests for tools/recon_t022_zip_unknowns.py (#187)."""
import json
from pathlib import Path
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t022_zip_unknowns as tool  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PINNED = all((ROOT / "apk" / n).is_file() and (ROOT / "apk" / n).stat().st_size == v[0]
             for n, v in tool.APKS.items())


class FormatTests(unittest.TestCase):
    def test_text_formats(self):
        self.assertEqual(tool.key_value(b"# c\na=1\nb = 2\n")["keys"], ["a", "b"])
        self.assertEqual(tool.version_text(b"1.3.2#1\n")["value"], "1.3.2#1")
        with self.assertRaises(tool.NotThisFormat):
            tool.key_value(b"no equals here\n")
        with self.assertRaises(tool.NotThisFormat):
            tool.plain_text(b"\x00\x01\x02")

    def test_axml_covers_file(self):
        chunk = struct.pack("<HHI", 0x0001, 8, 8)
        data = struct.pack("<HHI", 0x0003, 8, 16) + chunk
        self.assertEqual(tool.axml(data)["chunks"], {"0x1": 1})
        with self.assertRaises(tool.NotThisFormat):
            tool.axml(data + b"\0")

    def test_protobuf_walk(self):
        self.assertEqual(tool.protobuf(b"\x08\x01\x12\x02hi")["records"], 2)
        with self.assertRaises(tool.NotThisFormat):
            tool.protobuf(b"\x12\x09hi")

    def test_il2cpp_resources(self):
        name = b"a.xml"
        header = 4 + 4 + 4 + len(name)
        data = struct.pack("<II", header, 1) + struct.pack("<II", 3, len(name)) + name + b"<x>"
        self.assertEqual(tool.il2cpp_resources(data)["resources"], ["a.xml"])
        bad = struct.pack("<II", header, 1) + struct.pack("<II", 4, len(name)) + name + b"\x7fELF"
        with self.assertRaises(tool.NotThisFormat):
            tool.il2cpp_resources(bad)

    def test_fsb5_and_mp4(self):
        bank = b"FSB5" + struct.pack("<6I", 1, 2, 0, 0, 4, 0) + bytes(32) + b"abcd"
        self.assertEqual(tool.fsb5_banks(bank * 2)["banks"], 2)
        with self.assertRaises(tool.NotThisFormat):
            tool.fsb5_banks(bank + b"x")
        movie = struct.pack(">I4s", 12, b"ftyp") + b"mp42" + struct.pack(">I4s", 8, b"mdat")
        self.assertEqual(tool.mp4(movie)["top_level_boxes"], ["ftyp", "mdat"])

    def test_lz4_block(self):
        # literal "abc", then copy 6 bytes from offset 3
        self.assertEqual(tool.lz4_block(bytes([0x32]) + b"abc" + b"\x03\x00", 9), b"abcabcabc")

    def test_exec_magic_is_never_no_code(self):
        member = {"index": 0, "path": "x.properties", "bytes": 8}
        data = b"\x7fELF=1\n\n"
        import hashlib
        member["sha256"] = hashlib.sha256(data).hexdigest()
        self.assertEqual(tool.triage("base.apk", member, data)["verdict"], "unknown")


@unittest.skipUnless(PINNED, "the three T001 APKs are not all present (git lfs pull)")
class PinnedTests(unittest.TestCase):
    def test_counts_and_outputs(self):
        rows, unityfs = tool.build(ROOT)
        counts, _, _, checks = tool.summarize(rows, unityfs)
        self.assertTrue(checks["counts_all_equal"], checks["counts_equal_proposal"])
        self.assertTrue(checks["entries_reconciled"] and checks["bytes_reconciled"])
        self.assertTrue(all(checks["must_include_present"].values()))
        self.assertEqual(tool.main(["--check"]), 0)
        result = json.loads((ROOT / tool.OUT / "result_187.json").read_text(encoding="utf-8"))
        self.assertFalse(result["queue_modified"])


if __name__ == "__main__":
    unittest.main()
