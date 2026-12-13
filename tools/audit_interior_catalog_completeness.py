#!/usr/bin/env python3
"""Audita, pra cada uma das 58 chaves do InteriorCatalog.cs, se os 5 arquivos padrao por interior
(<chave>.json, <chave>_items.json, <chave>_ca.json, <chave>_music.json, <chave>_npcs.json) existem
em Resources/Interiors/<chave>/ - responde a #218 (investigar se office_build_t1s3_1 e uma cena
orfa/duplicada): NAO E. A chave existe em InteriorCatalog.cs (linha 51) e tem pasta com geometria,
itens, CA e musica reais; so falta o NPCs.

Causa provavel (evidencia de git log, nao desmontagem): tools/build_npc_looks.py (ultima mudanca
2026-11-09, commit 625416765) escreve um <chave>_npcs.json pra CADA chave de
out/recon/interior_npcs.json - rodar de novo teria escrito o arquivo, mesmo vazio. Mas
out/recon/interior_npcs.json foi regenerado depois, em 2026-12-01 (commit ca0de9d46, "Parity Fase
0: scenario contracts for all 58 interiors"), que e descendente do commit do build_npc_looks.py
(`git merge-base --is-ancestor 625416765 ca0de9d46` confirma). Ou seja: office_build_t1s3_1 entrou
no catalogo DEPOIS da ultima vez que build_npc_looks.py rodou - nao e cena perdida nem duplicada, e
"ainda nao teve o NPCs regenerado" (o proprio script esta parado desde entao pela falta do dump
out/assets/TextAsset/*.txt, a mesma classe de dado ausente ja documentada pra #189/#199/#203).

uso: python3 tools/audit_interior_catalog_completeness.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "client/AvatarWorldClient/Assets/Scripts/Core/World/InteriorCatalog.cs"
INTERIORS = ROOT / "client/AvatarWorldClient/Assets/Resources/Interiors"

_CATALOG_LINE = re.compile(r'\{\s*\d+\s*,\s*"([^"]+)"\s*\}\s*,\s*//\s*(.+?)\s*->\s*(level\d+)')
STANDARD_SUFFIXES = ["", "_items", "_ca", "_music", "_npcs"]


def parse_catalog(text: str) -> list[tuple[str, str, str]]:
    rows = [(m.group(1), m.group(2), m.group(3)) for m in _CATALOG_LINE.finditer(text)]
    if not rows:
        raise ValueError("InteriorCatalog.cs sem linhas '<chave> // <predio> -> levelN'")
    return rows


def audit(rows: list[tuple[str, str, str]]) -> dict:
    missing = []
    for key, building, level in rows:
        base = INTERIORS / key
        gaps = [suffix for suffix in STANDARD_SUFFIXES if not (base / f"{key}{suffix}.json").exists()]
        if gaps:
            missing.append({"key": key, "building": building, "level": level,
                             "missing_files": [f"{key}{s}.json" for s in gaps]})
    return {"total_interiors": len(rows), "complete": len(rows) - len(missing), "incomplete": missing}


def main(argv=None) -> int:
    rows = parse_catalog(CATALOG.read_text())
    report = audit(rows)
    print(f"{report['total_interiors']} interiores no catalogo, {report['complete']} com os 5 "
          f"arquivos padrao completos, {len(report['incomplete'])} incompleto(s): "
          f"{[(r['key'], r['missing_files']) for r in report['incomplete']]}")
    (ROOT / "out/recon/interior_catalog_completeness.json").write_text(
        json.dumps(report, indent=1, ensure_ascii=False) + "\n"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
