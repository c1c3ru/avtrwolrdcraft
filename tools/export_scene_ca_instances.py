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
  3. "sourcedFolders" (status sourced): mesma família "hardcoded", mas com pasta/spineType/configs
     lidos dos BYTES de libil2cpp.so (GetFolderName/GetSpineType/.ctor, evidência comitada em
     out/recon/ca_dropareas/bytes_evidence.json, gerada e verificável por
     tools/recon_ca_droparea_bytes.py). Só promove quando TODA config lida dos bytes existe como
     animação real no esqueleto daquele SpineType; senão a classe fica como estava. Classe promovida
     sai de "inferredFolders".

Saída: Resources/Interiors/<chave>/<chave>_ca.json =
  {"handlers": [...], "sourcedFolders": [...], "inferredFolders": [...]}.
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
BYTES_EVIDENCE_PATH = ROOT / "out/recon/ca_dropareas/bytes_evidence.json"
# PWC.AvatarSpine.SpineType -> esqueleto real (prefixo do nome em species_spine/animations.json);
# Character (1) é o adulto de out/avatar-spine-inventory.json.
SPINE_SKELETON_PREFIX = {2: "Baby_Spine", 3: "Pet_Cat_Spine", 4: "Pet_Dog_Spine", 5: "Pet_Bird_Spine",
                         7: "Pet_Fish_Spine", 8: "Pet_Hamster_Spine", 9: "Pet_Lizard_Spine",
                         10: "Pet_Turtle_Spine", 11: "Pet_Rabbit_Spine", 12: "Pet_Snake_Spine",
                         13: "Toddler_Spine", 14: "Pet_Horse", 15: "Cow_Pet", 16: "Pet_Chicken_Spine"}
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


def load_skeletons_by_spine_type() -> dict[int, list[str]]:
    out = {1: list(json.loads(INVENTORY_PATH.read_text())["animations"])}
    species = json.loads(SPECIES_SPINE_PATH.read_text())
    for st, prefix in SPINE_SKELETON_PREFIX.items():
        hits = [v for k, v in species.items() if k.startswith(prefix + ".")]
        if len(hits) == 1:
            out[st] = list(hits[0]["animations"])
    return out


def load_bytes_evidence(path: Path = BYTES_EVIDENCE_PATH) -> dict[str, dict]:
    return {rec["class"]: rec for rec in json.loads(path.read_text())["classes"]}


def _resolve_bytes_record(rec: dict, skeletons: dict[int, list[str]]) -> dict | None:
    """Pasta+configs lidos dos bytes -> animações reais do esqueleto do SpineType lido dos bytes.
    None se o registro foi recusado/incompleto ou se QUALQUER config não existe no esqueleto."""
    if rec.get("refused") or "folder" not in rec or "spineType" not in rec or "configs" not in rec:
        return None
    items = rec["configs"]["items"]
    anims = set(skeletons.get(rec["spineType"]["value"], ()))
    if not items or not anims:
        return None
    folder = rec["folder"]["literal"]
    configs = []
    def in_skeleton(path):
        return next((p for p in (path, f"CA/{path}") if p in anims), None)

    for c in items:
        if c.get("opaque") or c.get("untracked") or "name" not in c:
            return None
        if c.get("isNameFullAnimationName"):
            cfg_folder, path = c["name"].split("/")[0], c["name"]
        else:
            cfg_folder = c.get("folderNameOverride") or folder
            path = f"{cfg_folder}/{c['name']}"
        hit = in_skeleton(path)
        if hit is None:
            return None
        cfg = {"name": c["name"], "folder": cfg_folder, "animation": hit}
        for key in ("alternateIdleAnimation", "preAnimation"):  # também são animações: precisam existir
            if key in c:
                extra = in_skeleton(c[key])
                if extra is None:
                    return None
                cfg[key] = extra
        if "extraData" in c:
            cfg["extraData"] = c["extraData"]
        configs.append(cfg)
    return {"folderName": folder, "spineType": rec["spineType"]["value"], "configs": configs,
            "evidence": {"getFolderName": rec["folder"]["vaddr"], "getSpineType": rec["spineType"]["vaddr"],
                         "ctor": rec["configs"]["vaddr"]}}


def sourced_folders_for_level(counts_by_class: dict[str, int], evidence: dict[str, dict],
                              skeletons: dict[int, list[str]]) -> list[dict]:
    out = []
    for cls, count in sorted(counts_by_class.items()):
        rec = evidence.get(cls.split(".")[-1])
        resolved = _resolve_bytes_record(rec, skeletons) if rec else None
        if resolved is None:
            continue
        out.append({"className": cls, "folderName": resolved["folderName"], "spineType": resolved["spineType"],
                    "configs": resolved["configs"], "count": count, "status": "sourced",
                    "evidence": resolved["evidence"]})
    return out


def without_sourced(counts_by_class: dict[str, int], sourced: list[dict]) -> dict[str, int]:
    done = {e["className"] for e in sourced}
    return {c: n for c, n in counts_by_class.items() if c not in done}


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
    sourced = sourced_folders_for_level(hardcoded_counts, load_bytes_evidence(), load_skeletons_by_spine_type())
    inferred = inferred_folders_for_level(without_sourced(hardcoded_counts, sourced), folder_index, animations)

    out_path = ROOT / f"client/AvatarWorldClient/Assets/Resources/Interiors/{a.key}/{a.key}_ca.json"
    out_path.write_text(json.dumps({"handlers": handlers, "sourcedFolders": sourced, "inferredFolders": inferred}))
    print(f"{a.key}: {len(handlers)} sourced (T035), {len(sourced)} sourced (bytes), {len(inferred)} inferred "
          f"(de {len(hardcoded_counts)} classes hardcoded nesta cena)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
