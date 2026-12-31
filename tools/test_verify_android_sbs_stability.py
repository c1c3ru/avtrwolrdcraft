"""Synthetic evidence controls: the hash must describe the bytes examined."""

import contextlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from test_verify_android_sbs import BADGING
from test_verify_android_sbs_archive import elf_header, NATIVE
from verify_android_sbs import main, sha256


class EvidenceStabilityTests(unittest.TestCase):
    def run_identity(self, mutate):
        with tempfile.TemporaryDirectory() as d:
            apk = Path(d) / "fixture.apk"
            manifest = Path(d) / "SHA256SUMS.txt"
            with ZipFile(apk, "w") as archive:
                archive.writestr("AndroidManifest.xml", b"synthetic")
                archive.writestr(NATIVE, elf_header())
            manifest.write_text("synthetic fixture\n", encoding="utf-8")
            expected = (sha256(apk), apk.stat().st_size, sha256(manifest))
            args = ["verify_android_sbs", str(apk), "--source-commit",
                    "a" * 40, "--asset-manifest", str(manifest)]

            def badging(*args, **kwargs):
                mutate(apk, manifest)
                return subprocess.CompletedProcess([], 0, BADGING, "")

            stdout, stderr = io.StringIO(), io.StringIO()
            code = 0
            with patch("sys.argv", args), patch("verify_android_sbs.subprocess.run", side_effect=badging), \
                    contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                try:
                    main()
                except SystemExit as exc:
                    code = exc.code
            return code, stdout.getvalue(), stderr.getvalue(), expected

    def test_unchanged_inputs_report_the_examined_hashes(self):
        code, output, error, expected = self.run_identity(lambda apk, manifest: None)
        self.assertEqual(code, 0, error)
        evidence = json.loads(output)
        self.assertEqual((evidence["apk_sha256"], evidence["apk_bytes"],
                          evidence["asset_manifest_sha256"]), expected)

    def test_rejects_replaced_apk_even_if_size_is_unchanged(self):
        def mutate(apk, manifest):
            data = apk.read_bytes()
            apk.write_bytes(b"X" * len(data))
        code, output, error, _ = self.run_identity(mutate)
        self.assertEqual(code, 1)
        self.assertEqual(output, "")
        self.assertIn("APK alterado", error)

    def test_rejects_replaced_manifest_even_if_size_is_unchanged(self):
        def mutate(apk, manifest):
            data = manifest.read_bytes()
            manifest.write_bytes(b"X" * len(data))
        code, output, error, _ = self.run_identity(mutate)
        self.assertEqual(code, 1)
        self.assertEqual(output, "")
        self.assertIn("manifesto de assets alterado", error)
