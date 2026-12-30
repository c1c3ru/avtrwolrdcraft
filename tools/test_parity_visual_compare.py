import hashlib
import json
import os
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

    def run_cli(self, *options, output="report.json"):
        manifest = self.root / "input.json"
        manifest.write_text(json.dumps(self.manifest), encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(manifest), "--out", str(self.root / output), *options],
            capture_output=True, text=True, check=False,
        )

    def enable_provenance(self):
        self.manifest["schema_version"] = 2
        apk = self.root / "client.apk"
        apk.write_bytes(b"APK digest fixture; not an APK")
        for index, capture in enumerate([*self.manifest["originals"], self.manifest["client"]]):
            capture.update(
                session_id=f"session-{index}", display_profile="portrait-60hz",
                image_sha256=hashlib.sha256((self.root / capture["image"]).read_bytes()).hexdigest(),
                apk_sha256="a" * 64,
            )
        self.manifest["client"].update(
            apk=apk.name, apk_sha256=hashlib.sha256(apk.read_bytes()).hexdigest(),
            source_commit="b" * 40,
        )

    def test_verified_manifest_accepts_identical_png_bytes_in_distinct_declared_sessions(self):
        self.manifest.pop("regions")
        (self.root / "repeat.png").write_bytes((self.root / "original.png").read_bytes())
        self.enable_provenance()
        result = self.run_cli("--require-provenance")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads((self.root / "report.json").read_bytes())
        self.assertEqual(report["schema_version"], 2)
        self.assertEqual(report["status"], "measurement_only")
        self.assertEqual(report["client"]["apk_sha256"], self.manifest["client"]["apk_sha256"])
        self.assertEqual(report["client"]["source_commit"], "b" * 40)
        self.assertEqual(report["originals"][1]["session_id"], "session-1")

    def test_rejects_original_apk_reused_as_client_even_with_distinct_captures(self):
        self.manifest.pop("regions")
        self.enable_provenance()
        # The client file exists and its digest is correct, but the operator
        # declares exactly the same APK for both original calibration runs.
        # Different case, labels and session IDs cannot make it a client build.
        for capture in self.manifest["originals"]:
            capture["apk_sha256"] = self.manifest["client"]["apk_sha256"].upper()
        for options, output in (((), "implicit.json"), (("--require-provenance",), "strict.json")):
            with self.subTest(options=options):
                result = self.run_cli(*options, output=output)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn("client APK digest must differ from original", result.stderr)
                self.assertFalse((self.root / output).exists())

    def test_rejects_hardlink_between_original_captures(self):
        self.manifest.pop("regions")
        (self.root / "repeat.png").unlink()
        os.link(self.root / "original.png", self.root / "repeat.png")
        result = self.run_cli()
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("separately recorded original captures", result.stderr)
        self.assertFalse((self.root / "report.json").exists())

    def test_rejects_client_hardlink_even_with_distinct_declared_sessions(self):
        self.manifest.pop("regions")
        (self.root / "client.png").unlink()
        os.link(self.root / "original.png", self.root / "client.png")
        self.enable_provenance()
        result = self.run_cli("--require-provenance")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("client and original captures", result.stderr)
        self.assertFalse((self.root / "report.json").exists())

    def test_strict_mode_rejects_legacy_and_unsupported_manifest_versions(self):
        for version in (1, 3, True):
            with self.subTest(version=version):
                self.manifest["schema_version"] = version
                result = self.run_cli("--require-provenance")
                self.assertEqual(result.returncode, 2)
                self.assertIn("schema_version", result.stderr)
        self.assertFalse((self.root / "report.json").exists())

    def test_rejects_reused_session_or_mismatched_display_profile(self):
        for field, value, expected in (
            ("session_id", "session-0", "distinct session_id"),
            ("display_profile", "landscape-60hz", "same display_profile"),
            ("source_commit", "main", "source_commit"),
        ):
            with self.subTest(field=field):
                self.enable_provenance()
                self.manifest["client"][field] = value
                result = self.run_cli()
                self.assertEqual(result.returncode, 2)
                self.assertIn(expected, result.stderr)

    def test_rejects_wrong_image_original_build_digest_or_tampered_apk(self):
        for field, value, expected in (
            ("image_sha256", "c" * 64, "image_sha256 mismatch"),
            ("apk_sha256", "c" * 64, "same original APK digest"),
        ):
            with self.subTest(field=field):
                self.enable_provenance()
                self.manifest["originals"][1][field] = value
                result = self.run_cli()
                self.assertEqual(result.returncode, 2)
                self.assertIn(expected, result.stderr)
        self.enable_provenance()
        (self.root / "client.apk").write_bytes(b"different bytes")
        result = self.run_cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("client APK digest mismatch", result.stderr)
        self.assertFalse((self.root / "report.json").exists())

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
        self.assertEqual(self.run_cli(output="repeat-report.json").returncode, 0)
        self.assertEqual((self.root / "repeat-report.json").read_bytes(), initial)

    def test_refuses_to_replace_report_or_input_evidence(self):
        self.manifest.pop("regions")
        self.enable_provenance()
        for name in ("report.json", "original.png", "input.json", "client.apk"):
            with self.subTest(output=name):
                path = self.root / name
                if not path.exists():
                    if name == "input.json":
                        path.write_text(json.dumps(self.manifest), encoding="utf-8")
                    else:
                        path.write_bytes(b"previous report")
                original = path.read_bytes()
                result = self.run_cli("--require-provenance", output=name)
                actual = path.read_bytes()
                path.write_bytes(original)
                self.assertEqual(result.returncode, 2)
                self.assertIn("already exists", result.stderr)
                self.assertEqual(actual, original)

    def test_refuses_output_symlink_even_with_missing_target(self):
        self.manifest.pop("regions")
        target = self.root / "missing.json"
        (self.root / "alias.json").symlink_to(target)
        result = self.run_cli(output="alias.json")
        self.assertEqual(result.returncode, 2)
        self.assertIn("already exists", result.stderr)
        self.assertFalse(target.exists())
        self.assertTrue((self.root / "alias.json").is_symlink())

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
