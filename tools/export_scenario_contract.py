#!/usr/bin/env python3
"""Gera reports/parity/scenarios/<chave>.json (Fase 0 do plano de paridade por cenário).

Só lê evidência já extraída e comitada (sem datapack.unity3d, sem device):
  - out/recon/interior_npcs.json (gerado por tools/recon_interior_npcs.py a partir de out/mb/*.jsonl.gz):
    avatares (id/x/y) do `LevelSceneAvatarMap` -> D1, status sourced. A aparência tem fonte separada
    (`PremadeCharactersJson` via tools/build_npc_looks.py, ver docs/RECON_INTERIOR_NPCS.md) e não entra
    aqui ainda; quem usar D1 para validar look, não só posição, precisa integrar essa fonte também.
  - tools/data/scene_items.json[levelN]: `LevelItem` (goId/nome/posição) -> D4, status sourced.
    handlers fica [] (regra de aceite de cada LevelDropArea concreta ainda não foi recuperada).
  - Celular/fala/comportamento/música por cenário: ainda não decodificados (ver seção 1 do plano).
    Ficam como listas vazias / status unknown, propositalmente, em vez de inventados.
  - transitions: entrada/saída de cena já tem contrato genérico recuperado (RECON_LOAD_SCENE_CONTRACT.md,
    RECON_WORLD_CLICK_CONTRACT.md); status inferred (é aplicação de uma regra geral a este cenário,
    não uma verificação específica dele).

uso: python3 tools/export_scenario_contract.py <chave> <levelN> --out reports/parity/scenarios/<chave>.json
"""
from __future__ import annotations

import argparse
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import scenario_contract as sc
from interior_item_pilot import resolve


def _resolve_renderer_indexes(scene_items: list[dict], client_renderers: list[dict]) -> dict[int, int | None]:
    """goId -> índice em client_renderers, casando por (nome do GameObject, x, y)
    arredondados — mesma heurística de tools/mark_interior_items.py. Os ids da
    exportação original (scene_items.json) e os índices do cliente (<chave>.json)
    vêm de esquemas diferentes; não são o mesmo número por acaso."""
    by_key = collections.defaultdict(list)
    for i, r in enumerate(client_renderers):
        by_key[(r["go"], round(r["x"], 4), round(r["y"], 4))].append(i)
    out: dict[int, int | None] = {}
    for it in scene_items:
        k = (it["go"], round(it["x"], 4), round(it["y"], 4))
        candidates = by_key.get(k, [])
        out[it["goId"]] = candidates.pop(0) if candidates else None
    return out


def _human_avatars(entry: dict) -> list[dict]:
    """LevelSceneAvatarMap original lista pets junto com avatares humanos (ex.: family_house_t1s1 tem o
    id 900005 em avatars E em pets, nome Cat_A_1); o cliente só modela humanos em <chave>_npcs.json, então
    comparar a lista crua contra ele conta pet como "avatar humano faltando" - falso vermelho."""
    pet_ids = {p["id"] for p in entry.get("pets", [])}
    return [a for a in entry.get("avatars", []) if a["id"] not in pet_ids]


def build(key: str, level: str) -> dict:
    npcs_all = json.loads((ROOT / "out/recon/interior_npcs.json").read_text())
    items_all = json.loads((ROOT / "tools/data/scene_items.json").read_text())

    entry = npcs_all.get(key)
    if entry is None:
        sys.exit(f"'{key}' não está em out/recon/interior_npcs.json (rode tools/recon_interior_npcs.py)")
    if entry["level"] != level:
        sys.exit(f"'{key}' está mapeado para {entry['level']}, não {level} — confira o argumento")

    avatars = [
        {"id": a["id"], "x": a["x"], "y": a["y"], "onPhone": a["onPhone"], "status": "sourced",
         "source": "out/recon/interior_npcs.json"}
        for a in _human_avatars(entry)
    ]

    scene_items = items_all.get(level, {}).get("items", [])
    interior_path = ROOT / f"client/AvatarWorldClient/Assets/Resources/Interiors/{key}/{key}.json"
    client_renderers = json.loads(interior_path.read_text())["renderers"] if interior_path.exists() else []
    resolved = _resolve_renderer_indexes(scene_items, client_renderers) if client_renderers else {}
    if client_renderers:
        pilot = resolve(key, client_renderers, (i for i in resolved.values() if i is not None))
        for item_id in pilot:
            if item_id not in resolved:
                raise ValueError(f"{key}: LevelItem {item_id} do piloto ausente na fonte")
        resolved.update(pilot)
    items = [
        {"id": it["goId"], "tipo": it["go"], "handlers": [], "posicao": {"x": it["x"], "y": it["y"]},
         "client_renderer_index": resolved.get(it["goId"]),
         "status": "sourced", "source": "tools/data/scene_items.json"}
        for it in scene_items
    ]

    transitions = [
        {"name": "enter_from_map", "status": "inferred",
         "basis": "docs/RECON_WORLD_CLICK_CONTRACT.md, docs/RECON_LOAD_SCENE_CONTRACT.md (contrato genérico, não específico deste cenário)"},
        {"name": "return_to_map", "status": "inferred",
         "basis": "docs/RECON_LOAD_SCENE_CONTRACT.md (contrato genérico, não específico deste cenário)"},
    ]

    return {
        "version": 1,
        "scenario": key,
        "source_level": int(level.removeprefix("level")),
        "avatars": avatars,
        "phone": {"apps": []},
        "speech": {"categories": []},
        "behavior": {"animations": []},
        "items": items,
        "music": {"itemSounds": []},
        "transitions": transitions,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("key")
    ap.add_argument("level")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    contract = build(a.key, a.level)
    problems = sc.validate(contract)
    if problems:
        sys.exit("contrato gerado é inválido:\n" + "\n".join(problems))
    out = Path(a.out) if a.out else ROOT / f"reports/parity/scenarios/{a.key}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(contract, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    readiness = sc.dimension_readiness(contract)
    print(json.dumps(readiness, indent=1, ensure_ascii=False))
    print(f"-> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
