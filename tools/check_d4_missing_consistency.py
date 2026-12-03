#!/usr/bin/env python3
"""D4 ("missing" `LevelItem`s) tem DUAS fontes independentes que deveriam concordar e não
concordam - achado ao tentar reconciliar "2.925/2.159" do `docs/AVATAR_WORLD_MASTER_PLAN.md`
contra dado real (contribuição pra #99/#104):

  - `reports/parity/scenario_state.json["<chave>"]["D4"]["last_note"]` (`missing=[...]`) - a fonte
    usada em toda a classificação de D4 desta sessão (`tools/classify_missing_items.py` e tudo que
    vem depois: bare-duplicate, agrupamento por palavra-chave, teste da hipótese de toggle).
  - `reports/parity/scenarios/<chave>.json["items"][].client_renderer_index` (`None` = sem match) -
    calculado por `_resolve_renderer_indexes` em `tools/export_scenario_contract.py`, que casa por
    (nome, x, y arredondados) contra o renderer real do cliente.

Nos 44 cenários "red" de D4: **678 via scenario_state, 658 via client_renderer_index - 20 itens de
diferença, em 9 cenários, SEMPRE na mesma direção** (scenario_state diz "missing", o casamento por
nome+posição acha um candidato - nunca o contrário). Não decide qual das duas fontes está certa:
scenario_state é a usada em todo o histórico de D4 desta sessão (mais conservadora, trata como
missing por padrão); o casamento por nome+posição é mais permissivo e pode estar dando falso
positivo (dois itens originais diferentes coincidindo em nome+posição arredondada, ou o cliente
tendo um renderer genérico que bate por acaso) - não investigado a fundo, fica como pista.

Isso também explica em parte por que "2.925 LevelItem original / 2.159 arrastáveis (73,8%)" do
plano mestre não reconcilia: somando os 58 contratos dá 2.837 itens originais (não 2.925) e o
"arrastável" varia entre 2.179 (via client_renderer_index) e ~2.159 dependendo de qual das duas
fontes de missing se usa - nenhuma bate exato com os números do plano, que provavelmente vêm de
uma medição anterior (pré-correções) não reproduzida aqui.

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


def contract_missing_ids(contract: dict) -> set[int]:
    return {it["id"] for it in contract["items"] if it.get("client_renderer_index") is None}


def find_divergences(state: dict, scenarios_dir: Path) -> dict[str, dict]:
    divergences: dict[str, dict] = {}
    for key, dims in state.items():
        d4 = dims.get("D4", {})
        if d4.get("state") != "red":
            continue
        contract_path = scenarios_dir / f"{key}.json"
        if not contract_path.is_file():
            continue
        contract = json.loads(contract_path.read_text())
        from_state = state_missing_ids(d4.get("last_note", ""))
        from_contract = contract_missing_ids(contract)
        if from_state != from_contract:
            divergences[key] = {
                "state_only": sorted(from_state - from_contract),
                "contract_only": sorted(from_contract - from_state),
            }
    return divergences


def main(argv=None) -> int:
    state = json.loads((ROOT / "reports/parity/scenario_state.json").read_text())
    divergences = find_divergences(state, ROOT / "reports/parity/scenarios")

    state_only_total = sum(len(v["state_only"]) for v in divergences.values())
    contract_only_total = sum(len(v["contract_only"]) for v in divergences.values())
    print(f"{len(divergences)} cenários divergem entre as duas fontes de 'missing': "
          f"{state_only_total} ids só no scenario_state, {contract_only_total} só no contrato "
          f"(client_renderer_index resolvido lá, mas listado como missing no state)")

    (ROOT / "out/recon/d4_missing_source_divergence.json").write_text(
        json.dumps(divergences, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
