import unittest

from reconcile_afc_locale_tables import locale_table, measure


class AfcLocaleTablesTests(unittest.TestCase):
    def test_requires_exact_language_envelope_and_string_values(self):
        self.assertEqual(locale_table("pt", b'{"pt":{"k":"v"}}'), {"k": "v"})
        for name, data in [("pt", '{"en":{"k":"v"}}'), ("pt", '{"pt":{"k":4}}'),
                           ("definition", '{"definition":{"k":"v"}}'),
                           ("pt", '{"pt":{"k":"v"},"es":{"k":"v"}}'),
                           ("pt", '{"pt":{"":"v"}}'), ("pt", '{"pt":{}}')]:
            with self.subTest(name=name, data=data):
                self.assertIsNone(locale_table(name, data))

    def test_does_not_accept_duplicate_json_keys(self):
        self.assertIsNone(locale_table("pt", '{"pt":{"x":"a","x":"b"}}'))

    def test_distinguishes_blank_from_absent_and_does_not_fuzzy_match(self):
        result = measure({"exact": "ok", "blank": " ", "UP": "x"}, {"exact", "blank", "up"})
        self.assertEqual(result["afc_keys_present"], 2)
        self.assertEqual(result["afc_keys_with_nonblank_value"], 1)
        self.assertEqual(result["afc_keys_with_blank_value"], ["blank"])
        self.assertEqual(result["afc_keys_not_in_this_table"], ["up"])
