import json
import unittest
from pathlib import Path

from interior_item_pilot import resolve
from parity_scenarios import grade_items
from mark_interior_items import client_markers

ROOT = Path(__file__).resolve().parents[1]
CABIN = ROOT / "client/AvatarWorldClient/Assets/Resources/Interiors/cabin"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


class CabinItemPilot(unittest.TestCase):
    def setUp(self):
        self.renderers = load(CABIN / "cabin.json")["renderers"]
        self.markers = load(CABIN / "cabin_items.json")
        self.contract = load(ROOT / "reports/parity/scenarios/cabin.json")

    def test_maps_exactly_two_original_items_not_their_container(self):
        self.assertEqual(resolve("cabin", self.renderers), {914: 250, 979: 247})
        for index in (247, 250):
            self.assertTrue((CABIN / "sprites" / (self.renderers[index]["sprite"] + ".png")).is_file())

    def test_resolves_after_reordering(self):
        n = len(self.renderers)
        self.assertEqual(resolve("cabin", self.renderers[::-1]), {914: n - 251, 979: n - 248})

    def test_rejects_ambiguous_renderer(self):
        with self.assertRaisesRegex(ValueError, "914"):
            resolve("cabin", self.renderers + [self.renderers[250]])

    def test_rejects_invisible_or_missing_renderer(self):
        invisible = list(self.renderers)
        invisible[250] = {**invisible[250], "color": [1, 1, 1, 0]}
        for invalid in (invisible, self.renderers[:250] + self.renderers[251:]):
            with self.subTest(length=len(invalid)), self.assertRaisesRegex(ValueError, "914"):
                resolve("cabin", invalid)

    def test_rejects_claimed_renderer(self):
        with self.assertRaisesRegex(ValueError, "914"):
            resolve("cabin", self.renderers, {250})

    def test_does_not_apply_to_other_interiors(self):
        self.assertEqual(resolve("bakery_build_t1s3", []), {})

    def test_live_d4_improves_only_for_pilot(self):
        pilot = resolve("cabin", self.renderers)
        prior_markers = {**self.markers, "items": [i for i in self.markers["items"] if i not in pilot.values()]}
        prior_contract = {**self.contract, "items": [
            {**item, "client_renderer_index": None} if item["id"] in pilot else item
            for item in self.contract["items"]
        ]}
        before = grade_items(prior_contract, prior_markers)
        after = grade_items(self.contract, self.markers)
        self.assertEqual((before["client_total"], before["contract_total"], len(before["missing"])), (90, 134, 44))
        self.assertEqual((after["client_total"], after["contract_total"], len(after["missing"])), (92, 134, 42))
        self.assertEqual(set(before["missing"]) - set(after["missing"]), pilot.keys())
        self.assertEqual(after["extra"], [])
        self.assertEqual(after["state"], "red")

    def test_marker_generation_uses_pilot_without_changing_legacy_or_spots(self):
        rows = [{**self.renderers[47], "go_id": 1}, {**self.renderers[48], "go_id": 2}]
        self.assertEqual(client_markers("cabin", self.renderers, rows, {1}, {1, 2}),
                         {"items": [47, 247, 250], "spots": [48]})
        self.assertEqual(client_markers("other", self.renderers, rows, {1}, {1, 2}),
                         {"items": [47], "spots": [48]})
        with self.assertRaisesRegex(ValueError, "979"):
            client_markers("cabin", self.renderers, [{**self.renderers[247], "go_id": 3}], set(), {3})
