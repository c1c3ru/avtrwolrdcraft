import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import compare_speech_and_framework_languages as csfl

COUNTRIES = [
    {"country": {"title": "United States", "codes": ["US", "840"]},
     "languages": [{"languageKey": "localizedText_en"}, {"languageKey": "localizedText_es"}]},
    {"country": {"title": "Brazil", "codes": ["BR", "076"]},
     "languages": [{"languageKey": "localizedText_pt"}]},
]


class FrameworkLanguageCodes(unittest.TestCase):
    def test_extracts_short_codes_from_language_key(self):
        self.assertEqual(csfl.framework_language_codes(COUNTRIES), {"en", "es", "pt"})


class FrameworkCountryCodes(unittest.TestCase):
    def test_collects_all_country_codes(self):
        self.assertEqual(csfl.framework_country_codes(COUNTRIES), {"US", "840", "BR", "076"})


class Compare(unittest.TestCase):
    def test_splits_covered_from_uncovered_languages(self):
        result = csfl.compare(["en", "id", "pt", "es"], COUNTRIES)
        self.assertEqual(result["covered_by_framework"], ["en", "pt", "es"])
        self.assertEqual(result["uncovered_by_framework"], ["id"])

    def test_indonesia_country_code_absent(self):
        result = csfl.compare(["id"], COUNTRIES)
        self.assertFalse(result["indonesia_country_code_present"])

    def test_indonesia_country_code_present_by_alpha(self):
        countries = COUNTRIES + [{"country": {"title": "Indonesia", "codes": ["ID", "360"]}, "languages": []}]
        result = csfl.compare(["id"], countries)
        self.assertTrue(result["indonesia_country_code_present"])


if __name__ == "__main__":
    unittest.main()
