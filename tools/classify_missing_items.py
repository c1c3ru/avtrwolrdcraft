#!/usr/bin/env python3
"""Classifica os itens "missing" de D4 (reports/parity/scenario_state.json) em dois grupos reais,
só por evidência já disponível (sem desmontar nada):

  - "numbered_duplicate": o nome do GameObject original termina em " (N)" (ex. "Fork_Z2B5L1 (3)") -
    confirmado por amostra manual (cabin: Fork/Spoon/Knife/Carrot/Cucumber) que são várias instâncias
    da MESMA posição ou posições quase idênticas, usando um ÚNICO sprite compartilhado (sem sufixo),
    sem nenhuma instância renderizada individualmente - não é falha de exportação de asset, o sprite
    existe; é um grupo de clutter (ex. talheres numa gaveta).
  - "single": nome sem sufixo numerado, instância única na cena.

Confirmado por leitura de tools/export_scene_items.py (linha ~146): a lista original
(tools/data/scene_items.json) já filtra por `chain_active(gid)` - ou seja, os itens "missing" aqui
JÁ ESTAVAM ativos na hierarquia original (não é GameObject.active=false). A causa real de estarem
fora do renderer do cliente não foi confirmada (precisaria achar e ler o exportador exato de
<chave>.json, não localizado nesta investigação) - fica como hipótese forte (SpriteRenderer
desabilitado por padrão, estado dependente de interação), não um fato, até alguém confirmar.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_NUMBERED_SUFFIX = re.compile(r" \(\d+\)$")


def is_numbered_duplicate(go_name: str) -> bool:
    return bool(_NUMBERED_SUFFIX.search(go_name))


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
    return {"numbered_duplicate": numbered, "single": single, "unknown_id": unknown_id}


def main(argv=None) -> int:
    state = json.loads((ROOT / "reports/parity/scenario_state.json").read_text())
    catalog = (ROOT / "client/AvatarWorldClient/Assets/Scripts/Core/World/InteriorCatalog.cs").read_text()
    level_by_key = dict(re.findall(r'"(\w+)" \}, // .*? -> (level\d+)', catalog))
    items_all = json.loads((ROOT / "tools/data/scene_items.json").read_text())

    totals = {"numbered_duplicate": 0, "single": 0, "unknown_id": 0}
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

    print(f"{len(out)} interiores red, {sum(totals.values())} itens missing: "
          f"{totals['numbered_duplicate']} duplicado-numerado, {totals['single']} único, "
          f"{totals['unknown_id']} id não encontrado")
    (ROOT / "out/recon/missing_items_classification.json").write_text(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
