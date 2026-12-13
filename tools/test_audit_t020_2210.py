import hashlib
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

from audit_t020_2210 import verify_pair


class PairTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.apks = {}
        self.inputs = {}
        for name in ("metadata", "native"):
            apk = self.root / (name + ".apk")
            data = name.encode()
            with zipfile.ZipFile(apk, "w") as archive:
                archive.writestr(name, data)
            (self.root / name).write_bytes(data)
            self.apks[str(apk)] = dict(package=dict(name="demo", versionCode="1"),
                                       sha256=hashlib.sha256(apk.read_bytes()).hexdigest())
            self.inputs[name] = dict(apk=str(apk), member=name, sha256=hashlib.sha256(data).hexdigest())

    def test_pair_and_local_substitution(self):
        self.assertEqual(verify_pair(self.apks, self.inputs, self.root)[1], b"metadata")
        (self.root / "native").write_bytes(b"other")
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            verify_pair(self.apks, self.inputs, self.root)

    def test_split_version(self):
        self.apks[self.inputs["native"]["apk"]]["package"]["versionCode"] = "2"
        with self.assertRaisesRegex(ValueError, "Package/version mismatch"):
            verify_pair(self.apks, self.inputs, self.root)

    def test_apk_changed(self):
        Path(self.inputs["metadata"]["apk"]).write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            verify_pair(self.apks, self.inputs, self.root)

    def test_report(self):
        result = json.loads(Path("reports/recon/audit_t020_2210.json").read_text())
        self.assertEqual((result["revision"], result["accepted"]), (2210, 106))
        self.assertEqual(len({r["class_name"] for r in result["blocked"]}), 20)
        self.assertEqual(result["declared_errors"], 24)
        self.assertFalse(any(r["exact_type_present"] for r in result["blocked"]))
