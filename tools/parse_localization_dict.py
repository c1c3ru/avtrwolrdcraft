#!/usr/bin/env python3
"""Lê os bytes crus (via UnityPy, out/scene-extract/base/sharedassets1.assets, path_id 233, o
MonoBehaviour real de PazuCore.LocalizationManager) do campo `supportedCountries`
(`Country_SupportedLanguages : SerializableDictionaryBase<Country, SupportedLanguages>`),
bloqueado na fila formal pela mesma limitação do TypeTreeGeneratorAPI confirmada pra
GameExtraSettings (out/recon/tasks/T020) - manual, byte a byte, contra os `.cs` decompilados de
`Country` (title/flagAssetName/CountryCode) e `SupportedLanguage`
(systemLanguage/textAssetName/isLocalaized/fontType/languageKey/isRTL).

SerializableDictionaryBase guarda a lista de chaves DUAS VEZES (`_keyValues` e `_keys`, mesmo
padrão já confirmado pra DeepLinkManager._mapLinkToLevel) - mas aqui elas NÃO são idênticas byte a
byte: a primeira passagem (`_keyValues`) tem arrays `CountryCode` mais curtos que a segunda
(`_keys`, com os códigos completos, incluindo os numéricos ISO 3166-1/UN M49 - ex. "840" = EUA,
"124" = Canadá, verificados contra padrões reais). Não investigado o porquê exato dessa diferença;
usa-se a segunda passagem (mais completa) como fonte, descartando a primeira. Prova de correção:
o parser consome os 4528 bytes exatos do objeto, sem sobra nenhuma.

uso: python3 tools/parse_localization_dict.py <path-pro-raw-bytes-do-objeto>
"""
from __future__ import annotations

import json
import struct
import sys
from pathlib import Path

SYSTEM_LANGUAGE = {
    0: "Afrikaans", 1: "Arabic", 2: "Basque", 3: "Belarusian", 4: "Bulgarian", 5: "Catalan",
    6: "Chinese", 7: "Czech", 8: "Danish", 9: "Dutch", 10: "English", 11: "Estonian",
    12: "Faroese", 13: "Finnish", 14: "French", 15: "German", 16: "Greek", 17: "Hebrew",
    18: "Hungarian", 19: "Icelandic", 20: "Indonesian", 21: "Italian", 22: "Japanese",
    23: "Korean", 24: "Latvian", 25: "Lithuanian", 26: "Norwegian", 27: "Polish",
    28: "Portuguese", 29: "Romanian", 30: "Russian", 31: "SerboCroatian", 32: "Slovak",
    33: "Slovenian", 34: "Spanish", 35: "Swedish", 36: "Thai", 37: "Turkish", 38: "Ukrainian",
    39: "Vietnamese", 40: "ChineseSimplified", 41: "ChineseTraditional",
}


def _align4(p: int) -> int:
    return (p + 3) & ~3


def _read_i32(d: bytes, p: int) -> tuple[int, int]:
    return struct.unpack_from("<i", d, p)[0], p + 4


def _read_bool(d: bytes, p: int) -> tuple[bool, int]:
    return bool(d[p]), p + 4


def _read_str(d: bytes, p: int) -> tuple[str, int]:
    n, p = _read_i32(d, p)
    s = d[p:p + n].decode("utf-8", errors="replace")
    return s, _align4(p + n)


def _read_str_array(d: bytes, p: int) -> tuple[list[str], int]:
    n, p = _read_i32(d, p)
    out = []
    for _ in range(n):
        s, p = _read_str(d, p)
        out.append(s)
    return out, p


def read_countries(data: bytes, pos: int) -> tuple[list[dict], int]:
    count, pos = _read_i32(data, pos)
    entries = []
    for _ in range(count):
        title, pos = _read_str(data, pos)
        flag, pos = _read_str(data, pos)
        codes, pos = _read_str_array(data, pos)
        entries.append({"title": title, "flagAssetName": flag, "codes": codes})
    return entries, pos


def read_supported_languages(data: bytes, pos: int, expected_count: int) -> tuple[list[list[dict]], int]:
    outer_count, pos = _read_i32(data, pos)
    assert outer_count == expected_count, f"esperado {expected_count} países, achou {outer_count}"
    by_country = []
    for _ in range(outer_count):
        n, pos = _read_i32(data, pos)
        langs = []
        for _ in range(n):
            sys_lang, pos = _read_i32(data, pos)
            text_asset, pos = _read_str(data, pos)
            is_localized, pos = _read_bool(data, pos)
            font_type, pos = _read_i32(data, pos)
            lang_key, pos = _read_str(data, pos)
            is_rtl, pos = _read_bool(data, pos)
            langs.append({
                "systemLanguage": SYSTEM_LANGUAGE.get(sys_lang, sys_lang),
                "textAssetName": text_asset, "isLocalized": is_localized,
                "fontType": font_type, "languageKey": lang_key, "isRTL": is_rtl,
            })
        by_country.append(langs)
    return by_country, pos


def parse_country_supported_languages(data: bytes, start: int = 80) -> list[dict]:
    """`start=80` é o offset, dentro do payload do MonoBehaviour completo (com header m_GameObject/
    m_Enabled/m_Script/m_Name), onde a SerializableDictionaryBase começa - específico do layout de
    LocalizationManager (outros campos antes dela ficam vazios nesta build); confirmado batendo o
    fim do parsing com o tamanho exato do arquivo."""
    _, pos = read_countries(data, start)  # _keyValues (mais curta, descartada)
    keys, pos = read_countries(data, pos)  # _keys (completa, usada)
    values, pos = read_supported_languages(data, pos, len(keys))
    if pos != len(data):
        raise ValueError(f"sobrou {len(data) - pos} bytes não consumidos - layout não confere")
    return [{"country": c, "languages": l} for c, l in zip(keys, values)]


def main(argv=None) -> int:
    raw_path = Path(argv[0]) if argv else Path(sys.argv[1])
    data = raw_path.read_bytes()
    result = parse_country_supported_languages(data)
    out_path = Path("out/recon/localization/country_supported_languages.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=1, ensure_ascii=False))
    print(f"{len(result)} países, consumiu os {len(data)} bytes exatos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
