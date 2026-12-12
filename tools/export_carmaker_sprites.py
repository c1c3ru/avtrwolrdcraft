#!/usr/bin/env python3
"""Exporta as artes do car-maker (corpo CM01 em repouso + categorias customizaveis: hub_caps,
car_charm, roof_elements, sticker_f, sticker_full, sticker_b, seat_*) para
Resources/CarsMaker/sprites/*.png + catalog.json (shell + categorias), com .meta gerado por arquivo.

Fonte: carsmaker/parts/* e avatarmaker/thumbs/car/* no indice de recursos
(out/recon/tasks/T042/resource-container-index.json.gz), resolvidos contra um resources.assets
completo (nao o do apk/base.apk sozinho - ver docs/AVATAR_PETS_VEHICLES_PLAN.md).

uso: tools/venv/bin/python tools/export_carmaker_sprites.py [--bundle PATH]
  --bundle default: out/scene-extract/resources.assets
"""
import argparse
import collections
import gzip
import json
import re
import uuid
from pathlib import Path

import UnityPy

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "out/recon/tasks/T042/resource-container-index.json.gz"
OUT = ROOT / "client/AvatarWorldClient/Assets/Resources/CarsMaker"
OUT_SPRITES = OUT / "sprites"

# Nos ativos (porta fechada, luz apagada, sem porta-malas aberto) do corpo CM01, com posicao mundo
# (soma das posicoes locais na hierarquia) e sortingOrder, extraidos de
# carsmaker/breeds/cm01 -> ScaleParent. Doors/lights com variante aberta/ligada ficam fora (estado
# de interacao, nao de customizacao).
SHELL_NODES = [
    {"path": "Base__Back", "sprite": "Base_P246__Back", "x": 1.64, "y": 0.6, "order": -18},
    {"path": "Back_Mirror_P246", "sprite": "Back_Mirror_P246", "x": -3.1, "y": 3.76, "order": -15},
    {"path": "Base_Window_Back_P246", "sprite": "Base_Window_Back_P246", "x": 1.49, "y": 2.8, "order": -10},
    {"path": "Base_Back_Frame_P246", "sprite": "Base_Back_Frame_P246", "x": 1.12, "y": 3.46, "order": -9},
    {"path": "Door_Back_Window__Closed", "sprite": "Door_Back_Window_P246__Closed", "x": 3.17, "y": 3.21, "order": -2},
    {"path": "Headlights__Off", "sprite": "Headlights_P246__Off", "x": -4.04, "y": 2.0, "order": 0},
    {"path": "Rearlights__Off", "sprite": "Rearlights_P246__Off", "x": 7.14, "y": 2.07, "order": 0},
    {"path": "Door_Back_Base__Closed", "sprite": "Door_Back_Base_P246__Closed", "x": 3.35, "y": 0.93, "order": 0},
    {"path": "Door_Front_Window__Closed", "sprite": "Door_Front_Window_P246__Closed", "x": 0.17, "y": 3.21, "order": 0},
    {"path": "Door_Back_Base_Line__Closed", "sprite": "Door_Back_Base_Line_P246__Closed", "x": 3.35, "y": 0.93, "order": 1},
    {"path": "Door_Front_Base__Closed", "sprite": "Door_Front_Base_P246__Closed", "x": 0.2, "y": 0.93, "order": 1},
    {"path": "Door_Front_Handle__Closed", "sprite": "Door_Handle_P246__Closed", "x": 1.49, "y": 2.36, "order": 1},
    {"path": "Door_Front_Frame__Closed", "sprite": "Door_Front_Frame_P246__Closed", "x": 0.1, "y": 2.94, "order": 1},
    {"path": "Door_Back_Handle__Closed", "sprite": "Door_Handle_P246__Closed", "x": 4.45, "y": 2.36, "order": 2},
    {"path": "Door_Back_Frame__Closed", "sprite": "Door_Back_Frame_P246__Closed", "x": 3.27, "y": 2.94, "order": 2},
    {"path": "Door_Back_HL__Closed", "sprite": "Door_Back_HL_P246__Closed", "x": 3.35, "y": 0.97, "order": 2},
    {"path": "Door_Front_Base_Line__Closed", "sprite": "Door_Front_Base_Line_P246__Closed", "x": 0.2, "y": 0.93, "order": 2},
    {"path": "Tire_Right/Hub_Caps", "sprite": "Hub_Caps_01", "x": 5.44, "y": 0.77, "order": 2},
    {"path": "Seat_Handle_F_01", "sprite": "Seat_Handle_F_01", "x": -0.4, "y": 1.71, "order": 2},
    {"path": "Door_Front_Base_HL__Closed", "sprite": "Door_Front_Base_HL_P246__Closed", "x": 0.2, "y": 0.97, "order": 3},
    {"path": "Tire_Left/Hub_Caps", "sprite": "Hub_Caps_01", "x": -2.1, "y": 0.77, "order": 3},
    {"path": "Wheel", "sprite": "Wheel", "x": -2.58, "y": 3.15, "order": 5},
    {"path": "Door_Front_Mirror__Closed", "sprite": "Door_Front_Mirror_P246__Closed", "x": -1.06, "y": 3.06, "order": 7},
    {"path": "Booth_Window__Closed", "sprite": "Booth_Window_P246__Closed", "x": 6.76, "y": 2.77, "order": 10},
    {"path": "Booth_Frame__Closed", "sprite": "Booth_Frame_P246__Closed", "x": 6.75, "y": 2.8, "order": 13},
    {"path": "Seat_Handle_B_01", "sprite": "Seat_Handle_B_01", "x": 2.99, "y": 1.72, "order": 21},
    {"path": "Seat_Handle_B_02", "sprite": "Seat_Handle_B_01", "x": 4.91, "y": 1.72, "order": 21},
    {"path": "Window_Back", "sprite": "Window_Back_P246", "x": 5.47, "y": 3.21, "order": 28},
    {"path": "Rearview_Mirror", "sprite": "Rearview_Mirror", "x": -1.05, "y": 4.96, "order": 29},
    {"path": "Seat_02/Base", "sprite": "Seat_Base_01", "x": -0.01, "y": 0.93, "order": 29},
    {"path": "Seat_04/Base", "sprite": "Seat_Base_01", "x": 3.01, "y": 0.93, "order": 29},
    {"path": "Seat_01/Base", "sprite": "Seat_Base_01", "x": -1.42, "y": 1.79, "order": 29},
    {"path": "Seat_06/Base", "sprite": "Seat_Base_01", "x": 4.93, "y": 0.93, "order": 29},
    {"path": "Seat_03/Base", "sprite": "Seat_Base_01", "x": 1.36, "y": 1.79, "order": 29},
    {"path": "Seat_05/Base", "sprite": "Seat_Base_01", "x": 3.28, "y": 1.79, "order": 29},
    {"path": "Seat_02/Center", "sprite": "Seat_Center_01", "x": -0.1, "y": 1.52, "order": 30},
    {"path": "Seat_02/Headrest", "sprite": "Seat_Headrest_01", "x": 1.05, "y": 3.35, "order": 30},
    {"path": "Seat_04/Center", "sprite": "Seat_Center_01", "x": 2.92, "y": 1.52, "order": 30},
    {"path": "Seat_04/Headrest", "sprite": "Seat_Headrest_01", "x": 4.07, "y": 3.35, "order": 30},
    {"path": "Seat_01/Center", "sprite": "Seat_Center_01", "x": -1.51, "y": 2.38, "order": 30},
    {"path": "Seat_01/Headrest", "sprite": "Seat_Headrest_01", "x": -0.36, "y": 4.21, "order": 30},
    {"path": "Seat_06/Center", "sprite": "Seat_Center_01", "x": 4.83, "y": 1.52, "order": 30},
    {"path": "Seat_06/Headrest", "sprite": "Seat_Headrest_01", "x": 5.99, "y": 3.35, "order": 30},
    {"path": "Seat_03/Center", "sprite": "Seat_Center_01", "x": 1.27, "y": 2.38, "order": 30},
    {"path": "Seat_03/Headrest", "sprite": "Seat_Headrest_01", "x": 2.42, "y": 4.21, "order": 30},
    {"path": "Seat_05/Center", "sprite": "Seat_Center_01", "x": 3.19, "y": 2.38, "order": 30},
    {"path": "Seat_05/Headrest", "sprite": "Seat_Headrest_01", "x": 4.34, "y": 4.21, "order": 30},
    {"path": "Window_Front", "sprite": "Window_Front_P246", "x": -1.81, "y": 3.29, "order": 34},
    {"path": "Base__Front", "sprite": "Base_P246__Front", "x": 1.04, "y": 0.77, "order": 35},
    {"path": "Grill", "sprite": "Grill_P246", "x": -4.46, "y": 2.12, "order": 36},
    {"path": "Tire_Left", "sprite": "Tire_P235", "x": -2.23, "y": 0.02, "order": 36},
    {"path": "Tire_Right", "sprite": "Tire_P235", "x": 5.33, "y": -0.0, "order": 37},
    {"path": "Base_Front_HL", "sprite": "Base_Front_HL_P246", "x": 1.06, "y": 0.84, "order": 37},
    {"path": "Base_Front_Line", "sprite": "Base_Front_Line_P246", "x": 1.04, "y": 0.77, "order": 39},
    {"path": "Side_Skirt", "sprite": "Side_Skirt_P246", "x": 2.0, "y": 0.59, "order": 41},
    {"path": "Bottom_Grill", "sprite": "Bottom_Grill", "x": -4.47, "y": 0.76, "order": 45},
    {"path": "Window_Back_Frame", "sprite": "Window_Back_Frame_P246", "x": 5.45, "y": 2.94, "order": 51},
    {"path": "Bumper", "sprite": "Bumper_P246", "x": -4.33, "y": 0.58, "order": 51},
    {"path": "License_Plate", "sprite": "License_Plate_P246", "x": -4.72, "y": 0.83, "order": 68},
    # opcionais ligados/desativados por padrao no CM01 (carro sem brasao/adesivo/bagageiro):
    {"path": "Roof_Element", "sprite": None, "x": 0, "y": 0, "order": 90, "category": "roof_elements"},
    {"path": "Car_Charm", "sprite": None, "x": 0, "y": 0, "order": 88, "category": "car_charm"},
    {"path": "Sticker_F", "sprite": None, "x": 0, "y": 0, "order": 86, "category": "sticker_f"},
    {"path": "Sticker_Full", "sprite": None, "x": 0, "y": 0, "order": 85, "category": "sticker_full"},
]

CATEGORY_RE = re.compile(
    r"^carsmaker/parts/"
    r"(car_charm|hub_caps|roof_elements|sticker_f|sticker_b|sticker_full|"
    r"seat/seat_base|seat/seat_center|seat/seat_headrest|seat/seat_handle_f|seat/seat_handle_b|"
    r"body_base)/(.+)$"
)
PACK_RE = re.compile(r"_p(232|235|246)$")
PACK_NATIVE_FLAG = {"232": "JeepCarBreedP232", "235": "RvCarVehicleP235", "246": "FamilyCarP246"}


def new_guid():
    return uuid.uuid4().hex


SPRITE_META_TEMPLATE = """fileFormatVersion: 2
guid: {guid}
TextureImporter:
  internalIDToNameTable: []
  externalObjects: {{}}
  serializedVersion: 13
  mipmaps:
    mipMapMode: 0
    enableMipMap: 0
    sRGBTexture: 1
    linearTexture: 0
    fadeOut: 0
    borderMipMap: 0
    mipMapsPreserveCoverage: 0
    alphaTestReferenceValue: 0.5
    mipMapFadeDistanceStart: 1
    mipMapFadeDistanceEnd: 3
  bumpmap:
    convertToNormalMap: 0
    externalNormalMap: 0
    heightScale: 0.25
    normalMapFilter: 0
    flipGreenChannel: 0
  isReadable: 0
  streamingMipmaps: 0
  streamingMipmapsPriority: 0
  vTOnly: 0
  ignoreMipmapLimit: 0
  grayScaleToAlpha: 0
  generateCubemap: 6
  cubemapConvolution: 0
  seamlessCubemap: 0
  textureFormat: 1
  maxTextureSize: 2048
  textureSettings:
    serializedVersion: 2
    filterMode: 1
    aniso: 1
    mipBias: 0
    wrapU: 1
    wrapV: 1
    wrapW: 1
  nPOTScale: 0
  lightmap: 0
  compressionQuality: 50
  spriteMode: 1
  spriteExtrude: 1
  spriteMeshType: 1
  alignment: 0
  spritePivot: {{x: {pivot_x}, y: {pivot_y}}}
  spritePixelsToUnits: {ppu}
  spriteBorder: {{x: 0, y: 0, z: 0, w: 0}}
  spriteGenerateFallbackPhysicsShape: 1
  alphaUsage: 1
  alphaIsTransparency: 1
  spriteTessellationMethod: 0
  spriteTessellationDetail: -1
  spriteGeometrySubdivision: -1
  textureType: 8
  textureShape: 1
  singleChannelComponent: 0
  flipbookRows: 1
  flipbookColumns: 1
  maxTextureSizeSet: 0
  compressionQualitySet: 0
  textureFormatSet: 0
  ignorePngGamma: 0
  applyGammaDecoding: 0
  swizzle: 50462976
  cookieLightType: 0
  platformSettings:
  - serializedVersion: 4
    buildTarget: DefaultTexturePlatform
    maxTextureSize: 2048
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 1
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    ignorePlatformSupport: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  spriteSheet:
    serializedVersion: 2
    sprites: []
    outline: []
    customData:
    physicsShape: []
    bones: []
    spriteID:
    internalID: 0
    vertices: []
    indices:
    edges: []
    weights: []
    secondaryTextures: []
    spriteCustomMetadata:
      entries: []
    nameFileIdTable: {{}}
  mipmapLimitGroupName:
  pSDRemoveMatte: 0
  userData:
  assetBundleName:
  assetBundleVariant:
"""


def write_sprite_meta(png_path, pivot_x, pivot_y, ppu):
    meta_path = png_path.with_suffix(png_path.suffix + ".meta")
    if meta_path.exists():
        return
    meta_path.write_text(SPRITE_META_TEMPLATE.format(guid=new_guid(), pivot_x=pivot_x, pivot_y=pivot_y, ppu=ppu))


def write_text_meta(path):
    meta_path = path.with_suffix(path.suffix + ".meta")
    if meta_path.exists():
        return
    meta_path.write_text(f"fileFormatVersion: 2\nguid: {new_guid()}\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bundle", default=str(ROOT / "out/scene-extract/resources.assets"))
    args = ap.parse_args()

    OUT_SPRITES.mkdir(parents=True, exist_ok=True)
    index = json.load(gzip.open(INDEX, "rt"))
    env = UnityPy.load(args.bundle)
    objs = {o.path_id: o for o in env.objects}

    exported = {}

    def export(o, name):
        if name in exported:
            return exported[name]
        d = o.read()
        d.image.save(OUT_SPRITES / f"{name}.png")
        t = o.read_typetree()
        info = {
            "pivotX": t["m_Pivot"]["x"], "pivotY": t["m_Pivot"]["y"],
            "ppu": t["m_PixelsToUnits"], "w": d.image.size[0], "h": d.image.size[1],
        }
        exported[name] = info
        write_sprite_meta(OUT_SPRITES / f"{name}.png", info["pivotX"], info["pivotY"], info["ppu"])
        return info

    categories = collections.defaultdict(list)
    for r in index:
        if r["file"] != "resources.assets":
            continue
        m = CATEGORY_RE.match(r["path"])
        if not m:
            continue
        o = objs.get(r["path_id"])
        if o is None or o.type.name != "Sprite":
            continue
        category_path, itemname = m.group(1), m.group(2)
        category = category_path.split("/")[-1] if category_path.startswith("seat/") else category_path
        name = o.read().m_Name
        info = export(o, name)
        pack = PACK_RE.search(itemname)
        categories[category].append({
            "id": itemname, "sprite": name, "pivotX": info["pivotX"], "pivotY": info["pivotY"],
            "ppu": info["ppu"], "w": info["w"], "h": info["h"],
            "locked": bool(pack), "unlockFlag": PACK_NATIVE_FLAG.get(pack.group(1)) if pack else None,
        })

    # sprites por nome (CM01 shell + fallback de categoria sem variante na pasta carsmaker/parts,
    # ex. Hub_Caps_01/Wheel/Rearview_Mirror/Tire_P235, que ficam fora de carsmaker/parts/*)
    by_name = {o.read().m_Name: o for o in env.objects if o.type.name == "Sprite" and o.read().m_Name not in exported}
    shell = []
    for node in SHELL_NODES:
        entry = {"path": node["path"], "x": node["x"], "y": node["y"], "sortingOrder": node["order"]}
        sprite_name = node["sprite"]
        if sprite_name:
            if sprite_name not in exported:
                o = by_name.get(sprite_name) or objs.get(None)
                if sprite_name not in exported and o is not None:
                    export(o, sprite_name)
            entry["sprite"] = sprite_name
        if "category" in node:
            entry["category"] = node["category"]
        shell.append(entry)

    # lista (nao dict) porque o cliente usa JsonUtility, que nao desserializa Dictionary.
    categories_list = [{"name": k, "items": v} for k, v in sorted(categories.items())]
    sprites_list = [{"name": n, **info} for n, info in sorted(exported.items())]
    catalog = {"shell": shell, "categories": categories_list, "sprites": sprites_list}
    catalog_path = OUT / "catalog.json"
    catalog_path.write_text(json.dumps(catalog, indent=1))
    write_text_meta(catalog_path)

    print(f"sprites exportados: {len(exported)} -> {OUT_SPRITES}")
    print(f"categorias: {{ {', '.join(f'{k}: {len(v)}' for k, v in categories.items())} }}")
    print(f"catalogo -> {catalog_path}")


if __name__ == "__main__":
    main()
