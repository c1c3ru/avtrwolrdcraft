#!/usr/bin/env python3
"""Agrupa, por palavra-chave do NOME real do GameObject, os 378 itens "single/unique" de D4
(`out/recon/missing_items_classification.json`, já separados de clutter numerado e clutter
repetido-sem-sufixo - ver `tools/classify_missing_items.py`) - contribuição pra issue #104.

Mesma ideia e mesmo limite honesto de `tools/classify_uncovered_scenes.py` pra #106: agrupa e
rotula pra priorizar, não decide nada sobre handler/implementação, e a palavra-chave é só do NOME -
dois itens no mesmo grupo podem ter mecanismos de jogo completamente diferentes. Os 378 nomes
cobrem praticamente todos os 44 cenários (não há 1 padrão dominante) - a leitura manual da lista
completa (ver `LOOP_STATE.md` 2026-12-02) guiou as 7 categorias abaixo; o resto cai em "outros"
(~1/6 do total), sem forçar encaixe.

uso: python3 tools/classify_unique_missing_items.py
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

_CATEGORY_PATTERNS = [
    ("cozinha_comida", re.compile(
        r"Food_|Sugar|Flour|Dough|Rolling_Pin|Tea_?Pot|Measuring_Spoon|Whisk|Spoon|Fork|Knife|"
        r"Cup_|Glass_|Napkin|Pepper|Salt_|Squeezer|Juicer|Kettle|Ladle|Cookie|Donut|Tray_|Mug_|"
        r"Pizza_Spatula|Dish_Drying|Plastic_Spoon", re.I)),
    ("higiene", re.compile(
        r"Tooth|Shampoo|Soap|Comb|Brush|Alcogel|Makeup|Cream|SunScreen|Mop_|Shower_Gel|"
        r"Hair_Curler", re.I)),
    ("brinquedo_e_lazer", re.compile(
        r"Hula_Hoop|Skateboard|Balloon|Plushie|Toddler_Car|Yarn_Ball|Sticker_Pack|Umbrella|"
        r"GraffitiColorSpray|Pencil_Case", re.I)),
    ("pet_shop", re.compile(
        r"Aquarium|Pet_Bath|Pet_Shampoo|Pet_Body_Soap|Pet_Shop_Bag|Pet_House|Cat_Tower|"
        r"Bunny_Bag|Fish_Food", re.I)),
    ("bolsa_mochila", re.compile(r"Backpack|Bagpack|Bag_|Suitcase", re.I)),
    ("oficina_documento", re.compile(
        r"Case_Folder|Stamp_Album|Judges_Gavel|Police_Badge|Whiteboard|Pen_Glass|ETicket|"
        r"Traffic_Wand|Squeegee|Scout_Badge|Hospital_Folder|Tear_Off_Flyer|Lawyer_Bag|CEO_Case|"
        r"Evidance_Bag|Keychain", re.I)),
    ("medico", re.compile(r"Blood_Pressure|Iv_Stand|First_Aid|Face_Mask_Spawner|Metal_Detector", re.I)),
]


def classify_name(name: str) -> str:
    for category, pattern in _CATEGORY_PATTERNS:
        if pattern.search(name):
            return category
    return "outros"


def classify_unique_items(unique_by_scenario: dict[str, list[dict]]) -> dict:
    """unique_by_scenario: {chave: [{"id": int, "go": str}, ...]}."""
    by_category: dict[str, list[dict]] = collections.defaultdict(list)
    for key, entries in unique_by_scenario.items():
        for e in entries:
            by_category[classify_name(e["go"])].append({"scenario": key, "id": e["id"], "go": e["go"]})
    return dict(by_category)


def main(argv=None) -> int:
    missing = json.loads((ROOT / "out/recon/missing_items_classification.json").read_text())
    items_all = json.loads((ROOT / "tools/data/scene_items.json").read_text())
    catalog = (ROOT / "client/AvatarWorldClient/Assets/Scripts/Core/World/InteriorCatalog.cs").read_text()
    level_by_key = dict(re.findall(r'"(\w+)" \}, // .*? -> (level\d+)', catalog))

    unique_by_scenario: dict[str, list[dict]] = {}
    for key, result in missing.items():
        level = level_by_key.get(key)
        level_items = items_all.get(level, {}).get("items", []) if level else []
        by_id = {it["goId"]: it["go"] for it in level_items}
        unique_by_scenario[key] = [{"id": gid, "go": by_id[gid]} for gid in result["unique"]]

    by_category = classify_unique_items(unique_by_scenario)
    total = sum(len(v) for v in by_category.values())
    counts = {cat: len(v) for cat, v in sorted(by_category.items(), key=lambda kv: -len(kv[1]))}
    print(f"{total} itens únicos classificados por nome: {counts}")

    (ROOT / "out/recon/unique_missing_items_classification.json").write_text(
        json.dumps(by_category, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
