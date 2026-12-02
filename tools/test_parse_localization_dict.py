import struct
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import parse_localization_dict as pld


def _str(s: str) -> bytes:
    b = s.encode("utf-8")
    out = struct.pack("<i", len(b)) + b
    while len(out) % 4:
        out += b"\x00"
    return out


def _str_array(items: list[str]) -> bytes:
    out = struct.pack("<i", len(items))
    for s in items:
        out += _str(s)
    return out


def _country(title: str, flag: str, codes: list[str]) -> bytes:
    return _str(title) + _str(flag) + _str_array(codes)


def _countries_block(countries: list[tuple[str, str, list[str]]]) -> bytes:
    out = struct.pack("<i", len(countries))
    for title, flag, codes in countries:
        out += _country(title, flag, codes)
    return out


def _language(sys_lang: int, text_asset: str, is_localized: bool, font_type: int, lang_key: str, is_rtl: bool) -> bytes:
    return (struct.pack("<i", sys_lang) + _str(text_asset) + struct.pack("<i", int(is_localized))
            + struct.pack("<i", font_type) + _str(lang_key) + struct.pack("<i", int(is_rtl)))


def build_fixture() -> bytes:
    short = [("United States", "usa", ["US"]), ("Canada", "canada", ["CA"])]
    full = [("United States", "usa", ["US", "840"]), ("Canada", "canada", ["CA", "124"])]
    header = b"\x00" * 80
    body = _countries_block(short) + _countries_block(full)
    body += struct.pack("<i", 2)  # outer count (_values), bate com len(full)
    body += struct.pack("<i", 2)  # USA tem 2 idiomas
    body += _language(10, "lang_en_text", True, 0, "localizedText_en", False)
    body += _language(34, "lang_es_text", True, 0, "localizedText_es", False)
    body += struct.pack("<i", 1)  # Canada tem 1 idioma
    body += _language(10, "lang_en_text", True, 0, "localizedText_en", False)
    return header + body


class ParseCountrySupportedLanguages(unittest.TestCase):
    def test_uses_the_second_fuller_country_pass_as_keys(self):
        result = pld.parse_country_supported_languages(build_fixture())
        usa = result[0]["country"]
        self.assertEqual(usa["codes"], ["US", "840"])

    def test_maps_system_language_enum_to_real_name(self):
        result = pld.parse_country_supported_languages(build_fixture())
        self.assertEqual(result[0]["languages"][0]["systemLanguage"], "English")
        self.assertEqual(result[0]["languages"][1]["systemLanguage"], "Spanish")

    def test_each_country_gets_its_own_language_list(self):
        result = pld.parse_country_supported_languages(build_fixture())
        self.assertEqual(len(result[0]["languages"]), 2)
        self.assertEqual(len(result[1]["languages"]), 1)

    def test_raises_when_trailing_bytes_are_left_over(self):
        with self.assertRaises(ValueError):
            pld.parse_country_supported_languages(build_fixture() + b"\x00\x00\x00\x00")

    def test_raises_when_country_and_language_counts_disagree(self):
        bad = build_fixture()[:-1]  # corrompe o ultimo byte, deve sobrar ou faltar dados
        with self.assertRaises((ValueError, AssertionError, struct.error, IndexError)):
            pld.parse_country_supported_languages(bad)


if __name__ == "__main__":
    unittest.main()
