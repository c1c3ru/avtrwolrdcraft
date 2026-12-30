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
import re
import sys
import tempfile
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
        return {"state": "unknown", "missing": [], "extra": [], "shared_renderer_groups": [],
                "contract_total": len(entries), "client_total": 0}
    unresolved = sorted(e["id"] for e in entries if e.get("client_renderer_index") is None)
    # A single renderer is not evidence of independent logical items (#217).
    resolved_idx = {}
    for entry in entries:
        index = entry.get("client_renderer_index")
        if index is not None:
            resolved_idx.setdefault(index, set()).add(entry["id"])
    shared = [{"client_renderer_index": index, "ids": sorted(ids)}
              for index, ids in sorted(resolved_idx.items()) if len(ids) > 1]
    client_idx = set(client_items.get("items", []))
    missing = sorted(item_id for i in resolved_idx.keys() - client_idx for item_id in resolved_idx[i]) + unresolved
    extra = sorted(client_idx - resolved_idx.keys())
    return {
        "state": "green" if not missing and not extra and not shared else "red",
        "missing": missing, "extra": extra, "shared_renderer_groups": shared,
        "contract_total": len(entries), "client_total": len(client_idx),
    }


def grade_dimension(dim: str, contract: dict) -> dict:
    """Dimensões sem comparador L1 implementado ainda (D2/D3/D5/D6): sempre unknown."""
    return {"state": "unknown"}


DIMENSIONS = ("D1", "D2", "D3", "D4", "D5", "D6")
MAX_ATTEMPTS = 5


def _read_state(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _write_state(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, delete=False
        ) as handle:
            temporary = Path(handle.name)
            json.dump(data, handle, indent=1, ensure_ascii=False)
            handle.write("\n")
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def _entry(data: dict, scenario: str, dim: str) -> dict:
    if dim not in DIMENSIONS:
        raise ValueError(f"dimensão inválida: {dim}")
    entry = data.setdefault(scenario, {}).setdefault(dim, {})
    if "attempt_log" not in entry:
        # O harness antigo contava varreduras, não mudanças ou testes de TDD.
        if "attempts" in entry:
            entry["legacy_scan_count"] = entry["attempts"]
        entry["attempt_log"] = []
    entry["attempts"] = len(entry["attempt_log"])
    return entry


def _timestamp() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def _observe(data: dict, scenario: str, dim: str, state: str, note: str) -> None:
    entry = _entry(data, scenario, dim)
    entry.update(state=state, last_note=note, updated=_timestamp())


def update_state(path: Path, scenario: str, dim: str, state: str, note: str) -> dict:
    data = _read_state(path)
    _observe(data, scenario, dim, state, note)
    _write_state(path, data)
    return data


def record_attempt(path: Path, scenario: str, dim: str, failure: str, approach: str, evidence: str) -> dict:
    details = {"failure": failure.strip(), "approach": approach.strip(), "evidence": evidence.strip()}
    if not all(details.values()):
        raise ValueError("falha, mudança de abordagem e evidência são obrigatórias")
    data = _read_state(path)
    entry = _entry(data, scenario, dim)
    entry.setdefault("state", "unknown")
    attempts = entry["attempt_log"]
    if any(all(previous.get(k) == v for k, v in details.items()) for previous in attempts):
        raise ValueError("tentativa já registrada")
    if len(attempts) >= MAX_ATTEMPTS:
        raise ValueError(f"{scenario}/{dim}: limite de {MAX_ATTEMPTS} tentativas; escale com o erro e duas hipóteses")
    attempts.append({**details, "at": _timestamp()})
    entry["attempts"] = len(attempts)
    _write_state(path, data)
    return data


def _jload(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def _contract_path(key: str) -> Path:
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", key):
        raise ValueError("chave de cenário inválida")
    return ROOT / "reports" / "parity" / "scenarios" / f"{key}.json"


def run(key: str, *, persist: bool = True) -> dict:
    contract = json.loads(_contract_path(key).read_text(encoding="utf-8"))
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
    if persist:
        state_path = ROOT / "reports/parity/scenario_state.json"
        data = _read_state(state_path)
        for dim, r in results.items():
            note = f"missing={r.get('missing')} extra={r.get('extra')}" if r["state"] != "unknown" else "sem comparador L1"
            if r.get("shared_renderer_groups"):
                note += f" shared_renderer_groups={r['shared_renderer_groups']}"
            _observe(data, key, dim, r["state"], note)
        _write_state(state_path, data)
    return results


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenario")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--no-write", action="store_true", help="exibe a medição sem alterar o checkpoint")
    mode.add_argument("--record-attempt", choices=DIMENSIONS, metavar="DIM", help="registra uma tentativa real da dimensão")
    ap.add_argument("--failure")
    ap.add_argument("--approach")
    ap.add_argument("--evidence")
    a = ap.parse_args(argv)
    try:
        contract_path = _contract_path(a.scenario)
    except ValueError as exc:
        ap.error(str(exc))
    if not contract_path.is_file():
        ap.error("cenário sem contrato")
    fields = (a.failure, a.approach, a.evidence)
    if bool(a.record_attempt) != any(field is not None for field in fields):
        ap.error("use --record-attempt junto a --failure, --approach e --evidence")
    if a.record_attempt:
        if not all(field and field.strip() for field in fields):
            ap.error("--failure, --approach e --evidence são obrigatórios")
        try:
            state = record_attempt(ROOT / "reports/parity/scenario_state.json", a.scenario, a.record_attempt, *fields)
        except ValueError as exc:
            ap.error(str(exc))
        results = state[a.scenario][a.record_attempt]
    else:
        results = run(a.scenario, persist=not a.no_write)
    print(json.dumps(results, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
