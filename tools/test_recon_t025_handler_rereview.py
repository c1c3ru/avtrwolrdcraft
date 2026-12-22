"""Tests for tools/recon_t025_handler_rereview.py (#187)."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t025_handler_rereview as tool  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PINNED = all((ROOT / p).is_file() for p in base.PINNED)


class ClaimTests(unittest.TestCase):
    def test_call_pairs_found_anywhere_in_json(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            (folder / "method-contract.json").write_text(json.dumps(
                {"detail": {"calls": [{"site": "0x10", "target": "0x20"}]},
                 "other": [{"call_site": "0x14", "target": "0x30"}, {"site": "x", "target": "0x1"}]}))
            (folder / "rereview_187.json").write_text(json.dumps({"site": "0x99", "target": "0x98"}))
            self.assertEqual(tool.claimed_call_pairs(folder), {(0x10, 0x20), (0x14, 0x30)})


@unittest.skipUnless(PINNED, "pinned IL2CPP inputs not bootstrapped")
class PinnedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        results, cls.summary = tool.build(ROOT)
        cls.by_id = {r["task"][-8:]: r for r in results}

    def test_nine_handlers_all_consistent(self):
        self.assertEqual(self.summary["handlers"], 9)
        self.assertEqual(self.summary["consistent"], 9)

    def test_bodies_from_fde_equal_metadata_windows(self):
        for r in self.by_id.values():
            self.assertTrue(r["checks"]["fde_found"], r["task"])
            self.assertTrue(r["checks"]["body_equals_metadata_window"], r["task"])
            self.assertEqual(r["paths"]["executed_instructions"], r["paths"]["instructions"], r["task"])

    def test_is_about_to_load_scene_flag(self):
        r = self.by_id["0000849b"]
        self.assertEqual(r["this_fields"]["written"], {"0x3a": 1})
        self.assertEqual(r["calls"], [])

    def test_tail_call_handler(self):
        r = self.by_id["00006999"]
        self.assertEqual([(c["kind"], c["name"]) for c in r["calls"]],
                         [("tail", "PWC.AvatarSpeech.AvatarSpeechUIMenu.TrySaveUserDataToFile")])

    def test_kill_area_landing_pads_all_reached(self):
        e = self.by_id["0000784d"]["exception_table"]
        self.assertEqual(len(e["landing_pads"]), 10)
        self.assertEqual(e["landing_pads"], e["landing_pads_reached"])

    def test_outputs_up_to_date(self):
        self.assertEqual(tool.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
