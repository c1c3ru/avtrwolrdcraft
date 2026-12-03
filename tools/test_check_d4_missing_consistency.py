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
    def test_only_null_renderer_index_counts_as_missing(self):
        contract = {"items": [{"id": 1, "client_renderer_index": 5},
                               {"id": 2, "client_renderer_index": None}]}
        self.assertEqual(cdmc.contract_missing_ids(contract), {2})


class FindDivergences(unittest.TestCase):
    def test_flags_scenario_where_sources_disagree(self, tmp_path=None):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            scenarios_dir = Path(tmp)
            (scenarios_dir / "shop.json").write_text(json.dumps(
                {"items": [{"id": 1, "client_renderer_index": None},
                           {"id": 2, "client_renderer_index": 7}]}))
            state = {"shop": {"D4": {"state": "red", "last_note": "missing=[1, 2] extra=[]"}}}
            result = cdmc.find_divergences(state, scenarios_dir)
            self.assertEqual(result, {"shop": {"state_only": [2], "contract_only": []}})

    def test_matching_sources_produce_no_divergence(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            scenarios_dir = Path(tmp)
            (scenarios_dir / "shop.json").write_text(json.dumps(
                {"items": [{"id": 1, "client_renderer_index": None}]}))
            state = {"shop": {"D4": {"state": "red", "last_note": "missing=[1] extra=[]"}}}
            self.assertEqual(cdmc.find_divergences(state, scenarios_dir), {})

    def test_non_red_scenario_is_skipped(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            scenarios_dir = Path(tmp)
            state = {"shop": {"D4": {"state": "green", "last_note": ""}}}
            self.assertEqual(cdmc.find_divergences(state, scenarios_dir), {})


if __name__ == "__main__":
    unittest.main()
