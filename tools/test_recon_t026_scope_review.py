"""Tests for tools/recon_t026_scope_review.py (#187)."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t026_scope_review as tool  # noqa: E402

COVERAGE = {"classes": {"Game.Shop": {"declared": {"ok": 2}}, "Lib.Helper": {"declared": {"ok": 0}},
                        "PWC.QA.Bot": {"declared": {"ok": 3}}}}


class ProposeTests(unittest.TestCase):
    def test_instances_and_unity_message_is_required(self):
        self.assertEqual(tool.propose("Game.Shop", "Start", 2, [], {})[0], "required_candidate")

    def test_no_instance_no_caller_is_exclusion(self):
        self.assertEqual(tool.propose("Game.Dead", "Run", 0, [], {})[0], "exclusion_candidate")

    def test_message_without_instance_is_exclusion(self):
        self.assertEqual(tool.propose("Game.Dead", "Start", 0, [], {})[0], "exclusion_candidate")

    def test_transitive_use_by_type_with_instances(self):
        levels = [["Game.Shop+<Start>d__3.MoveNext"]]
        verdict, why = tool.propose("Game.Utils", "Wait", 0, levels[0], {}, levels, COVERAGE)
        self.assertEqual(verdict, "required_candidate")
        self.assertIn("Game.Shop", why)

    def test_qa_callers_do_not_make_it_required(self):
        levels = [["PWC.QA.Bot.Run"]]
        self.assertNotEqual(tool.propose("Game.Utils", "Wait", 0, levels[0], {}, levels, COVERAGE)[0],
                            "required_candidate")

    def test_third_party_with_caller_needs_decision(self):
        self.assertEqual(tool.propose("LeanTester", "timeoutCheck", 0, ["LeanTester.Start"], {})[0],
                         "decision_needed")

    def test_caller_owner(self):
        self.assertEqual(tool.caller_owner("NS.Type+<M>d__3.MoveNext"), "NS.Type")
        self.assertEqual(tool.caller_owner("NS.Type.Method"), "NS.Type")


class CommittedOutputTests(unittest.TestCase):
    def test_outputs_are_current(self):
        if not (tool.ROOT / tool.base.SO).is_file():
            self.skipTest("libil2cpp.so not bootstrapped (tools/recon_il2cpp.py)")
        self.assertEqual(tool.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
