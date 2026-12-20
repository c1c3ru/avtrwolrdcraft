from hashlib import sha256
import json
import unittest

from verify_afc_pt_editorial_triage import verify


class EditorialTriageTest(unittest.TestCase):
    def setUp(self):
        self.report = json.dumps({"identical_text_keys": ["a", "b", "c"]}).encode()
        self.triage = {"comparison_sha256": sha256(self.report).hexdigest(),
                       "groups": {"keep": ["a"], "editorial_context": ["b"],
                                  "translation_candidate": ["c"]},
                       "proposed_pt": {"c": "Proposta"}}

    def test_covers_every_key_once(self):
        self.assertEqual(verify(self.report, self.triage),
                         {"keep": 1, "editorial_context": 1, "translation_candidate": 1})

    def test_duplicates_and_omissions_fail(self):
        self.triage["groups"]["keep"] = ["b"]
        with self.assertRaisesRegex(ValueError, "exactly once"):
            verify(self.report, self.triage)

    def test_blank_proposal_fails(self):
        self.triage["proposed_pt"]["c"] = " "
        with self.assertRaisesRegex(ValueError, "nonblank"):
            verify(self.report, self.triage)

    def test_stale_source_fails_even_if_key_set_has_not_changed(self):
        with self.assertRaisesRegex(ValueError, "different"):
            verify(self.report + b" ", self.triage)

    def test_required_literal_is_not_lost_or_duplicated(self):
        self.triage["required_literals"] = {"c": ["###%", "\n"]}
        for bad in ["DESC.", "###%\n###%"]:
            self.triage["proposed_pt"]["c"] = bad
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "required literal"):
                verify(self.report, self.triage)
        self.triage["proposed_pt"]["c"] = "###%\nDE DESCONTO"
        self.assertEqual(verify(self.report, self.triage)["translation_candidate"], 1)
