import json, sys, tempfile, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import parity_scenarios as ps

CONTRACT = {
    "version": 1, "scenario": "x", "source_level": 15,
    "avatars": [
        {"id": 1, "x": 0.0, "y": 0.0, "status": "sourced"},
        {"id": 2, "x": 1.0, "y": 1.0, "status": "sourced"},
    ],
    "phone": {"apps": []}, "speech": {"categories": []}, "behavior": {"animations": []},
    "items": [
        {"id": 10, "tipo": "Pin", "handlers": [], "posicao": {"x": 0, "y": 0}, "client_renderer_index": 100, "status": "sourced"},
        {"id": 11, "tipo": "Pin", "handlers": [], "posicao": {"x": 1, "y": 1}, "client_renderer_index": 101, "status": "sourced"},
        {"id": 12, "tipo": "Pin", "handlers": [], "posicao": {"x": 2, "y": 2}, "client_renderer_index": 102, "status": "sourced"},
    ],
    "music": {"itemSounds": []}, "transitions": [],
}


class L1Dados(unittest.TestCase):
    def test_matching_avatars_is_green(self):
        client_npcs = {"npcs": [{"id": 1}, {"id": 2}]}
        r = ps.grade_avatars(CONTRACT, client_npcs)
        self.assertEqual(r["state"], "green")
        self.assertEqual(r["missing"], [])
        self.assertEqual(r["extra"], [])

    def test_missing_avatar_is_red(self):
        client_npcs = {"npcs": [{"id": 1}]}
        r = ps.grade_avatars(CONTRACT, client_npcs)
        self.assertEqual(r["state"], "red")
        self.assertEqual(r["missing"], [2])

    def test_extra_avatar_is_red(self):
        client_npcs = {"npcs": [{"id": 1}, {"id": 2}, {"id": 99}]}
        r = ps.grade_avatars(CONTRACT, client_npcs)
        self.assertEqual(r["state"], "red")
        self.assertEqual(r["extra"], [99])

    def test_matching_items_is_green(self):
        client_items = {"items": [100, 101, 102]}
        r = ps.grade_items(CONTRACT, client_items)
        self.assertEqual(r["state"], "green")

    def test_partial_items_is_red_with_gap(self):
        client_items = {"items": [100, 101]}
        r = ps.grade_items(CONTRACT, client_items)
        self.assertEqual(r["state"], "red")
        self.assertEqual(r["missing"], [12])
        self.assertEqual(r["contract_total"], 3)
        self.assertEqual(r["client_total"], 2)

    def test_unresolved_contract_item_counts_as_missing(self):
        c = json.loads(json.dumps(CONTRACT))
        c["items"][2]["client_renderer_index"] = None
        client_items = {"items": [100, 101, 999]}
        r = ps.grade_items(c, client_items)
        self.assertEqual(r["state"], "red")
        self.assertIn(12, r["missing"])
        self.assertIn(999, r["extra"])

    def test_comparison_uses_renderer_index_not_contract_id(self):
        # ids 10/11/12 nao aparecem como indices do cliente de proposito: o esquema de
        # numeracao do contrato (goId da extracao original) difere do indice de
        # renderers do cliente, entao comparar pelo "id" bruto seria o bug que este
        # teste evita reintroduzir.
        client_items = {"items": [100, 101, 102]}
        r = ps.grade_items(CONTRACT, client_items)
        self.assertEqual(r["missing"], [])
        self.assertEqual(r["extra"], [])

    def test_dimension_without_client_data_is_unknown(self):
        r = ps.grade_dimension("D2", CONTRACT)
        self.assertEqual(r["state"], "unknown")


class ScenarioState(unittest.TestCase):
    def test_update_state_file_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "scenario_state.json"
            ps.update_state(path, "cabin", "D4", "red", note="90 de 134 itens")
            state = json.loads(path.read_text())
            self.assertEqual(state["cabin"]["D4"]["state"], "red")
            self.assertEqual(state["cabin"]["D4"]["attempts"], 1)
            ps.update_state(path, "cabin", "D4", "green", note="134 de 134")
            state = json.loads(path.read_text())
            self.assertEqual(state["cabin"]["D4"]["state"], "green")
            self.assertEqual(state["cabin"]["D4"]["attempts"], 2)


if __name__ == "__main__":
    unittest.main()
