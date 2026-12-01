#!/usr/bin/env python3
"""Contrato de cenário: paridade por cenário entre o original e o cliente.

Fase 0 do `docs/PLANO_PARIDADE_CENARIOS_2026-11-30.md`. Cada dado afirmado leva um
`status`: sourced (lido do dado original), inferred (deduzido do código), unknown
(não decodificado). Vocabulário adaptado de `tools/recon_contract.py`.

Um campo `unknown` nunca faz um teste de paridade ficar vermelho nem verde: a
dimensão correspondente (D1..D6) só é testável quando tem pelo menos uma entrada
`sourced` ou `inferred`.

Uso:
  scenario_contract.py validate reports/parity/scenarios/cabin.json
  scenario_contract.py readiness reports/parity/scenarios/cabin.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

STATUSES = {"sourced", "inferred", "unknown"}

# Nome da dimensão (ver seção 2 do plano) -> campos do contrato que a alimentam.
DIMENSIONS = {
    "D1": ("avatars",),
    "D2": ("phone.apps",),
    "D3": ("speech.categories", "behavior.animations"),
    "D4": ("items",),
    "D5": ("music.itemSounds",),
    "D6": ("transitions",),
}

ITEM_REQUIRED = ("id", "tipo", "handlers", "posicao")
TOP_LEVEL_KEYS = {"version", "scenario", "source_level", "avatars", "phone", "speech",
                  "behavior", "items", "music", "transitions"}


def _entries(c: dict, field: str) -> list:
    """Resolve 'phone.apps' etc. para a lista de entradas; [] se a seção não existir."""
    node = c
    for part in field.split("."):
        if not isinstance(node, dict) and not isinstance(node, list):
            return []
        node = node.get(part, []) if isinstance(node, dict) else node
    return node if isinstance(node, list) else []


def _check_entry(entry: dict, where: str, required: tuple[str, ...] = ()) -> list[str]:
    p: list[str] = []
    if not isinstance(entry, dict):
        return [f"{where}: deve ser objeto"]
    st = entry.get("status")
    if st not in STATUSES:
        p.append(f"{where}.status: deve ser um de {sorted(STATUSES)}")
    for key in required:
        if key not in entry:
            p.append(f"{where}: falta '{key}'")
    return p


def validate(c: object) -> list[str]:
    p: list[str] = []
    if not isinstance(c, dict):
        return ["contrato: deve ser um objeto JSON"]
    for k in c.keys() - TOP_LEVEL_KEYS:
        p.append(f"contrato: chave desconhecida '{k}'")
    if c.get("version") != 1:
        p.append("contrato.version: deve ser 1")
    if not isinstance(c.get("scenario"), str) or not c["scenario"].strip():
        p.append("contrato.scenario: deve ser texto não vazio")

    for i, a in enumerate(c.get("avatars", [])):
        p += _check_entry(a, f"avatars[{i}]")
    for i, it in enumerate(c.get("items", [])):
        p += _check_entry(it, f"items[{i}]", ITEM_REQUIRED)
    for i, t in enumerate(c.get("transitions", [])):
        p += _check_entry(t, f"transitions[{i}]")
    for i, app in enumerate((c.get("phone") or {}).get("apps", [])):
        p += _check_entry(app, f"phone.apps[{i}]")
    for i, cat in enumerate((c.get("speech") or {}).get("categories", [])):
        p += _check_entry(cat, f"speech.categories[{i}]")
    for i, an in enumerate((c.get("behavior") or {}).get("animations", [])):
        p += _check_entry(an, f"behavior.animations[{i}]")
    for i, snd in enumerate((c.get("music") or {}).get("itemSounds", [])):
        p += _check_entry(snd, f"music.itemSounds[{i}]")
    return p


def dimension_readiness(c: dict) -> dict:
    """Por dimensão D1..D6: total de entradas, quantas são unknown, e se é testável
    (tem ao menos uma entrada sourced/inferred). Não compara nada contra o cliente."""
    out = {}
    for dim, fields in DIMENSIONS.items():
        entries = [e for f in fields for e in _entries(c, f)]
        unknown = sum(1 for e in entries if isinstance(e, dict) and e.get("status") == "unknown")
        total = len(entries)
        out[dim] = {
            "total": total,
            "unknown": unknown,
            "testable": (total - unknown) > 0,
        }
    return out


def _load(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("validate", "readiness"):
        s = sub.add_parser(name)
        s.add_argument("contract")
    a = ap.parse_args(argv)
    c = _load(a.contract)
    if a.cmd == "validate":
        problems = validate(c)
        if problems:
            print("\n".join(problems), file=sys.stderr)
            return 1
        print("ok")
        return 0
    if a.cmd == "readiness":
        problems = validate(c)
        if problems:
            print("\n".join(problems), file=sys.stderr)
            return 1
        print(json.dumps(dimension_readiness(c), indent=1, ensure_ascii=False))
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
