import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

import reconcile_datapack_paths as t
from test_reconcile_unityfs_directory import sample


def external(paths):
    return {"by_status": {"not_in_this_directory": len(paths)},
            "files": [{"path": "base", "externals": [
                {"file_id": i, "path": path, "guid_hex": None,
                 "status": "not_in_this_directory"}
                for i, path in enumerate(paths, 1)
            ]}]}


class DatapackTests(unittest.TestCase):
    def test_exact_occurrences_and_duplicate_candidates(self):
        report = t.reconcile([{"path": "a", "index": 0}, {"path": "a", "index": 1},
                              {"path": "folder/b", "index": 2}],
                             external(["a", "a", "folder/b", "b", "A"]))
        self.assertEqual((report["occurrences"], report["distinct_paths"]), (5, 4))
        self.assertEqual(report["by_status"], {"ambiguous_exact_path": 2,
                                              "unique_exact_path": 1,
                                              "no_exact_path": 2})
        self.assertEqual(report["rows"][1]["datapack_indices"], [0, 1])

    def test_rejects_inconsistent_external_count(self):
        evidence = external(["a"])
        evidence["by_status"]["not_in_this_directory"] = 2
        with self.assertRaisesRegex(ValueError, "occurrence count"):
            t.reconcile([], evidence)

    def test_verified_split_integration_and_base_link(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            apk, evidence, base, externals = (root / n for n in ("apk", "t013", "base", "refs"))
            member = sample()
            with ZipFile(apk, "w") as z:
                z.writestr(t.MEMBER, member)
            def sha(raw):
                return hashlib.sha256(raw).hexdigest()
            evidence.write_text(json.dumps({"apks": [{
                "name": t.APK, "status": "inventoried", "expected_bytes": apk.stat().st_size,
                "expected_sha256": sha(apk.read_bytes()), "members": [{
                    "kind": "unityfs", "path": t.MEMBER, "index": 0, "bytes": len(member),
                    "sha256": sha(member),
                }],
            }]}))
            base.write_text(json.dumps({"member": {"sha256": "base-member"}}))
            refs = dict(external(["sample"]), member_sha256="base-member",
                        t014_report_sha256=sha(base.read_bytes()))
            externals.write_text(json.dumps(refs))
            result = t.build(apk, evidence, base, externals)
            self.assertEqual(result["entry_count"], 2)
            self.assertEqual(result["base_external_crosswalk"]["by_status"],
                             {"ambiguous_exact_path": 1})
            base.write_text("{}")
            with self.assertRaisesRegex(ValueError, "does not match"):
                t.build(apk, evidence, base, externals)
