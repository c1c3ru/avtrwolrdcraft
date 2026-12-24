"""Host gate controls; temporary synthetic projects never change real tests."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class GovernanceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shutil.copytree(ROOT / ".agent", self.root / ".agent", ignore=shutil.ignore_patterns("logs"))
        self.env = dict(os.environ)
        self.env.pop("GOVERNED_AGENT_OVERRIDE_REASON", None)
        self.tools = self.root / "tools"
        self.tools.mkdir()
        (self.tools / "csharp_harness").mkdir()
        (self.tools / "csharp_harness/Harness.csproj").touch()
        (self.tools / "test_recon_queue.py").write_text(
            "import unittest\nclass Sample(unittest.TestCase):\n def test_ok(self): self.assertTrue(True)\n")
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.env["PATH"] = str(self.bin) + os.pathsep + self.env["PATH"]
        self.dotnet("exit 0")

    def dotnet(self, body):
        p = self.bin / "dotnet"
        p.write_text("#!/bin/sh\n" + body + "\n")
        p.chmod(0o755)

    def hook(self, name, *args):
        return subprocess.run(["bash", str(self.root / ".agent/hooks" / name), *args],
                              cwd=self.root, env=self.env, text=True, capture_output=True)

    def gate(self):
        return self.hook("end-of-turn-tests.sh")

    def test_python_test_protected(self):
        self.assertEqual(self.hook("block-test-edit.sh", "tools/test_recon_queue.py").returncode, 2)

    def test_csharp_test_protected(self):
        self.assertEqual(self.hook("block-test-edit.sh", "client/Assets/Tests/EditMode/FooTests.cs").returncode, 2)

    def test_source_allowed(self):
        self.assertEqual(self.hook("block-test-edit.sh", "tools/recon_queue.py").returncode, 0)

    def test_python_failure_blocks(self):
        (self.tools / "test_recon_queue.py").write_text(
            "import unittest\nclass Sample(unittest.TestCase):\n def test_bad(self): self.fail('negative control')\n")
        result = self.gate()
        self.assertNotEqual(result.returncode, 0, result.stderr)
        self.assertIn("negative control", result.stderr)

    def test_dotnet_failure_blocks(self):
        self.dotnet('if [ "$1" = build ]; then exit 0; fi; echo harness-failure; exit 1')
        result = self.gate()
        self.assertNotEqual(result.returncode, 0, result.stderr)
        self.assertIn("harness-failure", result.stderr)

    def test_empty_suite_blocks(self):
        (self.tools / "test_recon_queue.py").write_text("# no tests\n")
        self.assertNotEqual(self.gate().returncode, 0)

    def test_success_requires_both_suites(self):
        self.dotnet('echo "$@" >> dotnet.calls; if [ "$1" != build ]; then echo "55 passed, 0 failed"; fi')
        result = self.gate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("build", (self.root / "dotnet.calls").read_text())
        self.assertIn("Harness.dll", (self.root / "dotnet.calls").read_text())

    def test_missing_harness_blocks(self):
        (self.tools / "csharp_harness/Harness.csproj").unlink()
        self.assertNotEqual(self.gate().returncode, 0)

    def test_missing_dotnet_blocks(self):
        (self.bin / "dotnet").unlink()
        # Isolate PATH to guarantee a missing runner, including on CI.
        for name in ("bash", "dirname", "mkdir", "timeout", "date", "python3"):
            target = shutil.which(name)
            if target:
                (self.bin / name).symlink_to(target)
        self.env["PATH"] = str(self.bin)
        result = self.gate()
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn(".NET SDK ausente", result.stderr)

    def test_empty_harness_result_blocks(self):
        self.dotnet('if [ "$1" != build ]; then echo "0 passed, 0 failed"; fi')
        self.assertEqual(self.gate().returncode, 2)

    def test_timeout_blocks(self):
        self.dotnet('sleep 2')
        result = self.hook("end-of-turn-tests.sh", "--timeout", "0.1")
        self.assertEqual(result.returncode, 2, result.stderr)
