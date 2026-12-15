from hashlib import sha256
from pathlib import Path
import json
import tempfile
import unittest
from unittest.mock import patch
from zipfile import BadZipFile, ZIP_DEFLATED, ZipFile

import reconcile_apk_members as t


class InventoryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.apk = self.root / t.APK_NAMES[0]
        with ZipFile(self.apk, "w", ZIP_DEFLATED) as z:
            z.writestr("assets/", b"")
            z.writestr("assets/bundle", b"UnityFS\0example")
            with self.assertWarnsRegex(UserWarning, "Duplicate name"):
                z.writestr("assets/bundle", b"unclassified")
            z.writestr("copy", b"UnityFS\0example")
        data = self.apk.read_bytes()
        self.expected = {"path": f"assets/{self.apk.name}", "sha256": sha256(data).hexdigest(),
                         "bytes": len(data), "member_count": 4}
        self.baseline = self.root / "baseline.json"
        self.stats = [self.expected] + [{**self.expected, "path": f"assets/{name}"}
                                       for name in t.APK_NAMES[1:]]
        self.baseline.write_text(json.dumps({"apks": self.stats}))

    def test_duplicate_paths_are_separate_and_payload_groups_use_indexes(self):
        report = t.build(self.baseline, self.root)
        self.assertEqual(report["expected_zip_entries"], 12)
        self.assertEqual(report["inventoried_zip_entries"], 4)
        self.assertEqual(report["entry_kinds"], {"directory": 1, "unityfs": 2, "unknown": 1})
        first = report["apks"][0]
        self.assertEqual(first["duplicate_paths"], ["assets/bundle"])
        self.assertEqual(first["members"][2]["sha256"], sha256(b"unclassified").hexdigest())
        self.assertEqual(list(report["duplicate_payloads"].values()),
                         [[[self.apk.name, 1], [self.apk.name, 3]]])

    def test_pointer_differs_from_materialized_payload(self):
        pointer = t.LFS_HEADER + f"oid sha256:{self.expected['sha256']}\nsize {self.expected['bytes']}\n".encode()
        self.apk.write_bytes(pointer)
        self.assertEqual(t.inspect_apk(self.apk, self.expected)["status"], "lfs_payload_missing")
        self.apk.write_bytes(pointer.replace(b"size ", b"size 1"))
        self.assertEqual(t.inspect_apk(self.apk, self.expected)["status"],
                         "lfs_pointer_not_matching_baseline")

    def test_wrong_hash_does_not_open_archive(self):
        with patch.object(t, "ZipFile", side_effect=AssertionError):
            self.apk.write_bytes(self.apk.read_bytes() + b"\0")
            self.assertEqual(t.inspect_apk(self.apk, self.expected)["status"],
                             "bytes_not_matching_baseline")

    def test_corrupt_member_cannot_be_listed_even_with_matching_apk_hash(self):
        corrupt = self.root / "corrupt.apk"
        with ZipFile(corrupt, "w") as z:
            z.writestr("member", b"payload")
        data = corrupt.read_bytes().replace(b"payload", b"qayload", 1)
        corrupt.write_bytes(data)
        expected = {**self.expected, "sha256": sha256(data).hexdigest(), "bytes": len(data)}
        with self.assertRaisesRegex(BadZipFile, "Bad CRC"):
            t.inspect_apk(corrupt, expected)

    def test_wrong_denominator_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "entry count"):
            t.inspect_apk(self.apk, {**self.expected, "member_count": 3})

    def test_ambiguous_baseline_is_rejected(self):
        self.baseline.write_text(json.dumps({"apks": self.stats + self.stats[:1]}))
        with self.assertRaisesRegex(ValueError, "one T001 record"):
            t.build(self.baseline, self.root)

    def test_check_and_require_all(self):
        out = self.root / "report.json"
        args = ["--baseline", str(self.baseline), "--apk-dir", str(self.root), "--output", str(out)]
        self.assertEqual(t.main(args), 0)
        self.assertEqual(t.main(args + ["--check"]), 0)
        with patch("sys.stderr"):
            self.assertEqual(t.main(args + ["--require-all"]), 1)
            out.write_text("{}")
            self.assertEqual(t.main(args + ["--check"]), 1)

    def test_names_alone_are_not_format_evidence(self):
        self.assertEqual(t.kind("bundle.unity3d", b"not UnityFS"), "unknown")
        self.assertEqual(t.kind("libil2cpp.so", b"bad header"), "unknown")
        self.assertEqual(t.kind("anything", bytes.fromhex("af1bb1fa")), "il2cpp_metadata")


if __name__ == "__main__":
    unittest.main()
