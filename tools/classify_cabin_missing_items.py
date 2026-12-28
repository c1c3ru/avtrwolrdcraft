#!/usr/bin/env python3
"""Classifica, com evidência (não palpite), os itens do piloto de arrasto da cabin (#104/#199) que
ainda faltam depois dos dois já resolvidos pelo piloto (`interior_item_pilot.resolve`) - documenta
o bullet de aceite da #199 "documentar os 42 restantes, incluindo grupos [e] sobreposições", sem
mexer no piloto nem no comportamento em runtime.

`tools/classify_missing_items_cause.py` (ATUALIZAÇÃO 2026-12-04) já provou a causa: os 44 itens da
cabin são todos `child_sprite_not_marked`, cada um com exatamente um sprite filho visível no
cliente (`in_world=True`). O que faltava responder: esse sprite filho também é EXCLUSIVO do item, ou
o mesmo `client_index` (o índice do renderer já exportado em `cabin.json`, o mesmo valor que
`interior_item_pilot.resolve()` devolveria) é compartilhado por mais de um `LevelItem` do original?

Quando o índice se repete entre vários goIds, são vários itens lógicos do original desenhados com UM
SÓ sprite no cliente - clutter de verdade (confirma por evidência, não palpite, a suspeita já
registrada em `classify_missing_items.py` pros nomes com sufixo " (N)": "promover todos os
descendentes como itens independentes confundiria identidade e comportamento"). Quando não repete entre TODOS os itens do relatório, incluindo os resolvidos e os que têm
vários filhos visíveis, o sprite é candidato a uma futura extensão do piloto. Um índice
compartilhado com um item fora do grupo de candidato único deve ficar separado de clutter
simples. A exclusividade é limitada ao recorte histórico de filhos; exige aceite de runtime.

uso: python3 tools/classify_cabin_missing_items.py
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CABIN = ROOT / "client/AvatarWorldClient/Assets/Resources/Interiors/cabin"
sys.path.insert(0, str(Path(__file__).parent))
from interior_item_pilot import resolve


def visible_children(item: dict) -> list[dict]:
    return [child for child in item["child_srs"] if child.get("in_world")]


def classify(cabin_items: list[dict], resolved_ids: set[int]) -> dict:
    # Build ownership from ALL historical visible child references, including
    # resolved and multi-child items. Excluding them first can promote a
    # shared renderer as an exclusive drag candidate.
    owners_by_index: dict[int, set[int]] = collections.defaultdict(set)
    for item in cabin_items:
        for child in visible_children(item):
            owners_by_index[child["client_index"]].add(item["goId"])
    remaining = [item for item in cabin_items if item["goId"] not in resolved_ids]
    ambiguous_children: list[dict] = []
    by_index: dict[int, list[dict]] = collections.defaultdict(list)
    for item in remaining:
        visible = visible_children(item)
        entry = {"goId": item["goId"], "name": item["name"], "name_group": item["name_group"]}
        if len(visible) != 1:
            ambiguous_children.append({**entry, "visible_children": len(visible)})
            continue
        entry["client_index"] = visible[0]["client_index"]
        entry["sprite"] = visible[0]["sprite_file"]
        by_index[visible[0]["client_index"]].append(entry)

    safe_unique_renderer = []
    shared_renderer_clutter = {}
    shared_with_non_candidate = []
    for index, group in by_index.items():
        other_ids = sorted(owners_by_index[index] - {entry["goId"] for entry in group})
        if other_ids:
            shared_with_non_candidate.extend({**entry, "other_go_ids": other_ids} for entry in group)
        elif len(group) == 1:
            safe_unique_renderer.append(group[0])
        else:
            shared_renderer_clutter[str(index)] = group
    return {
        "safe_unique_renderer": sorted(safe_unique_renderer, key=lambda e: e["goId"]),
        "shared_renderer_clutter": dict(sorted(shared_renderer_clutter.items(), key=lambda kv: int(kv[0]))),
        "ambiguous_visible_children": ambiguous_children,
        "shared_with_non_candidate": sorted(shared_with_non_candidate, key=lambda e: e["goId"]),
    }


def main(argv=None) -> int:
    renderers = json.loads((CABIN / "cabin.json").read_text())["renderers"]
    resolved_ids = set(resolve("cabin", renderers))
    cause = json.loads((ROOT / "out/recon/missing_items_cause.json").read_text())
    cabin_items = cause["items"]["cabin"]
    result = classify(cabin_items, resolved_ids)

    remaining_total = len(cabin_items) - len(resolved_ids)
    clutter_items = sum(len(v) for v in result["shared_renderer_clutter"].values())
    print(f"{remaining_total} itens restantes da cabin (piloto já resolveu {sorted(resolved_ids)}): "
          f"{len(result['safe_unique_renderer'])} com renderer único e exclusivo (mesma prova do piloto), "
          f"{clutter_items} em {len(result['shared_renderer_clutter'])} grupos de clutter com renderer "
          f"compartilhado, {len(result['ambiguous_visible_children'])} com contagem de filho visível "
          f"diferente de 1 (precisa de outra análise), "
          f"{len(result['shared_with_non_candidate'])} compartilhando renderer com itens não candidatos")

    (ROOT / "out/recon/cabin_missing_items_classification.json").write_text(
        json.dumps({"resolved_by_pilot": sorted(resolved_ids), "remaining_total": remaining_total, **result},
                   indent=1, ensure_ascii=False) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
