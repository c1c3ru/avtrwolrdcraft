#!/usr/bin/env python3
"""Harness L1 (Dados) do plano de paridade por cenário: compara um contrato
(reports/parity/scenarios/<chave>.json) com os dados atuais do cliente e atualiza
reports/parity/scenario_state.json.

Só compara contagens/ids (L1). Comportamento (L2) e execução (L3/L4) ficam para outro
harness, como o plano prevê. Uma dimensão sem dado comparável do cliente, ou cujo
contrato só tem entradas `unknown`, não vira vermelho nem verde: fica `unknown`.

uso: python3 tools/parity_scenarios.py <chave>
     (lê reports/parity/scenarios/<chave>.json e
      client/AvatarWorldClient/Assets/Resources/Interiors/<chave>/<chave>_{items,npcs}.json)
"""
from __future__ import annotations

import argparse
import datetime
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import scenario_contract as sc


def _testable_ids(entries, id_key):
    return {e[id_key] for e in entries if e.get("status") != "unknown"}


def grade_avatars(contract: dict, client_npcs: dict | None) -> dict:
    ids = _testable_ids(contract.get("avatars", []), "id")
    if not ids or client_npcs is None:
        return {"state": "unknown", "missing": [], "extra": []}
    client_ids = {n["id"] for n in client_npcs.get("npcs", [])}
    missing = sorted(ids - client_ids)
    extra = sorted(client_ids - ids)
    return {"state": "green" if not missing and not extra else "red", "missing": missing, "extra": extra}


def grade_items(contract: dict, client_items: dict | None) -> dict:
    """Compara pelo `client_renderer_index` resolvido na exportação (índice do item no
    <chave>.json do cliente), não pelo `id` do contrato: os dois vêm de esquemas de
    numeração diferentes (goId da extração original × índice no array de renderers do
    cliente) — ver tools/export_scenario_contract.py."""
    entries = [e for e in contract.get("items", []) if e.get("status") != "unknown"]
    if not entries or client_items is None:
        return {"state": "unknown", "missing": [], "extra": [], "contract_total": len(entries), "client_total": 0}
    unresolved = sorted(e["id"] for e in entries if e.get("client_renderer_index") is None)
    resolved_idx = {e["client_renderer_index"]: e["id"] for e in entries if e.get("client_renderer_index") is not None}
    client_idx = set(client_items.get("items", []))
    missing = sorted(resolved_idx[i] for i in resolved_idx.keys() - client_idx) + unresolved
    extra = sorted(client_idx - resolved_idx.keys())
    return {
        "state": "green" if not missing and not extra else "red",
        "missing": missing, "extra": extra,
        "contract_total": len(entries), "client_total": len(client_idx),
    }


def grade_dimension(dim: str, contract: dict) -> dict:
    """Dimensões sem comparador L1 implementado ainda (D2/D3/D5/D6): sempre unknown."""
    return {"state": "unknown"}


def update_state(path: Path, scenario: str, dim: str, state: str, note: str) -> dict:
    data = json.loads(path.read_text()) if path.exists() else {}
    entry = data.setdefault(scenario, {}).setdefault(dim, {"attempts": 0})
    entry["state"] = state
    entry["attempts"] = entry.get("attempts", 0) + 1
    entry["last_note"] = note
    entry["updated"] = datetime.datetime.now().isoformat(timespec="seconds")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return data


def _jload(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def run(key: str) -> dict:
    contract = json.loads((ROOT / f"reports/parity/scenarios/{key}.json").read_text())
    problems = sc.validate(contract)
    if problems:
        sys.exit("contrato inválido:\n" + "\n".join(problems))

    interior = ROOT / f"client/AvatarWorldClient/Assets/Resources/Interiors/{key}"
    client_npcs = _jload(interior / f"{key}_npcs.json")
    client_items = _jload(interior / f"{key}_items.json")

    results = {
        "D1": grade_avatars(contract, client_npcs),
        "D2": grade_dimension("D2", contract),
        "D3": grade_dimension("D3", contract),
        "D4": grade_items(contract, client_items),
        "D5": grade_dimension("D5", contract),
        "D6": grade_dimension("D6", contract),
    }
    state_path = ROOT / "reports/parity/scenario_state.json"
    for dim, r in results.items():
        note = f"missing={r.get('missing')} extra={r.get('extra')}" if r["state"] != "unknown" else "sem comparador L1"
        update_state(state_path, key, dim, r["state"], note)
    return results


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenario")
    a = ap.parse_args(argv)
    results = run(a.scenario)
    print(json.dumps(results, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
