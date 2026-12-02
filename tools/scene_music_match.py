#!/usr/bin/env python3
"""Casa o nome de exibição de um interior (ex. "Bakery_Build") com a trilha de música real
("Bakery_Loop") já catalogada em PazuCore.AudioClipPaths (categoria "Music/", 174 nomes reais,
out/mb/PazuCore.AudioClipPaths.jsonl.gz) - sem desmontar o binário.

Por que não usar GameExtraSettings.backgroundMusics direto: confirmado por leitura manual de bytes
(out/scene-extract/base/sharedassets1.assets, path_id 214, 544 bytes) que as 3 SerializableDictionary
desse ScriptableObject (nameBackScene, backgroundMusics, audioEvents) estão **vazias** (_keyValues/_keys/
_values = 0 nas três) nesta build - não é a fonte real do mapeamento cena->música. Ver LOOP_STATE.md
2026-12-02.

Mesma disciplina do ca_folder_match.py: só aceita nome genérico (ex. "_Build"/"_Shop"/"_Store"/"_House",
palavras de TIPO de prédio que nunca aparecem no nome da trilha) removido do conjunto de palavras antes de
comparar, e só quando o resultado é uma ÚNICA trilha. Ambíguo ou sem match nenhum = None, nunca "a mais
parecida".
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ca_folder_match as cfm  # noqa: E402

_LOOP_SUFFIX = re.compile(r"_Loop(_\d+)?$")
_ZONE_SUFFIX = re.compile(r"_(?:T\d+S\d+|T\d+Z\d+|Z\d+B\d+|L\d+)(?:\s*\(\d+\))?$")
GENERIC_BUILDING_WORDS = frozenset({"build", "shop", "store", "house"})


def strip_zone_suffix(building_name: str) -> str:
    return _ZONE_SUFFIX.sub("", building_name)


def build_music_index(music_names: list[str]) -> dict[frozenset[str], list[str]]:
    by_words: dict[frozenset[str], set[str]] = defaultdict(set)
    for name in music_names:
        base = _LOOP_SUFFIX.sub("", name)
        by_words[cfm.words(base)].add(name)
    return {k: sorted(v) for k, v in by_words.items()}


def match_music(building_name: str, music_index: dict[frozenset[str], list[str]]) -> str | None:
    """Tenta o conjunto de palavras exato primeiro; só se isso falhar, tenta de novo sem as
    palavras genéricas de tipo de prédio (nunca comparado se o conjunto COM elas já bate - essas
    palavras não aparecem nas trilhas, então mantê-las sempre reduziria o match exato à mesma
    tentativa sem elas, mas testamos a exata primeiro por clareza e para não mascarar o caso raro
    em que a palavra genérica realmente faz parte do nome da trilha)."""
    w = cfm.words(strip_zone_suffix(building_name))
    candidates = music_index.get(w, [])
    if len(candidates) == 1:
        return candidates[0]
    reduced = w - GENERIC_BUILDING_WORDS
    if reduced != w:
        candidates = music_index.get(reduced, [])
        if len(candidates) == 1:
            return candidates[0]
    return None
