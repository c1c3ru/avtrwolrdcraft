#!/usr/bin/env python3
"""Consolida `out/recon/uncovered_scenes_avatar_classification.json` (#106) numa lista achatada e
priorizada, uma linha por valor de `LevelType` sem interior exportado, em vez dos três JSONs
aninhados por critério (classificação de prédio + evidência de avatar) que hoje é preciso cruzar
na mão pra decidir o que atacar primeiro.

Critério de prioridade, só com evidência já publicada nos comentários de #106 (sem medir nada
novo): avatar real (`with_avatars`) pesa mais que reaproveitar infraestrutura de andar irmão
(`extra_floor_of_covered_building`) - o comentário de 2026-12-03 em #106 já revisou pra baixo a
prioridade inicial de "andar extra" ao ver que só 7 das 16 tinham avatar real. `zero_avatars` e
`no_avatar_map` continuam como estavam (baixa prioridade / situação ambígua que ainda precisa de
mais investigação, não decidida aqui) - isso é o que o critério de aceite de #106 chama de
"preservando cenas em obras e recursos externos como tais": nenhuma linha aqui reclassifica
categoria nem inventa avatar onde o dado diz vazio ou ausente, só ordena o que já existe.

uso: python3 tools/prioritize_uncovered_scenes.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import classify_uncovered_scenes as cus

EXTRA_FLOOR = "extra_floor_of_covered_building"
NEW_BUILDING = "new_building"
TIER_ORDER = [
    (EXTRA_FLOOR, "with_avatars"),
    (NEW_BUILDING, "with_avatars"),
    (EXTRA_FLOOR, "zero_avatars"),
    (NEW_BUILDING, "zero_avatars"),
    (EXTRA_FLOOR, "no_avatar_map"),
    (NEW_BUILDING, "no_avatar_map"),
]
TIER_INDEX = {key: i + 1 for i, key in enumerate(TIER_ORDER)}


def _row(level: int, base: str, building_status: str, category: str, avatar_status: str,
         all_levels: dict[int, str]) -> dict:
    return {
        "level": level,
        "level_name": all_levels[level],
        "base": base,
        "building_status": building_status,
        "category": category,
        "avatar_status": avatar_status,
        "tier": TIER_INDEX[(building_status, avatar_status)],
    }


def rows_for_group(building_status: str, category: str, base: str, uncovered_avatars: dict,
                    all_levels: dict[int, str]) -> list[dict]:
    rows = [_row(level, base, building_status, category, "no_avatar_map", all_levels)
            for level in uncovered_avatars["no_avatar_map"]]
    rows += [_row(level, base, building_status, category, "zero_avatars", all_levels)
             for level in uncovered_avatars["zero_avatars"]]
    for entry in uncovered_avatars["with_avatars"]:
        row = _row(entry["level"], base, building_status, category, "with_avatars", all_levels)
        row["avatars"] = entry["avatars"]
        if "roles" in entry:
            row["roles"] = entry["roles"]
        rows.append(row)
    return rows


def prioritize(classification: dict, all_levels: dict[int, str]) -> list[dict]:
    rows: list[dict] = []
    for group in classification[EXTRA_FLOOR]:
        rows += rows_for_group(EXTRA_FLOOR, EXTRA_FLOOR, group["base"], group["uncovered_avatars"], all_levels)
    for category, groups in classification["new_groups_by_category"].items():
        for group in groups:
            rows += rows_for_group(NEW_BUILDING, category, group["base"], group["uncovered_avatars"], all_levels)
    rows.sort(key=lambda r: (r["tier"], -r.get("avatars", 0), r["base"], r["level"]))
    return rows


def main(argv=None) -> int:
    all_levels = cus.load_all_levels()
    classification = json.loads((ROOT / "out/recon/uncovered_scenes_avatar_classification.json").read_text())
    rows = prioritize(classification, all_levels)
    by_tier: dict[int, int] = {}
    for row in rows:
        by_tier[row["tier"]] = by_tier.get(row["tier"], 0) + 1
    tier_labels = {TIER_INDEX[key]: f"{key[0]}/{key[1]}" for key in TIER_ORDER}
    print(f"{len(rows)} cenas sem interior exportado, priorizadas em {len(by_tier)} tiers: "
          + ", ".join(f"tier {t} ({tier_labels[t]}): {n}" for t, n in sorted(by_tier.items())))
    (ROOT / "out/recon/uncovered_scenes_priority_backlog.json").write_text(
        json.dumps({"tier_order": [list(key) for key in TIER_ORDER], "rows": rows}, indent=1, ensure_ascii=False) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
