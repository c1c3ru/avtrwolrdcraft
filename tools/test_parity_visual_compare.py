import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image


SCRIPT = Path(__file__).with_name("parity_visual_compare.py")


class VisualComparisonCliTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        original = np.random.default_rng(0).integers(0, 256, (32, 32, 3), dtype=np.uint8)
        repeated = original.copy()
        repeated[16, 16] ^= 1
        changed = original.copy()
        changed[:16, :16] = 255 - changed[:16, :16]
        changed[24:32, 24:32] = 255 - changed[24:32, 24:32]
        self.write_image("original.png", original)
        self.write_image("repeat.png", repeated)
        self.write_image("client.png", changed)
        self.manifest = {
            "scenario": "synthetic",
            "originals": [
                {"image": name, "build": "1.230", "device": "fixture", "state": "entry"}
                for name in ("original.png", "repeat.png")
            ],
            "client": {"image": "client.png", "build": "fixture-client", "device": "fixture", "state": "entry"},
            "regions": {"corner": [0, 0, 16, 16]},
            "masks": [{"rect": [0, 0, 16, 16], "reason": "moving fixture"}],
        }

    def write_image(self, name, pixels):
        Image.fromarray(pixels).save(self.root / name)

    def run_cli(self):
        manifest = self.root / "input.json"
        manifest.write_text(json.dumps(self.manifest), encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(manifest), "--out", str(self.root / "report.json")],
            capture_output=True, text=True, check=False,
        )

    def test_reports_repeat_noise_and_measures_unmasked_regression(self):
        self.manifest["regions"] = {"bottom": [16, 16, 32, 32]}
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        path = self.root / "report.json"
        initial = path.read_bytes()
        report = json.loads(initial)
        self.assertEqual(report["status"], "measurement_only")
        self.assertEqual(len(report["original_vs_original"]), 1)
        self.assertEqual(len(report["original_vs_client"]), 2)
        self.assertEqual(report["original_vs_original"][0]["regions"]["full"]["included_pixels"], 768)
        self.assertAlmostEqual(report["observed_noise"]["full"]["highest_changed_pixel_fraction"], 1/768)
        self.assertAlmostEqual(report["original_vs_client"][0]["regions"]["full"]["changed_pixel_fraction"], 64/768)
        self.assertLess(report["original_vs_client"][0]["regions"]["bottom"]["ssim_luma"], 0.95)
        self.assertGreater(report["original_vs_client"][0]["regions"]["bottom"]["phash_hamming"], 0)
        self.assertEqual(len(report["manifest_sha256"]), 64)
        self.assertEqual(len(report["client"]["sha256"]), 64)
        self.assertEqual(self.run_cli().returncode, 0)
        self.assertEqual(path.read_bytes(), initial)

    def test_ignores_changes_only_in_masked_pixels(self):
        self.manifest.pop("regions")
        with Image.open(self.root / "original.png") as image:
            pixels = np.array(image)
        pixels[:16, :16] ^= 1
        self.write_image("client.png", pixels)
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        score = json.loads((self.root / "report.json").read_bytes())["original_vs_client"][0]["regions"]["full"]
        self.assertEqual(score["ssim_luma"], 1)
        self.assertEqual(score["changed_pixel_fraction"], 0)
        self.assertEqual(score["rgb_mean_absolute_error"], 0)
        self.assertEqual(score["phash_hamming"], 0)

    def test_rejects_incomparable_state_and_resolution(self):
        self.manifest["client"]["state"] = "other"
        result = self.run_cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("same resolution, device and scenario state", result.stderr)
        self.manifest["client"]["state"] = "entry"
        self.write_image("client.png", np.zeros((32, 64, 3), dtype=np.uint8))
        result = self.run_cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("same resolution, device and scenario state", result.stderr)

    def test_rejects_fully_masked_regions_and_uncalibrated_inputs(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("region corner is fully masked", result.stderr)
        self.manifest["originals"].pop()
        result = self.run_cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("at least two", result.stderr)

    def test_rejects_path_aliases_as_separate_original_captures(self):
        self.manifest["originals"][1]["image"] = "./original.png"
        result = self.run_cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("separately recorded", result.stderr)

    def test_rejects_original_captures_from_different_builds(self):
        self.manifest["originals"][1]["build"] = "another-version"
        result = self.run_cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("same original build", result.stderr)


if __name__ == "__main__":
    unittest.main()
