import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import check_d4_missing_consistency as cdmc


class StateMissingIds(unittest.TestCase):
    def test_extracts_ids_from_last_note(self):
        self.assertEqual(cdmc.state_missing_ids("missing=[1, 2, 3] extra=[]"), {1, 2, 3})

    def test_empty_missing_list(self):
        self.assertEqual(cdmc.state_missing_ids("missing=[] extra=[]"), set())


class ContractMissingIds(unittest.TestCase):
    def test_unresolved_renderer_index_is_missing(self):
        contract = {"items": [{"id": 1, "client_renderer_index": None}]}
        self.assertEqual(cdmc.contract_missing_ids(contract, set()), {1})

    def test_resolved_but_not_wired_as_draggable_is_still_missing(self):
        """Caso Chair_04_L20: sprite existe (client_renderer_index resolvido) mas o índice não
        está na lista de renderers ligados como LevelItem (<chave>_items.json)."""
        contract = {"items": [{"id": 624, "client_renderer_index": 405}]}
        self.assertEqual(cdmc.contract_missing_ids(contract, set()), {624})

    def test_all_ids_sharing_an_unwired_renderer_are_missing(self):
        contract = {"items": [
            {"id": 12, "client_renderer_index": 5},
            {"id": 13, "client_renderer_index": 5},
            {"id": 14, "client_renderer_index": None},
            {"id": 15, "client_renderer_index": 5, "status": "unknown"},
            {"id": 16, "client_renderer_index": 6},
        ]}
        self.assertEqual(cdmc.contract_missing_ids(contract, {6}), {12, 13, 14})
        self.assertEqual(cdmc.contract_missing_ids(contract, {5, 6}), {14})

    def test_resolved_and_wired_is_not_missing(self):
        contract = {"items": [{"id": 1, "client_renderer_index": 5}]}
        self.assertEqual(cdmc.contract_missing_ids(contract, {5}), set())

    def test_unknown_status_entries_are_excluded(self):
        contract = {"items": [{"id": 1, "client_renderer_index": None, "status": "unknown"}]}
        self.assertEqual(cdmc.contract_missing_ids(contract, set()), set())


class FindDivergences(unittest.TestCase):
    def _write_scenario(self, scenarios_dir, interiors_dir, key, items, client_items):
        (scenarios_dir / f"{key}.json").write_text(json.dumps({"items": items}))
        d = interiors_dir / key
        d.mkdir(parents=True)
        (d / f"{key}_items.json").write_text(json.dumps({"items": client_items}))

    def test_agrees_once_client_items_file_is_consulted(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            scenarios_dir = Path(tmp) / "scenarios"
            interiors_dir = Path(tmp) / "interiors"
            scenarios_dir.mkdir()
            interiors_dir.mkdir()
            self._write_scenario(scenarios_dir, interiors_dir, "bakery",
                                  [{"id": 624, "client_renderer_index": 405}],
                                  client_items=[])
            state = {"bakery": {"D4": {"state": "red", "last_note": "missing=[624] extra=[]"}}}
            self.assertEqual(cdmc.find_divergences(state, scenarios_dir, interiors_dir), {})

    def test_shared_renderer_absence_agrees_with_actual_d4_grade(self):
        import tempfile
        from parity_scenarios import grade_items
        with tempfile.TemporaryDirectory() as tmp:
            scenarios_dir = Path(tmp) / "scenarios"
            interiors_dir = Path(tmp) / "interiors"
            scenarios_dir.mkdir()
            interiors_dir.mkdir()
            items = [{"id": 12, "client_renderer_index": 5},
                     {"id": 13, "client_renderer_index": 5}]
            self._write_scenario(scenarios_dir, interiors_dir, "shop", items, [])
            grade = grade_items({"items": items}, {"items": []})
            self.assertEqual(grade["missing"], [12, 13])
            state = {"shop": {"D4": {"state": grade["state"],
                                    "last_note": f"missing={grade['missing']} extra=[]"}}}
            self.assertEqual(cdmc.find_divergences(state, scenarios_dir, interiors_dir), {})
            state["shop"]["D4"]["last_note"] = "missing=[13] extra=[]"
            self.assertEqual(cdmc.find_divergences(state, scenarios_dir, interiors_dir),
                             {"shop": {"state_only": [], "contract_only": [12]}})

    def test_missing_client_items_file_skips_scenario(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            scenarios_dir = Path(tmp) / "scenarios"
            interiors_dir = Path(tmp) / "interiors"
            scenarios_dir.mkdir()
            interiors_dir.mkdir()
            (scenarios_dir / "shop.json").write_text(json.dumps({"items": []}))
            state = {"shop": {"D4": {"state": "red", "last_note": "missing=[] extra=[]"}}}
            self.assertEqual(cdmc.find_divergences(state, scenarios_dir, interiors_dir), {})

    def test_non_red_scenario_is_skipped(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            scenarios_dir = Path(tmp) / "scenarios"
            interiors_dir = Path(tmp) / "interiors"
            scenarios_dir.mkdir()
            interiors_dir.mkdir()
            state = {"shop": {"D4": {"state": "green", "last_note": ""}}}
            self.assertEqual(cdmc.find_divergences(state, scenarios_dir, interiors_dir), {})


if __name__ == "__main__":
    unittest.main()
