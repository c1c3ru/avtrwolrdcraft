#!/usr/bin/env python3
"""Classifica os itens "missing" de D4 (reports/parity/scenario_state.json) em grupos reais,
só por evidência já disponível (sem desmontar nada):

  - "numbered_duplicate": o nome do GameObject original termina em " (N)" (ex. "Fork_Z2B5L1 (3)") -
    confirmado por amostra manual (cabin: Fork/Spoon/Knife/Carrot/Cucumber) que são várias instâncias
    da MESMA posição ou posições quase idênticas, usando um ÚNICO sprite compartilhado (sem sufixo),
    sem nenhuma instância renderizada individualmente - não é falha de exportação de asset, o sprite
    existe; é um grupo de clutter (ex. talheres numa gaveta).
  - "single": nome sem sufixo numerado. Dividido em dois (2026-12-02, achado ao revisar os nomes de
    verdade): "unique" (nome aparece uma vez só no cenário) e "bare_duplicate" (MESMO nome, SEM
    sufixo " (N)", aparece mais de uma vez - ex. 10× "Sugar_Pack_L20" na padaria, 3× "Glass_05_L48"
    na loja de móveis). É o mesmo padrão de clutter do `numbered_duplicate`, só que sem a convenção
    de nome numerada - contar isso como "único" escondia que boa parte do "single" original (41 de
    419) também é repetição, não prop distinto.

Confirmado por leitura de tools/export_scene_items.py (linha ~146): a lista original
(tools/data/scene_items.json) já filtra por `chain_active(gid)` - ou seja, os itens "missing" aqui
JÁ ESTAVAM ativos na hierarquia original (não é GameObject.active=false). A causa real de estarem
fora do renderer do cliente não foi confirmada (precisaria achar e ler o exportador exato de
<chave>.json, não localizado nesta investigação). A hipótese de "visibilidade/estado condicional por código" foi TESTADA de verdade em
`tools/check_toggle_component_overlap.py` (2026-12-02) contra 9 classes reais que fazem isso no
jogo - só 8/678 (1,2%) batem, então está REFUTADA como explicação geral (só explica casos pontuais
e temáticos - cofre, crachá de polícia, álbum de selo, medidor de pressão -, não a maioria). A
causa dos outros 670 continua desconhecida.

ATUALIZAÇÃO 2026-12-04: causa comprovada pros 678 em tools/classify_missing_items_cause.py (+ via
independente tools/verify_missing_items_cause_unitypy.py): 662 têm o sprite num GameObject FILHO e
tools/mark_interior_items.py só marca o renderer do próprio GameObject do LevelItem; 15 são só Spine;
1 cai na heurística "night" de export_world_map.py. A hipótese "oculto/condicional" está refutada.
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_NUMBERED_SUFFIX = re.compile(r" \(\d+\)$")


def is_numbered_duplicate(go_name: str) -> bool:
    return bool(_NUMBERED_SUFFIX.search(go_name))


def split_bare_name_duplicates(single_ids: list[int], by_id: dict[int, str]) -> dict:
    """Separa, dentro de uma lista já filtrada de ids "single", os que repetem o mesmo nome (sem
    sufixo numerado) de verdadeiros nomes únicos no cenário."""
    counts = collections.Counter(by_id[gid] for gid in single_ids)
    unique, bare_duplicate = [], []
    for gid in single_ids:
        (bare_duplicate if counts[by_id[gid]] > 1 else unique).append(gid)
    return {"unique": unique, "bare_duplicate": bare_duplicate}


def classify_missing_for_level(missing_ids: list[int], level_items: list[dict]) -> dict:
    by_id = {it["goId"]: it["go"] for it in level_items}
    numbered, single, unknown_id = [], [], []
    for gid in missing_ids:
        name = by_id.get(gid)
        if name is None:
            unknown_id.append(gid)
        elif is_numbered_duplicate(name):
            numbered.append(gid)
        else:
            single.append(gid)
    return {"numbered_duplicate": numbered, "single": single, "unknown_id": unknown_id,
            **split_bare_name_duplicates(single, by_id)}


def main(argv=None) -> int:
    state = json.loads((ROOT / "reports/parity/scenario_state.json").read_text())
    catalog = (ROOT / "client/AvatarWorldClient/Assets/Scripts/Core/World/InteriorCatalog.cs").read_text()
    level_by_key = dict(re.findall(r'"(\w+)" \}, // .*? -> (level\d+)', catalog))
    items_all = json.loads((ROOT / "tools/data/scene_items.json").read_text())

    totals = {"numbered_duplicate": 0, "single": 0, "unknown_id": 0, "unique": 0, "bare_duplicate": 0}
    out: dict[str, dict] = {}
    for key, dims in state.items():
        d4 = dims.get("D4", {})
        if d4.get("state") != "red":
            continue
        m = re.search(r"missing=\[([^\]]*)\]", d4.get("last_note", ""))
        missing_ids = [int(x) for x in m.group(1).split(", ") if x] if m and m.group(1) else []
        level = level_by_key.get(key)
        level_items = items_all.get(level, {}).get("items", []) if level else []
        result = classify_missing_for_level(missing_ids, level_items)
        out[key] = result
        for k in totals:
            totals[k] += len(result[k])

    print(f"{len(out)} interiores red, {totals['numbered_duplicate'] + totals['single']} itens missing: "
          f"{totals['numbered_duplicate']} duplicado-numerado, {totals['single']} sem sufixo "
          f"({totals['unique']} único de verdade, {totals['bare_duplicate']} repetido sem sufixo), "
          f"{totals['unknown_id']} id não encontrado")
    (ROOT / "out/recon/missing_items_classification.json").write_text(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
