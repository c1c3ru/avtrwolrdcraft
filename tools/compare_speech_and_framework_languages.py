#!/usr/bin/env python3
"""Resolve o "achado notável, não investigado" registrado em `LOOP_STATE.md` (2026-12-02,
"Localização"): o diálogo dos avatares (`PWC.AvatarSpeech`, `out/recon/avatar_speech/character.json`)
tem indonésio como 1 dos 4 idiomas (`en`/`id`/`pt`/`es`), mas o catálogo de mercado/UI de
framework (`LocalizationManager.supportedCountries`,
`out/recon/localization/country_supported_languages.json`, 26 países/19 idiomas) não tem Indonésia
em país nenhum, por código nenhum (ISO alpha ou numérico) - contribuição pra issue #97.

Confirma por dados, não suposição, que são dois sistemas de escopo independente: dos 4 idiomas do
diálogo, 3 (`en`/`pt`/`es`) têm `languageKey` correspondente no catálogo de framework
(`localizedText_en`/`_pt`/`_es`) - só `id` não tem nenhum. Isso é evidência de que indonésio é
suportado só no diálogo (mercado sem localização de UI/loja ainda, ou lançamento parcial), não um
erro de leitura dos dados - os outros 3 idiomas do diálogo todos têm contraparte no framework,
então a ausência de `id` é a exceção real, não o padrão.

uso: python3 tools/compare_speech_and_framework_languages.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def framework_language_codes(countries: list[dict]) -> set[str]:
    """Extrai o código curto (ex. "es") do languageKey (ex. "localizedText_es") de cada país."""
    return {lang["languageKey"].removeprefix("localizedText_")
            for country in countries for lang in country["languages"]}


def framework_country_codes(countries: list[dict]) -> set[str]:
    return {code for country in countries for code in country["country"]["codes"]}


def compare(speech_languages: list[str], countries: list[dict]) -> dict:
    fw_langs = framework_language_codes(countries)
    fw_country_codes = framework_country_codes(countries)
    covered = [lang for lang in speech_languages if lang in fw_langs]
    uncovered = [lang for lang in speech_languages if lang not in fw_langs]
    return {
        "speech_languages": speech_languages,
        "covered_by_framework": covered,
        "uncovered_by_framework": uncovered,
        "indonesia_country_code_present": any(
            code in fw_country_codes for code in ("ID", "360")),
    }


def main(argv=None) -> int:
    speech = json.loads((ROOT / "out/recon/avatar_speech/character.json").read_text())
    countries = json.loads((ROOT / "out/recon/localization/country_supported_languages.json").read_text())
    result = compare(speech["availableLanguages"], countries)

    print(f"Diálogo tem {len(result['speech_languages'])} idiomas: {result['speech_languages']}. "
          f"{len(result['covered_by_framework'])} têm contraparte no framework "
          f"({result['covered_by_framework']}), {len(result['uncovered_by_framework'])} não "
          f"({result['uncovered_by_framework']}). Código de país da Indonésia (ID/360) presente "
          f"no catálogo de framework: {result['indonesia_country_code_present']}.")

    (ROOT / "out/recon/localization/speech_vs_framework_languages.json").write_text(
        json.dumps(result, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
