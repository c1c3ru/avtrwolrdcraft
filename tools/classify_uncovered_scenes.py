#!/usr/bin/env python3
"""Classifica, por padrão de nome real do enum `PWC.Game.LevelType` (out/cpp2il, 229 entradas),
as cenas que ainda não têm um interior exportado em `client/.../InteriorCatalog.cs` (58 cobertas) -
contribuição pra issue #106 ("classificar as outras 196 cenas e registrar backlog priorizado").

Duas perguntas reais, sem desmontar nada:
  1. É um andar/variante de um prédio JÁ parcialmente coberto (ex. Mall_F2, que falta, quando
     Mall_F1/F3 já estão cobertos), ou é um prédio totalmente novo?
  2. Pra prédios totalmente novos: minigame, transporte/conector, inventário/showroom (tela de
     navegar mobília, não necessariamente um "interior" jogável no sentido usual) ou prédio
     genérico (categoria padrão, não alega saber mais que isso).

A unidade aqui é LevelType. O índice de build levelN tem outra numeração.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

_FLOOR_OR_LEVEL_SUFFIX = re.compile(r"(_F\d+)?_L\d+$")
_ZONE_SUFFIX = re.compile(r"_Z\d+B\d+(L\d+)?$")
_TRAILING_NUMBER = re.compile(r"_\d+$")

_CATEGORY_PATTERNS = [
    ("transporte", re.compile(r"Street|Bus|Train|Airplane|Metro|Dock|Highway|Road", re.I)),
    ("inventario_showroom", re.compile(r"Inventory|ShowRoom", re.I)),
    ("vacation_island", re.compile(r"Island|Vacation|Beach|Resort|Hotel|Cruise|Yacht", re.I)),
]


def base_name(level_type_name: str) -> str:
    n = _FLOOR_OR_LEVEL_SUFFIX.sub("", level_type_name)
    n = _ZONE_SUFFIX.sub("", n)
    n = _TRAILING_NUMBER.sub("", n)
    return n


def classify_base_name(base: str) -> str:
    for category, pattern in _CATEGORY_PATTERNS:
        if pattern.search(base):
            return category
    return "predio_generico"


def load_all_levels() -> dict[int, str]:
    cs = (ROOT / "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Game/LevelType.cs").read_text()
    pairs = re.findall(r"(\w+) = (\d+),", cs)
    return {int(v): k for k, v in pairs if k != "None"}


def catalog_level_types(catalog: str) -> set[int]:
    """Read the dictionary keys consumed by TryGetKey(defaultLevel)."""
    body = re.search(r'\bKeys\s*=\s*new\s+Dictionary<[^>]+>\s*\{(.*?)\}\s*;', catalog, re.S)
    if not body:
        raise ValueError("InteriorCatalog.Keys ausente")
    keys = set()
    for line in body[1].splitlines():
        entry = line.partition("//")[0].strip()
        if not entry:
            continue
        match = re.fullmatch(r'\{\s*(\d+)\s*,\s*"[^"]+"\s*\}\s*,?', entry)
        if not match or int(match[1]) in keys:
            raise ValueError(f"Entrada inválida ou repetida em InteriorCatalog.Keys: {entry}")
        keys.add(int(match[1]))
    if not keys:
        raise ValueError("InteriorCatalog.Keys vazio")
    return keys


def load_mapped_levels() -> set[int]:
    catalog = ROOT / "client/AvatarWorldClient/Assets/Scripts/Core/World/InteriorCatalog.cs"
    return catalog_level_types(catalog.read_text())


def classify_uncovered(all_levels: dict[int, str], mapped_levels: set[int]) -> dict:
    groups: dict[str, list[int]] = {}
    for level, name in all_levels.items():
        groups.setdefault(base_name(name), []).append(level)

    extra_floor_of_covered: list[dict] = []
    new_groups: dict[str, list[dict]] = {}
    for base, levels in groups.items():
        covered = sorted(l for l in levels if l in mapped_levels)
        uncovered = sorted(l for l in levels if l not in mapped_levels)
        if not uncovered:
            continue
        if covered:
            extra_floor_of_covered.append({"base": base, "covered": covered, "uncovered": uncovered})
        else:
            category = classify_base_name(base)
            new_groups.setdefault(category, []).append({"base": base, "uncovered": uncovered})
    return {"extra_floor_of_covered_building": extra_floor_of_covered, "new_groups_by_category": new_groups}


def main(argv=None) -> int:
    levels, mapped = load_all_levels(), load_mapped_levels()
    if mapped - levels.keys():
        raise ValueError(f"Chaves ausentes do enum LevelType: {sorted(mapped - levels.keys())}")
    result = classify_uncovered(levels, mapped)
    extra = sum(len(g["uncovered"]) for g in result["extra_floor_of_covered_building"])
    by_cat = {cat: sum(len(g["uncovered"]) for g in groups)
              for cat, groups in result["new_groups_by_category"].items()}
    print(f"{extra} cenas são andar/variante de prédio já coberto; "
          f"{sum(by_cat.values())} são prédio totalmente novo: {by_cat}")
    (ROOT / "out/recon/uncovered_scenes_classification.json").write_text(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
