#!/usr/bin/env python3
"""**Correção** (2026-12-03) da versão anterior deste script, que relatou (PR #120, errado) que
`scenario_state.json`'s D4 `missing=[...]` e `client_renderer_index` do contrato "discordavam em
20 itens". Era um bug deste script, não uma inconsistência real de dado: a versão anterior
comparava `client_renderer_index is None` direto contra `missing=[...]`, mas
`tools/parity_scenarios.py::grade_items` (o produtor real de `scenario_state.json`) faz um passo
extra que eu tinha pulado - um item pode ter `client_renderer_index` resolvido (o sprite existe no
array de renderers do cliente) e AINDA assim contar como "missing", se esse índice não estiver
listado em `Resources/Interiors/<chave>/<chave>_items.json["items"]` (a lista separada de quais
renderers o cliente ligou como `LevelItem` arrastável de verdade). Ex. confirmado: `Chair_04_L20`
(id 624, `bakery_build_t1s3`) tem `client_renderer_index: 405`, mas 405 não está em
`bakery_build_t1s3_items.json["items"]` - o sprite existe, mas não foi ligado como item
arrastável. Isso é exatamente o que `scenario_state` já captura certo.

Reimplementando a lógica completa de `grade_items` (não só a metade que eu tinha copiado antes),
**as duas fontes concordam 100%** nos 9 cenários que antes pareciam divergir - confirmado abaixo.
Não existe inconsistência de dado nenhuma; existia só um bug neste script. Ver
`out/recon/d4_missing_source_divergence.json` (desta versão) - deve estar vazio.

A pendência real de "2.925/2.159" do plano mestre continua aberta (não decorre disso).

uso: python3 tools/check_d4_missing_consistency.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def state_missing_ids(last_note: str) -> set[int]:
    m = re.search(r"missing=\[([^\]]*)\]", last_note)
    return {int(x) for x in m.group(1).split(", ") if x} if m and m.group(1) else set()


def contract_missing_ids(contract: dict, client_renderer_indices: set[int]) -> set[int]:
    """Replica tools/parity_scenarios.py::grade_items: um item conta como missing se não tem
    client_renderer_index (sprite nem existe no renderer do cliente) OU se o índice resolvido não
    está na lista separada de renderers ligados como LevelItem arrastável
    (<chave>_items.json["items"])."""
    entries = [e for e in contract["items"] if e.get("status") != "unknown"]
    unresolved = {e["id"] for e in entries if e.get("client_renderer_index") is None}
    resolved_idx = {e["client_renderer_index"]: e["id"] for e in entries
                    if e.get("client_renderer_index") is not None}
    not_wired = {resolved_idx[i] for i in resolved_idx.keys() - client_renderer_indices}
    return unresolved | not_wired


def find_divergences(state: dict, scenarios_dir: Path, interiors_dir: Path) -> dict[str, dict]:
    divergences: dict[str, dict] = {}
    for key, dims in state.items():
        d4 = dims.get("D4", {})
        if d4.get("state") != "red":
            continue
        contract_path = scenarios_dir / f"{key}.json"
        client_items_path = interiors_dir / key / f"{key}_items.json"
        if not contract_path.is_file() or not client_items_path.is_file():
            continue
        contract = json.loads(contract_path.read_text())
        client_renderer_indices = set(json.loads(client_items_path.read_text()).get("items", []))
        from_state = state_missing_ids(d4.get("last_note", ""))
        from_contract = contract_missing_ids(contract, client_renderer_indices)
        if from_state != from_contract:
            divergences[key] = {
                "state_only": sorted(from_state - from_contract),
                "contract_only": sorted(from_contract - from_state),
            }
    return divergences


def main(argv=None) -> int:
    state = json.loads((ROOT / "reports/parity/scenario_state.json").read_text())
    interiors_dir = ROOT / "client/AvatarWorldClient/Assets/Resources/Interiors"
    divergences = find_divergences(state, ROOT / "reports/parity/scenarios", interiors_dir)

    if divergences:
        state_only_total = sum(len(v["state_only"]) for v in divergences.values())
        contract_only_total = sum(len(v["contract_only"]) for v in divergences.values())
        print(f"{len(divergences)} cenários AINDA divergem (inesperado): "
              f"{state_only_total} só no scenario_state, {contract_only_total} só no contrato")
    else:
        print("0 divergências - scenario_state.json e o contrato (com o passo client_items.json "
              "incluído) concordam 100% nos cenários red checados. A versão anterior deste "
              "script estava incompleta, não havia inconsistência de dado real.")

    (ROOT / "out/recon/d4_missing_source_divergence.json").write_text(
        json.dumps(divergences, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
