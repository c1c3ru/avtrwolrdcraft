#!/usr/bin/env python3
"""Testa de verdade (não só especula) a hipótese aberta em `tools/classify_missing_items.py`
("SpriteRenderer desabilitado por padrão, estado dependente de interação") pros 678 itens
"missing" de D4 - contribuição pra issue #104.

Nove classes MonoBehaviour do jogo controlam visibilidade condicional por código: sete de
sprite (`PWC.Level.LevelToggleableSprite[OverTime]`, `...LevelEventByIndexToggleableSpriteHandler`,
`Game.Level.LevelSpriteRendererVisibleByWeather`, `...LevelSafePermutationSprite`,
`PWC.LevelToggleViewSpriteRendererForInventoryFlag`, `Game.Level.LevelToggleableSpriteForDuration`)
e duas de GameObject inteiro (`PWC.Level.LevelToggleableGameObject`,
`PWC.Level.LevelUnlockableObject` - achadas num segundo passo, 2026-12-02, por uma varredura ampla
contra TODAS as classes de `out/mb/` nos itens que as 7 primeiras não explicavam; confirmadas por
inspeção manual do JSON, não só por bater o nome: `Blood_Pressure_Monitor` tem
`_onClickSoundName: "Blood_Pressure_Beep"`, `Police_Badge` tem `"Police_Badge_Open_Close"`,
`Stamp_Album` tem `"Book_Open_Close"` - objeto interativo que abre/fecha, sentido temático real,
não coincidência de palavra-chave). Todas já extraídas em `out/mb/*.jsonl.gz`, com `_file` (nome do
arquivo de cena, ex. "level33") e `m_GameObject.m_PathID` (o GameObject dono do componente, na
MESMA cena). Cada `LevelItem` original em `tools/data/scene_items.json` já lista seus
`descendants` (ids de GameObject filhos, extraídos antes por `export_scene_items.py`, sem precisar
abrir nenhum `.unity` de novo aqui).

Não precisa resolver nenhum SpriteRenderer: basta checar, por arquivo de cena, se o
`m_GameObject.m_PathID` de algum desses componentes está no próprio id do item missing ou nos seus
descendentes - é um link estrutural direto, confirmado pelos dados, não inferido.

uso: python3 tools/check_toggle_component_overlap.py
"""
from __future__ import annotations

import collections
import gzip
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TOGGLE_CLASSES = [
    "PWC.Level.LevelToggleableSprite",
    "PWC.Level.LevelToggleableSpriteOverTime",
    "PWC.Level.LevelEventByIndexToggleableSpriteHandler",
    "Game.Level.LevelSpriteRendererVisibleByWeather",
    "Game.Level.LevelSafePermutationSprite",
    "PWC.LevelToggleViewSpriteRendererForInventoryFlag",
    "Game.Level.LevelToggleableSpriteForDuration",
    "PWC.Level.LevelToggleableGameObject",
    "PWC.Level.LevelUnlockableObject",
]


def load_toggle_game_object_ids_by_level(mb_dir: Path | None = None) -> dict[str, dict[str, set[int]]]:
    """{levelN: {classe: {GameObject path_id, ...}}}."""
    mb_dir = mb_dir or (ROOT / "out/mb")
    by_level: dict[str, dict[str, set[int]]] = collections.defaultdict(lambda: collections.defaultdict(set))
    for cls in TOGGLE_CLASSES:
        path = mb_dir / f"{cls}.jsonl.gz"
        if not path.exists():
            continue
        for line in gzip.open(path, "rt"):
            r = json.loads(line)
            level, gid = r.get("_file"), r.get("m_GameObject", {}).get("m_PathID")
            if level and gid:
                by_level[level][cls].add(gid)
    return by_level


def matching_classes(item: dict, toggle_ids_by_class: dict[str, set[int]]) -> list[str]:
    """Classes cujo GameObject está no próprio item ou em algum descendente dele."""
    candidate_ids = set(item.get("descendants", [])) | {item["goId"]}
    return sorted(cls for cls, ids in toggle_ids_by_class.items() if candidate_ids & ids)


def main(argv=None) -> int:
    missing = json.loads((ROOT / "out/recon/missing_items_classification.json").read_text())
    items_all = json.loads((ROOT / "tools/data/scene_items.json").read_text())
    catalog = (ROOT / "client/AvatarWorldClient/Assets/Scripts/Core/World/InteriorCatalog.cs").read_text()
    level_by_key = dict(re.findall(r'"(\w+)" \}, // .*? -> (level\d+)', catalog))
    toggle_by_level = load_toggle_game_object_ids_by_level()

    checked, matches = 0, []
    for key, result in missing.items():
        level = level_by_key.get(key)
        level_items = items_all.get(level, {}).get("items", []) if level else []
        by_id = {it["goId"]: it for it in level_items}
        toggle_ids_by_class = toggle_by_level.get(level, {})
        for gid in result["numbered_duplicate"] + result["single"]:
            item = by_id.get(gid)
            if item is None:
                continue
            checked += 1
            classes = matching_classes(item, toggle_ids_by_class)
            if classes:
                matches.append({"scenario": key, "id": gid, "go": item["go"], "classes": classes})

    print(f"{checked} itens missing checados contra 9 classes de visibilidade condicional: "
          f"{len(matches)} confirmados por link estrutural direto ({len(matches)}/{checked} = "
          f"{100 * len(matches) / checked:.1f}% - a hipótese de 'SpriteRenderer condicional por "
          f"código' NÃO explica a maioria dos itens, pelo menos não por essas 9 classes)")
    for m in matches:
        print(" ", m["scenario"], m["go"], "->", ", ".join(m["classes"]))

    (ROOT / "out/recon/missing_items_toggle_overlap.json").write_text(json.dumps(matches, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
