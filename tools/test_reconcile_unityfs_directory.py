import hashlib
from io import BytesIO
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

import reconcile_unityfs_directory as t


def sample(offset=0):
    payload = b"abcd"
    metadata = (bytes(16) + struct.pack(">IIIHI", 1, 4, 4, 0, 2)
                + struct.pack(">qqI", offset, 2, 0) + b"sample\0"
                + struct.pack(">qqI", 2, 2, 0) + b"sample\0")
    header = b"UnityFS\0" + struct.pack(">I", 7) + b"player\0engine\0"
    start = (len(header) + 20 + 15) & ~15
    header += struct.pack(">qIII", start + len(metadata) + len(payload),
                          len(metadata), len(metadata), 0)
    return header.ljust(start, b"\0") + metadata + payload


class DirectoryTests(unittest.TestCase):
    def test_duplicate_paths_are_distinct_occurrences(self):
        raw = sample()
        report = t.directory(BytesIO(raw), len(raw))
        self.assertEqual(report["duplicate_paths"], ["sample"])
        self.assertEqual([r["index"] for r in report["entries"]], [0, 1])
        self.assertEqual([r["offset"] for r in report["entries"]], [0, 2])

    def test_rejects_out_of_bounds_directory_entry(self):
        raw = sample(offset=4)
        with self.assertRaisesRegex(ValueError, "decoded stream"):
            t.directory(BytesIO(raw), len(raw))

    def test_t013_digest_is_required_for_both_layers(self):
        with TemporaryDirectory() as folder:
            apk, evidence = [Path(folder) / n for n in ("base.apk", "evidence.json")]
            blob = sample()
            with ZipFile(apk, "w") as archive:
                archive.writestr(t.MEMBER, blob)
            actual = apk.read_bytes()
            row = {"name": "base.apk", "status": "inventoried",
                   "expected_bytes": len(actual),
                   "expected_sha256": hashlib.sha256(actual).hexdigest(),
                   "members": [{"path": t.MEMBER, "kind": "unityfs", "index": 0,
                                "bytes": len(blob), "sha256": "wrong"}]}
            evidence.write_text(json.dumps({"apks": [row]}))
            with self.assertRaisesRegex(ValueError, "member hash"):
                t.build(apk, evidence)
            row["members"][0]["sha256"] = hashlib.sha256(blob).hexdigest()
            evidence.write_text(json.dumps({"apks": [row]}))
            self.assertEqual(t.build(apk, evidence)["entry_count"], 2)
            row["expected_sha256"] = "wrong"
            evidence.write_text(json.dumps({"apks": [row]}))
            with self.assertRaisesRegex(ValueError, "APK hash"):
                t.build(apk, evidence)
