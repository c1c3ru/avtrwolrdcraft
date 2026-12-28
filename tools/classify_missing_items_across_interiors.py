#!/usr/bin/env python3
"""Generaliza tools/classify_cabin_missing_items.py (#199) pros 44 interiores de
out/recon/missing_items_cause.json, não só a cabin - responde ao bullet de aceite da #199
"documentar os... restantes, incluindo grupos [e] sobreposições" pro D4 inteiro, sem decidir a
política de clutter (isso é a #217) nem mexer no piloto em runtime.

Reusa `classify()`/`visible_children()` de tools/classify_cabin_missing_items.py (já coberto por
testes próprios) - a única mudança é rodar pra cada chave do catálogo, não só "cabin". Pra
qualquer chave que não seja "cabin", `interior_item_pilot.resolve()` devolve `{}` por design ("não
adivinha se a extração mudar") - então hoje só a cabin tem itens já resolvidos pelo piloto; as
outras 43 ficam classificadas em safe/clutter/ambíguo/compartilhado com não candidato.
A #217 decide a política de clutter antes de qualquer extensão do piloto.

uso: python3 tools/classify_missing_items_across_interiors.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INTERIORS = ROOT / "client/AvatarWorldClient/Assets/Resources/Interiors"
sys.path.insert(0, str(Path(__file__).parent))
from classify_cabin_missing_items import classify
from interior_item_pilot import resolve


def build(cause: dict) -> dict:
    by_interior = {}
    totals = {"remaining_total": 0, "safe_unique_renderer": 0, "shared_renderer_clutter_items": 0,
              "shared_renderer_clutter_groups": 0, "ambiguous_visible_children": 0,
              "shared_with_non_candidate": 0}
    for key, items in cause["items"].items():
        renderers = json.loads((INTERIORS / key / f"{key}.json").read_text())["renderers"]
        resolved_ids = set(resolve(key, renderers))
        remaining = [item for item in items if item["goId"] not in resolved_ids]
        result = classify(items, resolved_ids)
        clutter_items = sum(len(v) for v in result["shared_renderer_clutter"].values())

        by_interior[key] = {
            "resolved_by_pilot": sorted(resolved_ids),
            "remaining_total": len(remaining),
            "safe_unique_renderer": len(result["safe_unique_renderer"]),
            "shared_renderer_clutter_groups": len(result["shared_renderer_clutter"]),
            "shared_renderer_clutter_items": clutter_items,
            "ambiguous_visible_children": len(result["ambiguous_visible_children"]),
            "shared_with_non_candidate": len(result["shared_with_non_candidate"]),
        }
        totals["remaining_total"] += len(remaining)
        totals["safe_unique_renderer"] += len(result["safe_unique_renderer"])
        totals["shared_renderer_clutter_items"] += clutter_items
        totals["shared_renderer_clutter_groups"] += len(result["shared_renderer_clutter"])
        totals["ambiguous_visible_children"] += len(result["ambiguous_visible_children"])
        totals["shared_with_non_candidate"] += len(result["shared_with_non_candidate"])

    return {"totals": totals, "by_interior": by_interior}


def main(argv=None) -> int:
    cause = json.loads((ROOT / "out/recon/missing_items_cause.json").read_text())
    report = build(cause)
    t = report["totals"]
    interiors_with_clutter = sum(1 for v in report["by_interior"].values()
                                  if v["shared_renderer_clutter_groups"] > 0)
    print(f"{len(report['by_interior'])} interiores, {t['remaining_total']} itens restantes: "
          f"{t['safe_unique_renderer']} com renderer único e exclusivo, "
          f"{t['shared_renderer_clutter_items']} em {t['shared_renderer_clutter_groups']} grupos de "
          f"clutter com renderer compartilhado (em {interiors_with_clutter} interiores), "
          f"{t['ambiguous_visible_children']} com contagem de filho visível != 1, "
          f"{t['shared_with_non_candidate']} compartilhando renderer com itens não candidatos")
    (ROOT / "out/recon/missing_items_classification_all_interiors.json").write_text(
        json.dumps(report, indent=1, ensure_ascii=False) + "\n"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
