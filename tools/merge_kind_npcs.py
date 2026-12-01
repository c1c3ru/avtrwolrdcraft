#!/usr/bin/env python3
"""Adiciona avatares Toddler/Baby ainda ausentes de um <chave>_npcs.json já comitado, sem tocar nos
que já existem. Alternativa cirúrgica a rodar tools/build_npc_looks.py inteiro: esse script precisa do
dump completo de texturas (out/assets/Texture2D, só uma amostra pequena nesta máquina) para resolver
Shirt/Bottom/etc. de adultos, e sem o dump completo ele DEGRADA os adultos já corretos (testado e
revertido, ver LOOP_STATE.md) - risco demais pra um ambiente sem o dado inteiro.

Resolve só Hair/Mouth/Eyebrows de Toddler/Baby (tools/avatar_kind_look.py), igual ao outro script.

uso: python3 tools/merge_kind_npcs.py <chave> <levelN>
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import avatar_kind_look as akl

SPINE_TYPE_KIND = {2: "Baby", 13: "Toddler"}


def add_missing_kind_npcs(existing: dict, interior_avatars: list[dict], premade_by_id: dict, skin_index_by_kind: dict) -> tuple[dict, list[int]]:
    """existing: {"npcs":[...]} já carregado. interior_avatars: lista bruta do out/recon/interior_npcs.json
    (id/x/y) pra essa cena. Devolve (novo dict, ids adicionados); nunca modifica entradas já presentes."""
    present = {n["id"] for n in existing.get("npcs", [])}
    npcs = list(existing.get("npcs", []))
    added: list[int] = []
    for av in interior_avatars:
        if av["id"] in present:
            continue
        preset = premade_by_id.get(av["id"])
        if preset is None:
            continue
        kind = SPINE_TYPE_KIND.get(preset.get("SpineType"))
        if kind is None or kind not in skin_index_by_kind:
            continue
        look = akl.resolve_face_look(preset.get("SkinsData", []), skin_index_by_kind[kind])
        npcs.append({"id": av["id"], "x": av["x"], "y": av["y"], "kind": kind, "look": look})
        added.append(av["id"])
    return {"npcs": npcs}, added


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("key")
    ap.add_argument("level")
    a = ap.parse_args(argv)

    premade = json.loads((ROOT / "out/assets/TextAsset/PremadeCharactersJson_109356.txt").read_text())
    premade_by_id = {p["ID"]: p for p in premade["AvatarSpineDatas"]}
    skin_index_by_kind = {}
    for kind in SPINE_TYPE_KIND.values():
        manifest_path = ROOT / f"client/AvatarWorldClient/Assets/Resources/AvatarSpine/Kinds/{kind}/manifest.json"
        if manifest_path.exists():
            skin_index_by_kind[kind] = akl.index_manifest_skins(json.loads(manifest_path.read_text()))

    interior_npcs = json.loads((ROOT / "out/recon/interior_npcs.json").read_text())
    entry = interior_npcs.get(a.key)
    if entry is None:
        sys.exit(f"'{a.key}' não está em out/recon/interior_npcs.json")

    npcs_path = ROOT / f"client/AvatarWorldClient/Assets/Resources/Interiors/{a.key}/{a.key}_npcs.json"
    existing = json.loads(npcs_path.read_text()) if npcs_path.exists() else {"npcs": []}
    merged, added = add_missing_kind_npcs(existing, entry["avatars"], premade_by_id, skin_index_by_kind)
    npcs_path.write_text(json.dumps(merged))
    print(f"{a.key}: +{len(added)} ({added})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
