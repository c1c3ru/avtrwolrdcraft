import unittest

from reconcile_button_exceptions import describe, index, pointer


def p(path, file=0):
    return {"m_PathID": path, "m_FileID": file}


def case(target, method="", state=2):
    exception = {"file": "level1", "path_id": "1", "call_index": 0,
                 "classification": "unresolved_declaration"}
    call = {"m_Target": target, "m_MethodName": method, "m_CallState": state}
    button = {"m_GameObject": p(11), "m_OnClick": {"m_PersistentCalls": {"m_Calls": [call]}}}
    return [exception], {("level1", "1"): button}


class ButtonExceptionTests(unittest.TestCase):
    def test_null_target_keeps_recorded_method(self):
        row, = describe(*case(p(0), "Close"), {})
        self.assertEqual(row["reasons"], ["null_target"])
        self.assertEqual(row["method"], "Close")
        self.assertIsNone(row["target_evidence"])

    def test_tooltip_join_is_file_local(self):
        tooltip = {"m_GameObject": p(11), "_bubble": p(9)}
        self.assertIsNone(describe(*case(p(3)), {("level2", "3"): tooltip})[0]["target_evidence"])
        evidence = describe(*case(p(3)), {("level1", "3"): tooltip})[0]["target_evidence"]
        self.assertTrue(evidence["same_game_object"])
        self.assertEqual(evidence["bubble"]["path_id"], "9")
        self.assertIsNone(describe(*case(p(3, 1)), {("level1", "3"): tooltip})[0]["target_evidence"])

    def test_own_game_object_keeps_method_blank(self):
        row, = describe(*case(p(11)), {})
        self.assertEqual(row["target_evidence"]["kind"], "button_own_game_object_reference")
        self.assertEqual(row["method"], "")

    def test_invalid_pointer_and_duplicate_identity(self):
        self.assertIsNone(pointer(p(True)))
        a = {"_file": "level1", "_path_id": 5}
        with self.assertRaisesRegex(ValueError, "duplicate"):
            index([a, a])

    def test_stale_classification_fails(self):
        with self.assertRaisesRegex(ValueError, "classification differs"):
            describe(*case(p(3), "Open"), {})
