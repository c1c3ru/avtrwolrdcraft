import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import classify_cabin_missing_items as ccmi

RESOLVED = {914, 979}


class VisibleChildren(unittest.TestCase):
    def test_counts_only_in_world_children(self):
        item = {"child_srs": [{"in_world": True}, {"in_world": False}, {"in_world": True}]}
        self.assertEqual(len(ccmi.visible_children(item)), 2)


class Classify(unittest.TestCase):
    def test_distinct_client_index_is_safe_unique_renderer(self):
        items = [
            {"goId": 1, "name": "Carrot (1)", "name_group": "numbered_duplicate",
             "child_srs": [{"in_world": True, "client_index": 10, "sprite_file": "carrot.png"}]},
            {"goId": 2, "name": "Carrot (2)", "name_group": "numbered_duplicate",
             "child_srs": [{"in_world": True, "client_index": 11, "sprite_file": "carrot.png"}]},
        ]
        result = ccmi.classify(items, resolved_ids=set())
        self.assertEqual([e["goId"] for e in result["safe_unique_renderer"]], [1, 2])
        self.assertEqual(result["shared_renderer_clutter"], {})

    def test_shared_client_index_is_clutter_not_safe(self):
        items = [
            {"goId": 1, "name": "Fork (1)", "name_group": "numbered_duplicate",
             "child_srs": [{"in_world": True, "client_index": 5, "sprite_file": "fork.png"}]},
            {"goId": 2, "name": "Fork (2)", "name_group": "numbered_duplicate",
             "child_srs": [{"in_world": True, "client_index": 5, "sprite_file": "fork.png"}]},
        ]
        result = ccmi.classify(items, resolved_ids=set())
        self.assertEqual(result["safe_unique_renderer"], [])
        self.assertEqual([e["goId"] for e in result["shared_renderer_clutter"]["5"]], [1, 2])

    def test_single_child_overlapping_multi_child_is_not_exclusive(self):
        a = {"goId": 1, "name": "Umbrella", "name_group": "unique",
             "child_srs": [{"in_world": True, "client_index": 7, "sprite_file": "a.png"}]}
        b = {"goId": 2, "name": "Stand", "name_group": "unique",
             "child_srs": [{"in_world": True, "client_index": 7, "sprite_file": "a.png"},
                           {"in_world": True, "client_index": 8, "sprite_file": "b.png"}]}
        result = ccmi.classify([a, b], resolved_ids=set())
        self.assertEqual(result["safe_unique_renderer"], [])
        self.assertEqual(result["shared_renderer_clutter"], {})
        self.assertEqual([(e["goId"], e["other_go_ids"]) for e in
                          result["shared_with_non_candidate"]], [(1, [2])])
        self.assertEqual([e["goId"] for e in result["ambiguous_visible_children"]], [2])

    def test_single_child_overlapping_resolved_item_is_not_exclusive(self):
        items = [{"goId": i, "name": str(i), "name_group": "unique",
                  "child_srs": [{"in_world": True, "client_index": 5, "sprite_file": "a.png"}]}
                 for i in (1, 2, 3)]
        result = ccmi.classify(items, resolved_ids={3})
        self.assertEqual(result["safe_unique_renderer"], [])
        self.assertEqual(result["shared_renderer_clutter"], {})
        self.assertEqual([(e["goId"], e["other_go_ids"]) for e in
                          result["shared_with_non_candidate"]], [(1, [3]), (2, [3])])

    def test_nonvisible_child_does_not_block_exclusivity(self):
        items = [{"goId": i, "name": str(i), "name_group": "unique",
                  "child_srs": [{"in_world": i == 1, "client_index": 5, "sprite_file": "a.png"}]}
                 for i in (1, 2)]
        result = ccmi.classify(items, resolved_ids=set())
        self.assertEqual([e["goId"] for e in result["safe_unique_renderer"]], [1])
        self.assertEqual(result["shared_with_non_candidate"], [])

    def test_item_without_exactly_one_visible_child_is_ambiguous(self):
        items = [
            {"goId": 1, "name": "Bucket", "name_group": "unique",
             "child_srs": [{"in_world": True, "client_index": 1, "sprite_file": "a.png"},
                            {"in_world": True, "client_index": 2, "sprite_file": "b.png"}]},
            {"goId": 2, "name": "Hidden", "name_group": "unique",
             "child_srs": [{"in_world": False, "client_index": 3, "sprite_file": "c.png"}]},
        ]
        result = ccmi.classify(items, resolved_ids=set())
        self.assertEqual(result["safe_unique_renderer"], [])
        self.assertEqual(result["shared_renderer_clutter"], {})
        self.assertEqual({e["goId"]: e["visible_children"] for e in result["ambiguous_visible_children"]},
                          {1: 2, 2: 0})

    def test_resolved_ids_are_excluded_from_every_bucket(self):
        items = [{"goId": 914, "name": "Food_Spaghetti_Box", "name_group": "unique",
                   "child_srs": [{"in_world": True, "client_index": 250, "sprite_file": "x.png"}]}]
        result = ccmi.classify(items, resolved_ids={914})
        self.assertEqual(result, {"safe_unique_renderer": [], "shared_renderer_clutter": {},
                                   "ambiguous_visible_children": [], "shared_with_non_candidate": []})


class RealCabinData(unittest.TestCase):
    """Pins the classification against the real committed cabin evidence and the live pilot."""

    def test_matches_the_15_safe_and_9_clutter_groups_found_by_static_analysis(self):
        renderers = json.loads((ccmi.CABIN / "cabin.json").read_text())["renderers"]
        from interior_item_pilot import resolve
        resolved_ids = set(resolve("cabin", renderers))
        self.assertEqual(resolved_ids, RESOLVED)

        cause = json.loads((ccmi.ROOT / "out/recon/missing_items_cause.json").read_text())
        cabin_items = cause["items"]["cabin"]
        self.assertEqual(len(cabin_items), 44)
        result = ccmi.classify(cabin_items, resolved_ids)

        self.assertEqual(result["ambiguous_visible_children"], [])
        self.assertEqual(result["shared_with_non_candidate"], [])
        self.assertEqual(len(result["safe_unique_renderer"]), 15)
        self.assertEqual(len(result["shared_renderer_clutter"]), 9)
        clutter_items = sum(len(v) for v in result["shared_renderer_clutter"].values())
        self.assertEqual(clutter_items, 27)
        self.assertEqual(len(result["safe_unique_renderer"]) + clutter_items, 42)

        # Every clutter group has exactly 3 LevelItems sharing one renderer (Fork/Spoon/Knife
        # drawers), never a single safe item misclassified as clutter.
        for group in result["shared_renderer_clutter"].values():
            self.assertEqual(len(group), 3)
            self.assertEqual(len({e["sprite"] for e in group}), 1)

        safe_names = {e["name"] for e in result["safe_unique_renderer"]}
        self.assertIn("Backpack_01_Z2B5L1", safe_names)
        self.assertIn("Food_Cucumber (1)", safe_names)
        clutter_names = {e["name"] for group in result["shared_renderer_clutter"].values() for e in group}
        self.assertTrue(all(name.startswith(("Fork_", "Spoon_", "Knife_")) for name in clutter_names))

    def test_output_file_matches_a_fresh_run(self):
        saved = json.loads((ccmi.ROOT / "out/recon/cabin_missing_items_classification.json").read_text())
        renderers = json.loads((ccmi.CABIN / "cabin.json").read_text())["renderers"]
        from interior_item_pilot import resolve
        resolved_ids = set(resolve("cabin", renderers))
        cause = json.loads((ccmi.ROOT / "out/recon/missing_items_cause.json").read_text())
        fresh = ccmi.classify(cause["items"]["cabin"], resolved_ids)
        self.assertEqual(saved["resolved_by_pilot"], sorted(resolved_ids))
        self.assertEqual(saved["remaining_total"], 42)
        self.assertEqual(saved["safe_unique_renderer"], fresh["safe_unique_renderer"])
        self.assertEqual(saved["shared_renderer_clutter"], fresh["shared_renderer_clutter"])
        self.assertEqual(saved["ambiguous_visible_children"], fresh["ambiguous_visible_children"])
        self.assertEqual(saved["shared_with_non_candidate"], fresh["shared_with_non_candidate"])


if __name__ == "__main__":
    unittest.main()
