#!/usr/bin/env python3
"""Casa classe de handler "hardcoded" (sem registro no CACatalog, ex. a família DropAreaHandler) com a
pasta real de animação do esqueleto real (Spine, via tools/skel_dump para espécie/Toddler/Baby, ou
out/avatar-spine-inventory.json pro adulto), sem desmontar o binário: compara o conjunto de palavras do
nome da classe com o conjunto de palavras de cada pasta já catalogada nas animações reais.

Dois formatos de nome convivem nos esqueletos reais: "CA/<pasta>/<anim>" (adulto/Toddler/Baby) e
"<pasta>/<anim>" direto, sem o prefixo "CA" (Cat/Dog) - `folder_of()` entende os dois.

Só aceita um match quando o conjunto de palavras é IDÊNTICO e pertence a uma ÚNICA pasta — nunca
"a mais parecida". Ambíguo ou sem match nenhum = None, não é um palpite. Ver LOOP_STATE.md 2026-12-01.
"""
from __future__ import annotations

import re
from collections import defaultdict

_WORD_RE = re.compile(r"[A-Z][a-z0-9]*|[a-z0-9]+")
_KNOWN_SUFFIXES = ("DropAreaHandler",)
_KNOWN_PREFIXES = ("Level",)
_CA_INFIX = "CA"


def words(name: str) -> frozenset[str]:
    return frozenset(w.lower() for w in _WORD_RE.findall(name))


def strip_handler_class(class_name: str) -> str:
    n = class_name
    for p in _KNOWN_PREFIXES:
        if n.startswith(p):
            n = n[len(p):]
            break
    if n.startswith(_CA_INFIX):
        n = n[len(_CA_INFIX):]
    for s in _KNOWN_SUFFIXES:
        if n.endswith(s):
            n = n[: -len(s)]
            break
    return n


def folder_of(animation_name: str) -> str | None:
    """"CA/<pasta>/<resto>" -> pasta; "<pasta>/<resto>" (Cat/Dog, sem prefixo CA) -> pasta; sem
    barra nenhuma (categoria rasa, ex. "Idle_Stand_1") -> None, não é uma pasta de item/drop area."""
    parts = animation_name.split("/")
    if parts[0] == "CA":
        return parts[1] if len(parts) >= 3 else None
    return parts[0] if len(parts) >= 2 else None


def build_folder_index(animations: list[str]) -> dict[frozenset[str], list[str]]:
    by_words: dict[frozenset[str], set[str]] = defaultdict(set)
    for a in animations:
        folder = folder_of(a)
        if folder:
            by_words[words(folder)].add(folder)
    return {k: sorted(v) for k, v in by_words.items()}


def match_folder(stripped_class_name: str, folder_index: dict[frozenset[str], list[str]]) -> str | None:
    candidates = folder_index.get(words(stripped_class_name), [])
    return candidates[0] if len(candidates) == 1 else None


def animations_for_folder(folder: str, animations: list[str]) -> list[str]:
    for prefix in (f"CA/{folder}/", f"{folder}/"):
        hits = [a[len(prefix):] for a in animations if a.startswith(prefix)]
        if hits:
            return hits
    return []
