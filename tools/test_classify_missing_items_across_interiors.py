import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import classify_missing_items_across_interiors as cmiai


def item(go_id, name, client_index, in_world=True, extra_children=()):
    return {
        "goId": go_id,
        "name": name,
        "name_group": "unique",
        "child_srs": [{"in_world": in_world, "client_index": client_index, "sprite_file": f"{name}.png"}]
        + list(extra_children),
    }


class Build(unittest.TestCase):
    def test_counts_safe_clutter_and_ambiguous_across_two_fixture_interiors(self):
        cause = {
            "items": {
                "fake_a": [item(1, "A", 10), item(2, "B", 10)],  # shared index -> clutter group
                "fake_b": [item(3, "C", 20), item(4, "D", 0, in_world=False)],  # D ambiguous (0 visible)
            }
        }
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            for key in cause["items"]:
                base = Path(tmp) / key
                base.mkdir()
                (base / f"{key}.json").write_text(json.dumps({"renderers": []}))
            original_interiors = cmiai.INTERIORS
            cmiai.INTERIORS = Path(tmp)
            try:
                report = cmiai.build(cause)
            finally:
                cmiai.INTERIORS = original_interiors

        self.assertEqual(report["totals"]["remaining_total"], 4)
        self.assertEqual(report["totals"]["safe_unique_renderer"], 1)  # fake_b's C
        self.assertEqual(report["totals"]["shared_renderer_clutter_items"], 2)  # fake_a's A+B
        self.assertEqual(report["totals"]["shared_renderer_clutter_groups"], 1)
        self.assertEqual(report["totals"]["ambiguous_visible_children"], 1)  # fake_b's D
        self.assertEqual(report["by_interior"]["fake_a"]["shared_renderer_clutter_groups"], 1)
        self.assertEqual(report["by_interior"]["fake_b"]["safe_unique_renderer"], 1)
        self.assertEqual(report["totals"]["shared_with_non_candidate"], 0)


class RealMissingItemsCauseData(unittest.TestCase):
    """Pins the cross-interior classification against the real committed data."""

    def test_matches_the_real_44_interiors(self):
        cause = json.loads((cmiai.ROOT / "out/recon/missing_items_cause.json").read_text())
        report = cmiai.build(cause)

        self.assertEqual(len(report["by_interior"]), 44)
        t = report["totals"]
        self.assertEqual(t["remaining_total"], 676)
        self.assertEqual(t["safe_unique_renderer"], 427)
        self.assertEqual(t["shared_with_non_candidate"], 5)
        self.assertEqual(report["by_interior"]["school_t1s2"]["shared_with_non_candidate"], 3)
        self.assertEqual(report["by_interior"]["supermarket_z1b4"]["shared_with_non_candidate"], 2)
        self.assertEqual(t["remaining_total"], t["safe_unique_renderer"] +
                         t["shared_renderer_clutter_items"] + t["ambiguous_visible_children"] +
                         t["shared_with_non_candidate"])
        self.assertEqual(t["shared_renderer_clutter_items"], 63)
        self.assertEqual(t["shared_renderer_clutter_groups"], 19)
        self.assertEqual(t["ambiguous_visible_children"], 181)

    def test_cabin_entry_reflects_the_pilots_two_already_resolved_items(self):
        cause = json.loads((cmiai.ROOT / "out/recon/missing_items_cause.json").read_text())
        report = cmiai.build(cause)
        cabin = report["by_interior"]["cabin"]
        self.assertEqual(cabin["resolved_by_pilot"], [914, 979])

    def test_output_file_matches_a_fresh_run(self):
        cause = json.loads((cmiai.ROOT / "out/recon/missing_items_cause.json").read_text())
        saved = json.loads(
            (cmiai.ROOT / "out/recon/missing_items_classification_all_interiors.json").read_text()
        )
        self.assertEqual(saved, cmiai.build(cause))


if __name__ == "__main__":
    unittest.main()
