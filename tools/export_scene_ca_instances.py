#!/usr/bin/env python3
"""Gera, por interior, a lista de nomes de catálogo CA (CACatalog) já resolvidos pela ligação
componente→dado do T035 (out/recon/tasks/T035/contextual-links.json) — sem desmontar nada, sem
abrir o binário. Só cobre a família "data-driven" (handlers com referência a um asset
LevelCAItemHandlerData); a família "hardcoded" (DropAreaHandler e afins) não tem esse atalho e
continua fora, precisa de desmontagem real (ver LOOP_STATE.md 2026-12-01).

Saída: Resources/Interiors/<chave>/<chave>_ca.json = {"handlers": [{catalogName, spineType, count}]}.
"count" é só quantas instâncias dessa entrada existem na cena, não a posição de cada uma (isso
precisaria do datapack original, não disponível).

uso: python3 tools/export_scene_ca_instances.py <chave> <levelN>
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINKS_PATH = ROOT / "out/recon/tasks/T035/contextual-links.json"


def resolved_names_for_level(links: dict, level: str) -> list[dict]:
    counts: dict[tuple[str, int], int] = {}
    for asset in links.get("assets", []):
        if asset.get("kind") != "data":
            continue
        for u in asset.get("users", []):
            if u.get("file") != level:
                continue
            key = (asset["name"], asset.get("spine_type", 0))
            counts[key] = counts.get(key, 0) + 1
    return [{"catalogName": name, "spineType": spine_type, "count": count}
            for (name, spine_type), count in sorted(counts.items())]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("key")
    ap.add_argument("level")
    a = ap.parse_args(argv)
    links = json.loads(LINKS_PATH.read_text())
    handlers = resolved_names_for_level(links, a.level)
    out_path = ROOT / f"client/AvatarWorldClient/Assets/Resources/Interiors/{a.key}/{a.key}_ca.json"
    out_path.write_text(json.dumps({"handlers": handlers}))
    print(f"{a.key}: {len(handlers)} entrada(s) de catálogo resolvida(s): {handlers}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
