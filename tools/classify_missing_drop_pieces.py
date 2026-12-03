#!/usr/bin/env python3
"""Pra que categoria pertencem as peças dos drops de roupa (`ClothesDropGiftsWidget`) que ainda não
existem no catálogo do editor - contribuição pra issues #105/#107, que citavam só "~metade (189 de
378)" e uma lista solta de exemplos ("bolsas, piercings, chapeus, vestidos") sem contagem exata.

O id de cada peça já embute a categoria no próprio nome (ex. `accessories_body_bags_105` ->
categoria `accessories_body_bags`), herdado de `skinName.lower().replace("/", "_")` em
`tools/export_clothes_drops.py` - então a classificação é exata (tira o sufixo numérico), não um
palpite por palavra-chave como em outras classificações desta sessão.

uso: python3 tools/classify_missing_drop_pieces.py
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DROPS = ROOT / "client/AvatarWorldClient/Assets/Resources/ClothesDrops/drops.json"
CATALOG = ROOT / "client/AvatarWorldClient/Assets/Resources/AvatarSpine/clothing-manifest.json"

_TRAILING_NUMBER = re.compile(r"_\d+$")


def category_of(piece_id: str) -> str:
    return _TRAILING_NUMBER.sub("", piece_id)


def all_drop_piece_ids(drops: dict) -> set[str]:
    return {item for store in drops["stores"] for drop in store["drops"] for item in drop["items"]}


def classify_missing(drop_ids: set[str], catalog_ids: set[str]) -> dict:
    missing = drop_ids - catalog_ids
    by_category: dict[str, list[str]] = collections.defaultdict(list)
    for piece_id in missing:
        by_category[category_of(piece_id)].append(piece_id)
    return {cat: sorted(ids) for cat, ids in by_category.items()}


def main(argv=None) -> int:
    drops = json.loads(DROPS.read_text())
    catalog = json.loads(CATALOG.read_text())
    drop_ids = all_drop_piece_ids(drops)
    catalog_ids = {item["id"] for item in catalog["items"]}

    result = classify_missing(drop_ids, catalog_ids)
    missing_total = sum(len(v) for v in result.values())
    existing_total = len(drop_ids) - missing_total
    counts = {cat: len(ids) for cat, ids in sorted(result.items(), key=lambda kv: -len(kv[1]))}
    print(f"{len(drop_ids)} peças de drop no total: {existing_total} já existem no catálogo do "
          f"editor, {missing_total} não - por categoria: {counts}")

    (ROOT / "out/recon/missing_drop_pieces_classification.json").write_text(
        json.dumps(result, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
