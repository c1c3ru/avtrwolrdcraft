#!/usr/bin/env python3
"""Resolve o look de rosto (cabelo/boca/sobrancelha) de avatares Toddler/Baby a partir do mesmo
PremadeCharactersJson usado para adultos (SpineType!=1). Usado por tools/build_npc_looks.py.

Só funciona para Hair/Mouth/Eyebrows: o manifesto de Resources/AvatarSpine/Kinds/<Kind>/manifest.json
guarda o SkinName original (campo "skin") só nas peças de rosto (ver tools/avatar_kind_build.py, FACE).
Shirt/Bottom/Shoes/Accessory vêm de outra fonte (SUT via out/recon/tasks/T034/other-skins.json) que não
preserva esse nome — não dá pra resolver por correspondência de string; ficam "none" (não inventado).
"""
from __future__ import annotations

FIELDS = ("Hair", "HairBack", "Shirt", "Bottom", "Shoes", "Accessory", "Mouth", "Eyebrows", "Hat", "Jacket")

_SKIN_TO_FIELD = {"Hair_Front": "Hair", "Mouth": "Mouth", "Eyebrows": "Eyebrows"}


def index_manifest_skins(manifest: dict) -> dict[str, str]:
    """SkinName original -> id do item no manifesto, só para peças com campo "skin" (rosto). O item
    especial "__body" nunca entra: representa pele/olho combinados, não um item de categoria único."""
    idx: dict[str, str] = {}
    for item in manifest.get("items", []):
        if item["id"] == "__body":
            continue
        for piece in item.get("pieces", []):
            skin = piece.get("skin")
            if skin:
                idx[skin] = item["id"]
    return idx


def resolve_face_look(skins_data: list[dict], skin_index: dict[str, str]) -> dict:
    """SkinsData do preset (PremadeCharactersJson) -> dict no formato de NpcLook. Só Hair/Mouth/Eyebrows
    são preenchidos quando o SkinName bate exatamente com uma peça do manifesto; o resto fica "none"."""
    look = {field: "none" for field in FIELDS}
    for s in skins_data:
        name = s.get("SkinName", "")
        prefix = name.split("/", 1)[0]
        field = _SKIN_TO_FIELD.get(prefix)
        if field is None:
            continue
        item_id = skin_index.get(name)
        if item_id:
            look[field] = item_id
    return look
