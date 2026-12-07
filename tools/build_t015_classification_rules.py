#!/usr/bin/env python3
"""Reconstrói `tools/data/t015_type_category_rules.json` a partir de todo `objects.jsonl` já
classificado em `out/recon/tasks/T015/SCENE/*/`.

Pra cada `qualified_type` de MonoBehaviour, grava a categoria de voto majoritário entre todos os
objetos que carregam esse script nas cenas já fechadas, mais `total_seen`/`purity` pra auditoria.
Isso funciona como base pro classificador automático (`classify_t015_objects.py`) porque, quando
dois scripts aparecem no MESMO GameObject, a prioridade de categoria (gameplay_logic > gameplay_ui
> ui_infrastructure > auxiliary_data) já resolve a maior parte da variação real -- um script
"genérico" de UI que às vezes aparece sozinho (ui_infrastructure) e às vezes ao lado de um script
de feature (gameplay_logic/gameplay_ui) continua tendo sua categoria "sozinho" correta aqui.

Rodar de novo depois de fechar qualquer lote novo de cenas, pra incorporar as decisões manuais
mais recentes na tabela.
"""
from __future__ import annotations

import collections
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES_PATH = ROOT / "tools/data/t015_type_category_rules.json"
CATEGORY_TIER = {"gameplay_logic": 0, "gameplay_ui": 1, "ui_infrastructure": 2, "auxiliary_data": 3}


def object_category(obj: dict) -> str | None:
    classification = obj.get("classification")
    if isinstance(classification, dict):
        return classification.get("category")
    if isinstance(classification, str):
        return classification
    return None


def iter_classified_objects(scene_dirs: list[Path]):
    for scene_dir in scene_dirs:
        objects_path = scene_dir / "objects.jsonl"
        if not objects_path.exists():
            continue
        for line in objects_path.read_text().splitlines():
            line = line.strip()
            if line:
                yield json.loads(line)


def build_rules(objects: list[dict]) -> dict[str, dict]:
    votes: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for obj in objects:
        category = object_category(obj)
        if category not in CATEGORY_TIER:
            continue
        for component in obj.get("components", []):
            if component.get("unity_type") == "MonoBehaviour" and component.get("qualified_type"):
                votes[component["qualified_type"]][category] += 1

    rules = {}
    for qtype, counter in votes.items():
        total = sum(counter.values())
        majority_category, majority_count = counter.most_common(1)[0]
        rules[qtype] = {
            "category": majority_category,
            "total_seen": total,
            "purity": round(majority_count / total, 3),
        }
    return rules


def main() -> int:
    scene_dirs = sorted((ROOT / "out/recon/tasks/T015/SCENE").glob("*"))
    objects = list(iter_classified_objects(scene_dirs))
    rules = build_rules(objects)
    RULES_PATH.write_text(json.dumps(rules, indent=1, sort_keys=True) + "\n")
    low_purity = {k: v for k, v in rules.items() if v["purity"] < 0.9}
    print(f"{len(rules)} tipos distintos, {len(low_purity)} com purity < 0.9 (revisar se novos)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
