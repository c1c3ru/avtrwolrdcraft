"""Testes da causa comprovada dos itens "missing" de D4 (issue #104, plano seção 15).

Unitários (regra de causa) + testes com o DADO REAL (sem dado = falha, não skip): as duas vias
independentes (via 1 = JSONs do pipeline do cliente; via 2 = binário da cena via UnityPy, arquivo
out/recon/missing_items_cause_unitypy.json) têm de concordar item a item.
"""
import collections
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import classify_missing_items_cause as cmc

ROOT = Path(__file__).resolve().parent.parent


def sr(go_id=10, enabled=True, sprite=5, alpha=1.0, in_world=True, client_index=7):
    return {"go_id": go_id, "go": "Sprite", "enabled": enabled, "sprite_path_id": sprite, "alpha": alpha,
            "in_world": in_world, "client_index": client_index}


class CauseFromEvidence(unittest.TestCase):
    def ev(self, **kw):
        base = {"name": "Torch_Z2B5L1", "levelitem_enabled": True, "own_sr": [], "child_srs": [], "marked": False}
        base.update(kw)
        return base

    def test_child_sprite_in_client_is_not_marked_and_should_drag(self):
        e = self.ev(child_srs=[sr()])
        self.assertEqual(cmc.cause_from_evidence(e), "child_sprite_not_marked")
        self.assertTrue(cmc.should_drag(e))

    def test_child_sprite_absent_from_client(self):
        e = self.ev(child_srs=[sr(in_world=False, client_index=None)])
        self.assertEqual(cmc.cause_from_evidence(e), "child_sprite_not_in_client")

    def test_no_sprite_renderer_anywhere(self):
        e = self.ev()
        self.assertEqual(cmc.cause_from_evidence(e), "no_sprite_renderer")
        self.assertFalse(cmc.should_drag(e))

    def test_spine_only_item_drawn_by_client_is_not_marked_and_should_drag(self):
        e = self.ev(name="Scissors_01_Z1B5L1", spine=[{"go_id": 11, "client_spine": 2}])
        self.assertEqual(cmc.cause_from_evidence(e), "spine_only_not_marked")
        self.assertTrue(cmc.should_drag(e))

    def test_negative_spine_absent_from_client_is_not_should_drag(self):
        e = self.ev(spine=[{"go_id": 11, "client_spine": None}])
        self.assertEqual(cmc.cause_from_evidence(e), "spine_only_not_in_client")
        self.assertFalse(cmc.should_drag(e))

    def test_own_sprite_dropped_by_night_name_filter(self):
        e = self.ev(name="Night_Cream_L17", own_sr=[sr(go_id=1, in_world=False, client_index=None)])
        self.assertEqual(cmc.cause_from_evidence(e), "own_sprite_dropped_by_night_filter")
        self.assertTrue(cmc.should_drag(e))

    def test_own_sprite_disabled_is_hidden_not_draggable(self):
        e = self.ev(own_sr=[sr(go_id=1, enabled=False, in_world=False, client_index=None)])
        self.assertEqual(cmc.cause_from_evidence(e), "own_sprite_disabled")
        self.assertFalse(cmc.should_drag(e))

    def test_negative_disabled_levelitem_never_should_drag(self):
        # mesmo com sprite de filho no cliente, LevelItem.m_Enabled=0 não arrasta no original
        e = self.ev(levelitem_enabled=False, child_srs=[sr()])
        self.assertEqual(cmc.cause_from_evidence(e), "levelitem_disabled")
        self.assertFalse(cmc.should_drag(e))

    def test_negative_own_sprite_marked_is_not_missing(self):
        e = self.ev(own_sr=[sr(go_id=1)], marked=True)
        self.assertEqual(cmc.cause_from_evidence(e), "not_missing")

    def test_negative_child_with_zero_alpha_does_not_count_as_visible(self):
        e = self.ev(child_srs=[sr(alpha=0.0)])
        self.assertEqual(cmc.cause_from_evidence(e), "child_sprite_hidden")
        self.assertFalse(cmc.should_drag(e))


class ViaAgreementMapping(unittest.TestCase):
    def test_mapping_covers_every_via1_cause(self):
        for c in cmc.CAUSES:
            self.assertIn(c, cmc.EXPECTED_STRUCTURAL)


class RealData(unittest.TestCase):
    """Dado real. Dado ausente = erro (FileNotFoundError), de propósito."""

    @classmethod
    def setUpClass(cls):
        cls.result = cmc.classify_all(ROOT, cmc.default_data_root())
        cls.via2 = json.loads((ROOT / "out/recon/missing_items_cause_unitypy.json").read_text())

    def all_items(self):
        return [(k, it) for k, items in self.result["by_key"].items() for it in items]

    def test_total_is_676_in_44_interiors(self):
        self.assertEqual(len(self.result["by_key"]), 44)
        self.assertEqual(len(self.all_items()), 676)

    def test_missing_sets_agree_between_scenario_state_and_grade_items(self):
        via1 = {(k, it["goId"]) for k, it in self.all_items()}
        via2 = {(k, int(g)) for k, items in self.via2.items() for g in items}
        # Via 2 versionada é a evidência histórica, anterior ao piloto da cabin.
        pilot = {("cabin", 914), ("cabin", 979)}
        self.assertTrue(pilot <= via2)
        self.assertEqual(via1, via2 - pilot)

    def test_cause_agrees_with_unitypy_structure_item_by_item(self):
        bad = []
        for k, it in self.all_items():
            v2 = self.via2[k][str(it["goId"])]
            if v2["structural_cause"] not in cmc.EXPECTED_STRUCTURAL[it["cause"]]:
                bad.append((k, it["goId"], it["name"], it["cause"], v2["structural_cause"]))
        self.assertEqual(bad, [])

    def test_counts_by_cause(self):
        c = collections.Counter(it["cause"] for _, it in self.all_items())
        self.assertEqual(c, {"child_sprite_not_marked": 660, "spine_only_not_marked": 15,
                             "own_sprite_dropped_by_night_filter": 1})

    def test_only_pilot_non_missing_items_use_child_sprite(self):
        # O piloto acrescenta exatamente dois itens com sprite filho.
        self.assertEqual(self.result["non_missing"], {"own_sr": 2159, "no_own_sr": 2})

    def test_spine_only_items_have_skeleton_animation_in_binary(self):
        for k, it in self.all_items():
            if it["cause"] == "spine_only_not_marked":
                v2 = self.via2[k][str(it["goId"])]
                self.assertIn("Spine.Unity.SkeletonAnimation", v2["subtree_scripts"] + v2["scripts"])
                self.assertTrue(any(r["type"] == "MeshRenderer" for r in v2["other_renderers"]))

    def test_should_drag_list_has_661_plus_15(self):
        self.assertEqual(sum(it["should_drag"] for _, it in self.all_items()), 676)

    def test_hidden_alternate_state_children_counted_the_same_by_both_ways(self):
        via1 = {(k, it["goId"]) for k, it in self.all_items() if it["hidden_alt_state_children"]}
        via2 = {(k, int(g)) for k, items in self.via2.items() for g, d in items.items()
                if any(not (s["enabled"] and s["sprite_path_id"] and s["alpha"] > 0 and s["chain_active"])
                       for s in d["child_srs"])}
        self.assertEqual(via1, via2)
        self.assertEqual(len(via1), 91)

    def test_every_missing_levelitem_is_enabled_and_active_in_original(self):
        for k, it in self.all_items():
            v2 = self.via2[k][str(it["goId"])]
            self.assertTrue(v2["levelitem_enabled"], (k, it["goId"]))
            self.assertTrue(v2["item_chain_active"], (k, it["goId"]))



class MinCostAssignment(unittest.TestCase):
    """Substitui scipy.optimize.linear_sum_assignment (a venv do projeto nao tem scipy)."""

    def brute(self, cost):
        import itertools
        n, m = len(cost), len(cost[0])
        if n <= m:
            return min(sum(cost[r][c] for r, c in enumerate(p)) for p in itertools.permutations(range(m), n))
        return min(sum(cost[r][c] for c, r in enumerate(p)) for p in itertools.permutations(range(n), m))

    def test_matches_brute_force_on_square_and_rectangular(self):
        import random
        rnd = random.Random(7)
        for n, m in [(1, 1), (2, 2), (3, 3), (2, 4), (4, 2), (3, 5), (5, 5)]:
            for _ in range(20):
                cost = [[rnd.randint(0, 50) for _ in range(m)] for _ in range(n)]
                pairs = cmc.min_cost_assignment(cost)
                self.assertEqual(len(pairs), min(n, m))
                self.assertEqual(len({r for r, _ in pairs}), len(pairs))
                self.assertEqual(len({c for _, c in pairs}), len(pairs))
                self.assertEqual(sum(cost[r][c] for r, c in pairs), self.brute(cost))

    def test_greedy_trap_is_avoided(self):
        # guloso pegaria (0,0)=1 e depois (1,1)=100; o otimo e (0,1)+(1,0)=4
        self.assertEqual(sorted(cmc.min_cost_assignment([[1, 2], [2, 100]])), [(0, 1), (1, 0)])

if __name__ == "__main__":
    unittest.main()
