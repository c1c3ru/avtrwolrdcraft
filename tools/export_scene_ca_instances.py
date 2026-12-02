#!/usr/bin/env python3
"""Gera, por interior, a lista de interações CA já resolvidas por duas fontes, nenhuma delas
desmontando o binário:
  1. "handlers" (status sourced): ligação componente→dado do T035 (contextual-links.json), família
     "data-driven" (handlers com referência a um asset LevelCAItemHandlerData).
  2. "inferredFolders" (status inferred, não confirmado): família "hardcoded" (DropAreaHandler e
     afins) casada por nome contra as pastas reais de animação do esqueleto do avatar
     (out/avatar-spine-inventory.json) - só quando o conjunto de palavras do nome da classe bate
     EXATO com uma ÚNICA pasta (tools/ca_folder_match.py); ambíguo ou sem match fica de fora, não é
     um palpite.

Saída: Resources/Interiors/<chave>/<chave>_ca.json = {"handlers": [...], "inferredFolders": [...]}.
"count" é só quantas instâncias existem na cena, não a posição de cada uma (precisaria do datapack
original, não disponível).

uso: python3 tools/export_scene_ca_instances.py <chave> <levelN>
"""
from __future__ import annotations

import argparse
import gzip
import glob
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ca_folder_match as cfm  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LINKS_PATH = ROOT / "out/recon/tasks/T035/contextual-links.json"
INVENTORY_PATH = ROOT / "out/avatar-spine-inventory.json"
SPECIES_SPINE_PATH = ROOT / "out/recon/species_spine/animations.json"
HARDCODED_SUFFIXES = ("DropAreaHandler",)
# *DropAreaHandler que herdam MonoBehaviour direto, não LevelCAHandlerBase: modificadores de
# comportamento genéricos de área de soltar, sem pasta/animação nenhuma (confirmado lendo o .cs,
# ver LOOP_STATE.md 2026-12-01). Nunca são candidatos a resolução por nome.
NOT_CA_HANDLER_CLASSES = {
    "LevelAirportSecurityConveyorDropAreaHandler", "LevelCAReleaseOnAnimationBeginDropAreaHandler",
    "LevelCustomItemWidthForXPositionDropAreaHandler", "LevelDestoyObjectsOnDropAreaHandler",
    "LevelDisallowPairInteractionsOnDropAreaHandler", "LevelEndKillConveyorDropAreaHandler",
    "LevelHideSnowEffectDropAreaHandler", "LevelPositionPerSpineTypeSingleItemDropAreaHandler",
    "LevelPreventHoldingItemsOnDropAreaHandler", "LevelProcessorDropAreaHandler",
    "LevelReleaseItemsOnBeginDragDropAreaHandler", "LevelReleaseItemsOnDoorToggleDropAreaHandler",
    "LevelSetAvatarMaskedDropAreaHandler",
}


def load_all_known_animations() -> list[str]:
    """Junta as animações reais já extraídas de todos os esqueletos: adulto
    (out/avatar-spine-inventory.json) + Toddler/Baby/Cat/Dog (out/recon/species_spine/animations.json,
    gerado por tools/skel_dump - precisa do runtime .NET, não do libil2cpp.so)."""
    animations = list(json.loads(INVENTORY_PATH.read_text()).get("animations", []))
    if SPECIES_SPINE_PATH.exists():
        species = json.loads(SPECIES_SPINE_PATH.read_text())
        for entry in species.values():
            animations.extend(entry.get("animations", []))
    return animations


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


def inferred_folders_for_level(counts_by_class: dict[str, int], folder_index: dict, animations: list[str]) -> list[dict]:
    out = []
    for cls, count in sorted(counts_by_class.items()):
        folder = cfm.match_folder(cfm.strip_handler_class(cls.split(".")[-1]), folder_index)
        if folder is None:
            continue
        out.append({"className": cls, "folderName": folder,
                     "animations": cfm.animations_for_folder(folder, animations), "count": count})
    return out


def _hardcoded_counts_for_level(level: str, resolved_keys: set) -> dict[str, int]:
    counts: dict[str, int] = {}
    for f in glob.glob(str(ROOT / "out/mb/*.jsonl.gz")):
        cls = Path(f).name[: -len(".jsonl.gz")]
        if not cls.endswith(HARDCODED_SUFFIXES):
            continue
        if cls.split(".")[-1] in NOT_CA_HANDLER_CLASSES:
            continue
        for line in gzip.open(f, "rt"):
            d = json.loads(line)
            if d.get("_file") != level:
                continue
            key = (cls, level, d.get("_path_id"))
            if key in resolved_keys:
                continue
            counts[cls] = counts.get(cls, 0) + 1
    return counts


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("key")
    ap.add_argument("level")
    a = ap.parse_args(argv)
    links = json.loads(LINKS_PATH.read_text())
    handlers = resolved_names_for_level(links, a.level)

    resolved_keys = {(u["class"], u["file"], u["path_id"])
                     for asset in links.get("assets", []) if asset.get("kind") == "data"
                     for u in asset.get("users", [])}
    animations = load_all_known_animations()
    folder_index = cfm.build_folder_index(animations)
    hardcoded_counts = _hardcoded_counts_for_level(a.level, resolved_keys)
    inferred = inferred_folders_for_level(hardcoded_counts, folder_index, animations)

    out_path = ROOT / f"client/AvatarWorldClient/Assets/Resources/Interiors/{a.key}/{a.key}_ca.json"
    out_path.write_text(json.dumps({"handlers": handlers, "inferredFolders": inferred}))
    print(f"{a.key}: {len(handlers)} sourced, {len(inferred)} inferred (de {len(hardcoded_counts)} classes hardcoded nesta cena)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
