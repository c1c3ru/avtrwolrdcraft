"""Archive regression fixtures: no actual game binaries or Android runtime."""

import contextlib
import io
import json
from pathlib import Path
import struct
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import warnings
from zipfile import ZipFile

from test_verify_android_sbs import BADGING
from verify_android_sbs import main


NATIVE = "lib/arm64-v8a/libil2cpp.so"


def elf_header(machine=183, elf_class=2, encoding=1, kind=3):
    ident = b"\x7fELF" + bytes((elf_class, encoding, 1)) + bytes(9)
    return struct.pack("<16sHHIQQQIHHHHHH", ident, kind, machine,
                       1, 0, 0, 0, 0, 64, 0, 0, 0, 0, 0)


class ArchiveIdentityTests(unittest.TestCase):
    def run_identity(self, library, extra=()):
        with tempfile.TemporaryDirectory() as d:
            apk = Path(d) / "fixture.apk"
            manifest = Path(d) / "SHA256SUMS.txt"
            manifest.write_text("synthetic fixture\n", encoding="utf-8")
            with warnings.catch_warnings():
                warnings.filterwarnings("ignore", message="Duplicate name:")
                with ZipFile(apk, "w") as archive:
                    archive.writestr("AndroidManifest.xml", b"synthetic")
                    archive.writestr(NATIVE, library)
                    for name, data in extra:
                        archive.writestr(name, data)
            args = ["verify_android_sbs", str(apk), "--source-commit",
                    "a" * 40, "--asset-manifest", str(manifest)]
            stdout, stderr = io.StringIO(), io.StringIO()
            code = 0
            with patch("sys.argv", args), patch(
                "verify_android_sbs.subprocess.run",
                return_value=subprocess.CompletedProcess([], 0, BADGING, ""),
            ), contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                try:
                    main()
                except SystemExit as exc:
                    code = exc.code
            return code, stdout.getvalue(), stderr.getvalue()

    def assert_rejected(self, library, extra=(), reason=""):
        code, output, error = self.run_identity(library, extra)
        self.assertEqual(code, 1, "archive should be rejected")
        self.assertEqual(output, "")
        self.assertIn(reason, error)

    def test_accepts_synthetic_arm64_header_with_other_arm64_library(self):
        code, output, error = self.run_identity(
            elf_header(), [("lib/arm64-v8a/libunity.so", elf_header())])
        self.assertEqual(code, 0, error)
        self.assertTrue(json.loads(output)["arm64_il2cpp"])

    def test_rejects_wrong_header_architecture_or_type(self):
        for header in (elf_header(machine=62), elf_header(elf_class=1),
                       elf_header(encoding=2), elf_header(kind=2)):
            with self.subTest(header=header[:20]):
                self.assert_rejected(header, reason="ELF ARM64")

    def test_rejects_truncated_or_non_elf_library(self):
        for header in (b"not an ELF", elf_header()[:40]):
            with self.subTest(header=header):
                self.assert_rejected(header, reason="ELF ARM64")

    def test_rejects_extra_abi_library(self):
        self.assert_rejected(elf_header(),
                             [("lib/x86_64/libunity.so", elf_header(machine=62))],
                             reason="ABI")

    def test_rejects_duplicate_library_entry(self):
        self.assert_rejected(elf_header(), [(NATIVE, elf_header())],
                             reason="duplicad")

    def test_rejects_duplicate_manifest_entry(self):
        self.assert_rejected(elf_header(),
                             [("AndroidManifest.xml", b"other")],
                             reason="duplicad")
