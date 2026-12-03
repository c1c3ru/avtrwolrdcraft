import json
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import analyze_handler as handler


class LevelManagerStage2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = json.loads((HERE / "method-contract.json").read_text())
        cls.result = json.loads((HERE / "result.json").read_text())

    def test_pinned_store_sets_joined_boolean_backing_field(self):
        words = [int(i["word"], 16) for i in self.contract["method"]["reachable_normal_instructions_in_window"]]
        self.assertTrue(handler.validate_local_effect(words, self.contract["field_write"]))
        self.assertEqual(self.contract["field_write"]["value_written"], True)

    def test_mutated_instruction_or_field_identity_is_rejected(self):
        words = [int(i["word"], 16) for i in self.contract["method"]["reachable_normal_instructions_in_window"]]
        field = self.contract["field_write"]
        for changed_words, changed_field in (
            ([words[0], 0x3900E908, words[2]], field),
            (words, {**field, "instance_offset": 0x3B}),
            (words, {**field, "token": "0x04000001"}),
            (words, {**field, "field_type": "System.Int32"}),
        ):
            with self.subTest(field=changed_field):
                with self.assertRaisesRegex(ValueError, "mismatch"):
                    handler.validate_local_effect(changed_words, changed_field)

    def test_candidate_window_is_not_complete_body_or_runtime_claim(self):
        self.assertFalse(self.result["method_body_fully_bounded"])
        self.assertFalse(self.contract["game_executed"])
        self.assertFalse(self.contract["runtime_observed"])
        self.assertEqual(self.contract["direct_calls"], [])
        self.assertEqual(self.contract["indirect_calls"], [])
        self.assertEqual(self.contract["field_write"]["instance_offset"], 0x3A)


if __name__ == "__main__":
    unittest.main()
