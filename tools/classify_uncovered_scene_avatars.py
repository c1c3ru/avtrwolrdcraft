#!/usr/bin/env python3
"""Para as 175 cenas sem interior exportado (`out/recon/uncovered_scenes_classification.json`,
#106), diz quantas já têm avatares reais (`PWC.Level.LevelSceneAvatarMap`) - sem precisar do binário
de cena de nenhuma delas.

`LevelSceneAvatarMap` vive inteiro em `resources.assets` (um arquivo pequeno, já dumpado em
`out/mb/`), com as 229 cenas juntas no mesmo arquivo - diferente de `LevelItem`/`scene_items.json`,
que precisa abrir o `.unity` de cada cena (não disponível aqui pra essas 175, ver LOOP_STATE.md
2026-12-02 "#106"). `m_Name` de cada entrada é literalmente `"Level_" + <chave do enum
PWC.Game.LevelType>` (ex. `LevelType.Bakery_L20 = 35` -> `m_Name == "Level_Bakery_L20"`; o "_L20"
já faz parte do NOME do enum, não é o número de build da cena) - então basta casar pelo nome, sem
mapear `levelN`.

Três resultados por cena, não dois: `with_avatars` (mapa existe, tem avatar - candidata real a
implementar), `zero_avatars` (mapa existe, vazio - cena provavelmente sem personagem, baixa
prioridade pra D1) e `no_avatar_map` (nenhum objeto `LevelSceneAvatarMap` pra esse nome - mesma
situação já vista em algumas das 58 cobertas por `tools/recon_interior_npcs.py`, não é falha desta
análise). Não decide prioridade de implementação nem resolve chave de catálogo - só mede.

uso: python3 tools/classify_uncovered_scene_avatars.py
"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import classify_uncovered_scenes as cus


def load_avatar_maps(path: Path | None = None) -> dict[str, dict]:
    path = path or (ROOT / "out/mb/PWC.Level.LevelSceneAvatarMap.jsonl.gz")
    return {r["m_Name"]: r for r in (json.loads(line) for line in gzip.open(path, "rt"))}


def avatar_count_for(level_value: int, all_levels: dict[int, str], avatar_maps: dict[str, dict]) -> int | None:
    """None = nenhum objeto LevelSceneAvatarMap encontrado pra essa cena (diferente de zero avatares)."""
    name = all_levels.get(level_value)
    if name is None:
        return None
    row = avatar_maps.get("Level_" + name)
    if row is None:
        return None
    return len(row.get("avatars") or [])


def tag_levels(levels: list[int], all_levels: dict[int, str], avatar_maps: dict[str, dict]) -> dict:
    tagged: dict[str, list] = {"with_avatars": [], "zero_avatars": [], "no_avatar_map": []}
    for level in levels:
        count = avatar_count_for(level, all_levels, avatar_maps)
        if count is None:
            tagged["no_avatar_map"].append(level)
        elif count == 0:
            tagged["zero_avatars"].append(level)
        else:
            tagged["with_avatars"].append({"level": level, "avatars": count})
    return tagged


def classify(uncovered: dict, all_levels: dict[int, str], avatar_maps: dict[str, dict]) -> dict:
    extra_floor = [
        {"base": g["base"], "covered": g["covered"], "uncovered": g["uncovered"],
         "uncovered_avatars": tag_levels(g["uncovered"], all_levels, avatar_maps)}
        for g in uncovered["extra_floor_of_covered_building"]
    ]
    new_groups = {
        category: [
            {"base": g["base"], "uncovered": g["uncovered"],
             "uncovered_avatars": tag_levels(g["uncovered"], all_levels, avatar_maps)}
            for g in groups
        ]
        for category, groups in uncovered["new_groups_by_category"].items()
    }
    return {"extra_floor_of_covered_building": extra_floor, "new_groups_by_category": new_groups}


def _totals(groups: list[dict]) -> tuple[int, int, int]:
    with_avatars = sum(len(g["uncovered_avatars"]["with_avatars"]) for g in groups)
    zero_avatars = sum(len(g["uncovered_avatars"]["zero_avatars"]) for g in groups)
    no_map = sum(len(g["uncovered_avatars"]["no_avatar_map"]) for g in groups)
    return with_avatars, zero_avatars, no_map


def main(argv=None) -> int:
    all_levels = cus.load_all_levels()
    uncovered = json.loads((ROOT / "out/recon/uncovered_scenes_classification.json").read_text())
    avatar_maps = load_avatar_maps()
    result = classify(uncovered, all_levels, avatar_maps)

    all_groups = list(result["extra_floor_of_covered_building"])
    for groups in result["new_groups_by_category"].values():
        all_groups.extend(groups)
    with_avatars, zero_avatars, no_map = _totals(all_groups)
    total = with_avatars + zero_avatars + no_map
    print(f"{total} cenas sem interior exportado: {with_avatars} com avatar real "
          f"(candidatas), {zero_avatars} com mapa vazio (baixa prioridade), "
          f"{no_map} sem objeto LevelSceneAvatarMap (mesma situação já vista nas 58 cobertas)")

    (ROOT / "out/recon/uncovered_scenes_avatar_classification.json").write_text(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
