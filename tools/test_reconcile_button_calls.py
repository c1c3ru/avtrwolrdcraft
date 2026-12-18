import unittest

import reconcile_button_calls as t


def button(path_id, calls, file="level0"):
    return {"_file": file, "_path_id": path_id,
            "m_OnClick": {"m_PersistentCalls": {"m_Calls": calls}}}


def call(path_id=15, method="Open", state=2):
    return {"m_Target": {"m_FileID": 0, "m_PathID": path_id},
            "m_MethodName": method, "m_CallState": state}


class ButtonCallsTests(unittest.TestCase):
    def test_empty_and_unknown_are_not_functional_conclusions(self):
        report = t.inventory([button(1, []), button(2, None)])
        self.assertEqual(report["buttons_by_status"],
                         {"no_persistent_calls": 1, "unknown_event_shape": 1})
        self.assertEqual(report["calls_by_status"], {})

    def test_calls_keep_disabled_and_unresolved_distinct(self):
        rows = [button(1, [call(), call(0), call(state=0), call(method=""), call(state=99)]),
                button(1, [call()], file="level1")]
        report = t.inventory(rows)
        self.assertEqual(report["calls_by_status"], {
            "named_target_reference": 2, "unresolved_declaration": 3,
            "disabled_declaration": 1,
        })
        self.assertEqual(report["method_name_occurrences"], {"Open": 2})
        self.assertEqual([x["call_index"] for x in report["call_exceptions"]], [1, 2, 3, 4])

    def test_duplicate_file_scoped_identity_fails(self):
        with self.assertRaisesRegex(ValueError, "duplicate Button identity"):
            t.inventory([button(1, []), button(1, [call()])])
