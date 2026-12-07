#!/usr/bin/env python3
"""Pré-classifica `objects.jsonl` de uma cena T015 usando a tabela de regras agregada em
`tools/data/t015_type_category_rules.json` (ver `build_t015_classification_rules.py`).

Automatiza só o caso mecânico: um GameObject cujos scripts MonoBehaviour já apareceram, com
categoria estável, em cenas T015 anteriores. A categoria de um objeto é a categoria de maior
prioridade (gameplay_logic > gameplay_ui > ui_infrastructure > auxiliary_data) entre os scripts
que ele carrega -- reproduz a regra canônica de "feature real sempre tem prioridade sobre Lit*/UI
genérica incidental" sem precisar repetir a lógica caso a caso.

Um objeto que carrega QUALQUER script MonoBehaviour fora da tabela fica deliberadamente SEM
`classification` (nunca um palpite) -- é exatamente o sinal de que tem uma classe nova nesta cena
que precisa ser lida (out/cpp2il/...) e decidida à mão antes de a cena poder ser fechada. Rodar
este módulo primeiro faz esse "o que falta decidir" aparecer como uma lista curta de nomes de
classe, em vez de ter que olhar objeto por objeto.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES_PATH = ROOT / "tools/data/t015_type_category_rules.json"
CATEGORY_TIER = {"gameplay_logic": 0, "gameplay_ui": 1, "ui_infrastructure": 2, "auxiliary_data": 3}


def load_rules(path: Path = RULES_PATH) -> dict[str, str]:
    raw = json.loads(path.read_text())
    return {qtype: entry["category"] for qtype, entry in raw.items()}


def object_script_types(obj: dict) -> list[str]:
    return [c["qualified_type"] for c in obj.get("components", [])
            if c.get("unity_type") == "MonoBehaviour" and c.get("qualified_type")]


def classify_object(obj: dict, rules: dict[str, str]) -> dict | None:
    """Retorna {"category", "rationale"} pela regra automática, ou None se algum script do
    objeto não está em `rules` (precisa de decisão manual)."""
    scripts = object_script_types(obj)
    if not scripts:
        return {"category": "auxiliary_data",
                "rationale": "No MonoBehaviour component at all; treated as plain scene-graph/transform node."}

    categories = {}
    for script in scripts:
        if script not in rules:
            return None
        categories[script] = rules[script]

    best_category = min(categories.values(), key=lambda c: CATEGORY_TIER[c])
    deciding = sorted(s for s, c in categories.items() if c == best_category)
    if best_category == "gameplay_logic":
        rationale = (f"Feature logic: {', '.join(deciding)} drives real gameplay/level "
                     "behaviour; any co-occurring LightSystem.Lit*/marker component is incidental.")
    elif best_category == "gameplay_ui":
        rationale = f"Feature-specific UI/menu/button script: {', '.join(deciding)}."
    elif best_category == "ui_infrastructure":
        rationale = f"Generic engine/UI infrastructure script(s): {', '.join(sorted(categories))}."
    else:
        rationale = ("Carries only light-response, rig, or PD*/CShapes marker components -- "
                      "pure decoration/metadata, no feature script.")
    return {"category": best_category, "rationale": rationale}


def classify_scene(objects: list[dict], rules: dict[str, str]) -> tuple[list[dict], set[str]]:
    unresolved_types: set[str] = set()
    out = []
    for obj in objects:
        result = classify_object(obj, rules)
        new_obj = dict(obj)
        if result is None:
            unresolved_types.update(t for t in object_script_types(obj) if t not in rules)
        else:
            new_obj["classification"] = result
        out.append(new_obj)
    return out, unresolved_types


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--objects-jsonl", required=True, type=Path,
                         help="objects.jsonl de origem (ex.: out/recon/tasks/T042/scene-contracts/levelNNN/objects.jsonl)")
    parser.add_argument("--out", required=True, type=Path,
                         help="destino do objects.jsonl classificado")
    parser.add_argument("--extra-rules", type=Path,
                         help="JSON {qualified_type: category} com regras específicas desta cena, aplicadas antes da tabela global")
    args = parser.parse_args(argv)

    rules = load_rules()
    if args.extra_rules:
        rules = {**rules, **json.loads(args.extra_rules.read_text())}

    objects = [json.loads(line) for line in args.objects_jsonl.read_text().splitlines() if line.strip()]
    classified, unresolved = classify_scene(objects, rules)

    if unresolved:
        print("Scripts sem regra conhecida -- decida a categoria lendo o C# decompilado e passe "
              "via --extra-rules antes de rodar de novo:", file=sys.stderr)
        for script in sorted(unresolved):
            print(f"  {script}", file=sys.stderr)
        return 1

    args.out.write_text("\n".join(json.dumps(obj) for obj in classified) + "\n")
    print(f"{len(classified)} objetos classificados, 0 pendentes -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
