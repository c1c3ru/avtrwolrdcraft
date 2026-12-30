import json, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch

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

    def test_shared_renderer_cannot_turn_distinct_items_green(self):
        c = json.loads(json.dumps(CONTRACT))
        c["items"][1]["client_renderer_index"] = 100
        r = ps.grade_items(c, {"items": [100, 102]})
        self.assertEqual(r["state"], "red")
        self.assertEqual(r["missing"], [], "presence is not proof of either individual item")
        self.assertEqual(r["extra"], [])
        self.assertEqual(r["shared_renderer_groups"], [{"client_renderer_index": 100, "ids": [10, 11]}])

    def test_missing_shared_renderer_preserves_every_logical_id(self):
        c = json.loads(json.dumps(CONTRACT))
        c["items"][1]["client_renderer_index"] = 100
        r = ps.grade_items(c, {"items": [102, 999]})
        self.assertEqual(r["state"], "red")
        self.assertEqual(r["missing"], [10, 11])
        self.assertEqual(r["extra"], [999])
        self.assertEqual(r["shared_renderer_groups"], [{"client_renderer_index": 100, "ids": [10, 11]}])

    def test_unknown_items_do_not_create_a_shared_renderer_group(self):
        c = json.loads(json.dumps(CONTRACT))
        c["items"][1].update(client_renderer_index=100, status="unknown")
        r = ps.grade_items(c, {"items": [100, 102]})
        self.assertEqual(r["state"], "green")
        self.assertEqual(r["shared_renderer_groups"], [])
        self.assertEqual(r["contract_total"], 2)

    def test_checkpoint_records_shared_renderer_without_inventing_missing_items(self):
        c = json.loads(json.dumps(CONTRACT))
        c["items"][1]["client_renderer_index"] = 100
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            contract_path = root / "reports/parity/scenarios/x.json"
            item_path = root / "client/AvatarWorldClient/Assets/Resources/Interiors/x/x_items.json"
            contract_path.parent.mkdir(parents=True)
            item_path.parent.mkdir(parents=True)
            contract_path.write_text(json.dumps(c))
            item_path.write_text(json.dumps({"items": [100, 102]}))
            state_path = root / "reports/parity/scenario_state.json"
            with patch.object(ps, "ROOT", root):
                self.assertEqual(ps.run("x", persist=False)["D4"]["state"], "red")
                self.assertFalse(state_path.exists())
                ps.run("x")
            d4 = json.loads(state_path.read_text())["x"]["D4"]
            self.assertEqual(d4["state"], "red")
            self.assertIn("missing=[]", d4["last_note"])
            self.assertIn("shared_renderer_groups=", d4["last_note"])
            self.assertIn("100", d4["last_note"])
            self.assertIn("[10, 11]", d4["last_note"])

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
            self.assertEqual(state["cabin"]["D4"]["attempts"], 0)
            ps.update_state(path, "cabin", "D4", "green", note="134 de 134")
            state = json.loads(path.read_text())
            self.assertEqual(state["cabin"]["D4"]["state"], "green")
            self.assertEqual(state["cabin"]["D4"]["attempts"], 0)


    def test_legacy_scans_are_preserved_but_do_not_use_the_attempt_budget(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "scenario_state.json"
            path.write_text(json.dumps({"cabin": {"D4": {"attempts": 6}}}))
            ps.update_state(path, "cabin", "D4", "red", "medição atual")
            ps.record_attempt(path, "cabin", "D4", "item ausente", "verificar vínculo", "relatorio-1")
            entry = json.loads(path.read_text())["cabin"]["D4"]
            self.assertEqual(entry["legacy_scan_count"], 6)
            self.assertEqual(entry["attempts"], 1)
            self.assertEqual(entry["attempt_log"][0]["failure"], "item ausente")
            self.assertEqual(entry["attempt_log"][0]["approach"], "verificar vínculo")
            self.assertEqual(entry["attempt_log"][0]["evidence"], "relatorio-1")

    def test_sixth_attempt_is_blocked_without_overwriting_any_evidence(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "scenario_state.json"
            for i in range(5):
                ps.record_attempt(path, "cabin", "D4", f"falha {i}", f"mudança {i}", f"evidência {i}")
            before = path.read_bytes()
            with self.assertRaisesRegex(ValueError, "5 tentativas"):
                ps.record_attempt(path, "cabin", "D4", "sexta falha", "outra mudança", "novo relatório")
            self.assertEqual(path.read_bytes(), before)
            state = ps.record_attempt(path, "cabin", "D6", "falha distinta", "rota alternativa", "outra evidência")
            self.assertEqual(state["cabin"]["D6"]["attempts"], 1)

    def test_duplicate_attempt_and_empty_evidence_are_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "scenario_state.json"
            ps.record_attempt(path, "cabin", "D4", "falha", "mudança", "relatório")
            before = path.read_bytes()
            with self.assertRaisesRegex(ValueError, "já registrada"):
                ps.record_attempt(path, "cabin", "D4", "falha", "mudança", "relatório")
            with self.assertRaisesRegex(ValueError, "obrigatórias"):
                ps.record_attempt(path, "cabin", "D4", "falha", "mudança", " ")
            self.assertEqual(path.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
