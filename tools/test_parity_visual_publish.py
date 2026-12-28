"""Exercise no-clobber publication and real file-size failure on synthetic captures."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from PIL import Image

import parity_visual_compare as compare

try:
    import resource
    import signal
except ImportError:
    resource = None
    signal = None

SCRIPT = Path(compare.__file__).resolve()


class VisualReportPublicationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        captures = []
        for index in range(3):
            path = self.root / f"capture-{index}.png"
            Image.new("RGB", (16, 16), (index, 30, 60)).save(path)
            captures.append(dict(image=path.name, device="synthetic", state="fixed",
                                 build="original" if index < 2 else "client"))
        self.manifest = self.root / "manifest.json"
        self.manifest.write_text(json.dumps(dict(scenario="synthetic", originals=captures[:2],
                                                 client=captures[2])), encoding="utf-8")
        self.out = self.root / "report.json"
        self.baseline = set(self.root.iterdir())
        self.args = [str(self.manifest), "--out", str(self.out)]

    @unittest.skipUnless(resource is not None and hasattr(signal, "SIGXFSZ"), "requires POSIX file-size limit")
    def test_real_partial_write_failure_leaves_no_report(self):
        # Limit just the child process. Ignore SIGXFSZ so the write raises an
        # OSError after the filesystem writes some bytes; keep our test runner safe.
        code = (
            "import resource,signal,sys; import parity_visual_compare as app; "
            "signal.signal(signal.SIGXFSZ,signal.SIG_IGN); "
            "resource.setrlimit(resource.RLIMIT_FSIZE,(512,512)); "
            "raise SystemExit(app.main(sys.argv[1:]))"
        )
        result = subprocess.run([sys.executable, "-B", "-c", code, *self.args],
                                cwd=SCRIPT.parent, capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("visual comparison not produced", result.stderr)
        self.assertFalse(self.out.exists(), "a partial report was exposed as final")
        self.assertEqual(set(self.root.iterdir()), self.baseline, "staging file leaked")
        # Retry with no imposed resource limit.
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), *self.args],
                                capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(self.out.read_text(encoding="utf-8"))["status"], "measurement_only")

    def test_publish_error_does_not_fall_back_to_direct_write(self):
        with mock.patch.object(compare.os, "link", side_effect=OSError("link unavailable")), \
                contextlib.redirect_stderr(io.StringIO()) as stderr, self.assertRaises(SystemExit) as error:
            compare.main(self.args)
        self.assertEqual(error.exception.code, 2)
        self.assertIn("link unavailable", stderr.getvalue())
        self.assertEqual(set(self.root.iterdir()), self.baseline)

    def test_concurrent_publish_has_one_winner_and_complete_json(self):
        command = [sys.executable, "-B", str(SCRIPT), *self.args]
        children = [subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                    for _ in range(2)]
        try:
            results = [child.communicate(timeout=15) for child in children]
            self.assertEqual(sorted(child.returncode for child in children), [0, 2])
            self.assertTrue(any("already exists" in err for _, err in results))
            report = json.loads(self.out.read_text(encoding="utf-8"))
            self.assertEqual(report["status"], "measurement_only")
            self.assertEqual(set(self.root.iterdir()), self.baseline | {self.out})
        finally:
            for child in children:
                if child.poll() is None:
                    child.kill()
                    child.communicate()
