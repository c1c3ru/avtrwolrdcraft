#!/usr/bin/env python3
"""Lê o TextAsset real de PWC.AvatarSpeech (ex. AvatarSpeech_Character_109775.txt), um CSV simples
com cabeçalho `,#Texts-Start,<lang>-<Nome>,...,#Texts-End,Animations`, categorias marcadas com "-"
na primeira coluna (ex. "-Statement"), subcategorias na primeira linha de cada bloco (ex.
"Greeting"), e uma frase por linha seguinte com a primeira coluna vazia (continuação da mesma
subcategoria). Isso casa exatamente com `AvatarSpeechDataLoader.Data`
(`categories: Dict<category, Dict<subcategory, List<Item>>>`) do out/cpp2il decompilado - sem
desmontar nada, o arquivo já é texto legível.

"Meta" (Recent/Favorites/Search) e "Item"/"Scene" não têm frases próprias aqui: são preenchidos em
runtime por código (AvatarSpeechUIMenu.TryGetCustomTextItems), não por este catálogo estático -
ficam vazios de propósito, não é lacuna de parsing.
"""
from __future__ import annotations

import csv
import html
import json
import sys
from pathlib import Path


def parse_speech_csv(text: str) -> dict:
    lines = text.splitlines()
    header = next(csv.reader([lines[0]]))
    lang_codes = [h.split("-", 1)[0] for h in header[2:6]]

    categories: dict[str, dict[str, list[dict]]] = {}
    current_category = None
    current_subcategory = None

    for row in csv.reader(lines[1:]):
        if not any(row):
            continue
        row = row + [""] * (8 - len(row))
        marker = row[0]
        if marker.startswith("-"):
            current_category = marker[1:]
            categories[current_category] = {}
            current_subcategory = None
            continue
        if marker:
            current_subcategory = marker
            categories[current_category].setdefault(current_subcategory, [])
        if current_category is None or current_subcategory is None:
            continue
        texts = {lang: html.unescape(row[2 + i]) for i, lang in enumerate(lang_codes) if row[2 + i]}
        animation_name = row[7]
        if not texts and not animation_name:
            continue
        index = len(categories[current_category][current_subcategory]) + 1
        categories[current_category][current_subcategory].append({
            "id": f"{current_category}/{current_subcategory}/{index}",
            "texts": texts,
            "animationName": animation_name or None,
        })
    return {"categories": categories, "availableLanguages": lang_codes}


def main(argv=None) -> int:
    import argparse

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", type=Path)
    ap.add_argument("output", type=Path)
    a = ap.parse_args(argv)
    data = parse_speech_csv(a.input.read_text(encoding="utf-8"))
    a.output.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    total_items = sum(len(items) for subs in data["categories"].values() for items in subs.values())
    print(f"{len(data['categories'])} categorias, {total_items} frases, idiomas {data['availableLanguages']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
