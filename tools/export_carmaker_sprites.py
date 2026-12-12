#!/usr/bin/env python3
"""Exporta as artes do car-maker (carrocerias CM01-CM04 em repouso + categorias customizaveis:
hub_caps, car_charm, roof_elements, sticker_f, sticker_full, sticker_b, seat_*) para
Resources/CarsMaker/sprites/*.png + catalog.json (uma lista "shell" por carroceria + categorias
compartilhadas), com .meta gerado por arquivo.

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

# Transform de ScaleParent de cada carroceria (carsmaker/breeds/cmXX -> GameObject -> Transform ->
# filho "ScaleParent"), path_id fixo neste resources.assets completo. Descoberto resolvendo
# carsmaker/breeds/cmXX no indice e andando a arvore de Transform (ver docs/AVATAR_PETS_VEHICLES_PLAN.md,
# fechamento 2026-12-12 (2)).
BREED_SCALEPARENT_PIDS = {"cm01": 384804, "cm02": 507091, "cm03": 402297, "cm04": 436526}

# Icone de selecao da carroceria: so CM01 tem icone proprio extraido (carsmaker/breedicons/cm01);
# as demais usam o icone generico "UI_Icon_Car_Preview" do mesmo container - sem icone proprio por
# carroceria no jogo original (ou nao capturado no indice), ver AVATAR_PETS_VEHICLES_PLAN.md.
BREED_ICON_SPRITES = {"cm01": "CM01"}
GENERIC_BREED_ICON = "UI_Icon_Car_Preview"

# Nos cujo nome marca um slot de categoria opcional (inativo ou sem sprite por padrao em toda
# carroceria): nao entram como peca fixa, entram como placeholder editavel (ver build_shell).
CATEGORY_NODE_NAMES = {
    "Car_Charm_01": "car_charm",
    "Roof_Element": "roof_elements",
    "Sticker_F": "sticker_f",
    "CM_Sticker_Full": "sticker_full",
}
# Nos do aro da roda: tem um sprite padrao visivel (igual as demais pecas fixas) mas tambem
# precisam ser editaveis - ao contrario dos 4 acima, aqui o sprite da pose de repouso e mantido.
HUB_CAPS_NODE_NAMES = {"Hub_Caps", "Hub_Caps_01"}
# Estofado do banco (nome "Center" sob cada Seat_XX/ScaleParent): mesmo padrao do hub_caps - sprite
# padrao visivel + editavel. Confirmado pela aba propria "seat" em avatarmaker/thumbs/car/seat (so
# essa parte do banco tem variedade real: seat_center tem 18 itens no catalogo contra 1-3 das
# outras 4 sub-partes do banco, que ficam fixas no padrao).
SEAT_CENTER_PARENT_PREFIX = "Seat_"


def sprite_renderer_info(objs, go_pid):
    gob = objs[go_pid].read()
    sprite_pid = None
    sorting_order = 0
    for c in gob.m_Component:
        co = objs.get(c.component.path_id)
        if co is None:
            continue
        if co.type.name == "SpriteRenderer":
            d = co.read_typetree()
            sp = d.get("m_Sprite", {})
            if sp.get("m_PathID"):
                sprite_pid = sp["m_PathID"]
            sorting_order = d.get("m_SortingOrder", 0)
        if co.type.name == "SortingGroup":
            d = co.read_typetree()
            sorting_order = d.get("m_SortingOrder", sorting_order)
    return sprite_pid, sorting_order


def walk_breed(objs, transform_pid, abs_x=0.0, abs_y=0.0, path="", active=True, out=None):
    """Anda a arvore de Transform a partir do ScaleParent de uma carroceria, acumulando posicao
    mundo (bug corrigido na extracao do CM01: a posicao local tem que somar a do pai em cada
    nivel, nao so no imediato) e devolvendo TODOS os nos (ativos ou nao, com sprite ou nao) - quem
    decide o que entra no shell final e build_shell."""
    if out is None:
        out = []
    tr = objs[transform_pid].read_typetree()
    pos = tr["m_LocalPosition"]
    x, y = abs_x + pos["x"], abs_y + pos["y"]
    gopid = tr["m_GameObject"]["m_PathID"]
    gobo = objs[gopid]
    gob = gobo.read()
    gobtree = gobo.read_typetree()
    is_active = bool(gobtree.get("m_IsActive", 1)) and active
    name = gob.m_Name
    sprite_pid, sorting = sprite_renderer_info(objs, gopid)
    sprite_name = None
    if sprite_pid is not None:
        sp = objs.get(sprite_pid)
        if sp is not None:
            try:
                sprite_name = sp.read().m_Name
            except Exception:
                sprite_name = None
    fullpath = f"{path}/{name}" if path else name
    out.append({
        "name": name, "path": fullpath, "x": round(x, 4), "y": round(y, 4),
        "order": sorting, "sprite": sprite_name, "active": is_active,
    })
    for ch in tr.get("m_Children", []):
        walk_breed(objs, ch["m_PathID"], x, y, fullpath, is_active, out)
    return out


def build_shell(nodes):
    """Pecas fixas (porta fechada, farol apagado, porta-malas fechado - igual ao CM01 original)
    + os 6 slots editaveis (hub_caps e seat_center mantem o sprite padrao visivel; car_charm/
    roof_elements/sticker_f/sticker_full comecam vazios - mesmos 4 em toda carroceria, ver
    CarMakerState)."""
    shell = []
    for n in nodes:
        if n["name"] in CATEGORY_NODE_NAMES:
            shell.append({"path": n["path"], "x": n["x"], "y": n["y"], "order": n["order"],
                          "category": CATEGORY_NODE_NAMES[n["name"]]})
            continue
        if n["name"] in HUB_CAPS_NODE_NAMES and n["active"] and n["sprite"]:
            shell.append({"path": n["path"], "x": n["x"], "y": n["y"], "order": n["order"],
                          "sprite": n["sprite"], "category": "hub_caps"})
            continue
        if (n["name"] == "Center" and SEAT_CENTER_PARENT_PREFIX in n["path"] and n["active"] and n["sprite"]):
            shell.append({"path": n["path"], "x": n["x"], "y": n["y"], "order": n["order"],
                          "sprite": n["sprite"], "category": "seat_center"})
            continue
        if n["active"] and n["sprite"]:
            shell.append({"path": n["path"], "x": n["x"], "y": n["y"], "order": n["order"], "sprite": n["sprite"]})
    return shell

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

    # sprites por nome (shell de cada carroceria + fallback de categoria sem variante na pasta
    # carsmaker/parts, ex. Hub_Caps_01/Wheel/Rearview_Mirror/Tire_P235/icones de carroceria, que
    # ficam fora de carsmaker/parts/*)
    by_name = {o.read().m_Name: o for o in env.objects if o.type.name == "Sprite" and o.read().m_Name not in exported}

    def export_by_name(sprite_name):
        if not sprite_name or sprite_name in exported:
            return
        o = by_name.get(sprite_name)
        if o is not None:
            export(o, sprite_name)

    breeds_list = []
    for breed_id, root_pid in BREED_SCALEPARENT_PIDS.items():
        nodes = walk_breed(objs, root_pid)
        shell = build_shell(nodes)
        for entry in shell:
            entry["sortingOrder"] = entry.pop("order")
            export_by_name(entry.get("sprite"))
        breeds_list.append({"id": breed_id, "shell": shell})
        print(f"{breed_id}: {len(shell)} nos no shell ({sum(1 for e in shell if 'category' in e)} editaveis)")

    for breed_id, icon_sprite in BREED_ICON_SPRITES.items():
        export_by_name(icon_sprite)
    export_by_name(GENERIC_BREED_ICON)

    # lista (nao dict) porque o cliente usa JsonUtility, que nao desserializa Dictionary.
    categories_list = [{"name": k, "items": v} for k, v in sorted(categories.items())]
    sprites_list = [{"name": n, **info} for n, info in sorted(exported.items())]
    catalog = {"breeds": breeds_list, "categories": categories_list, "sprites": sprites_list}
    catalog_path = OUT / "catalog.json"
    catalog_path.write_text(json.dumps(catalog, indent=1))
    write_text_meta(catalog_path)

    print(f"sprites exportados: {len(exported)} -> {OUT_SPRITES}")
    print(f"categorias: {{ {', '.join(f'{k}: {len(v)}' for k, v in categories.items())} }}")
    print(f"catalogo -> {catalog_path}")


if __name__ == "__main__":
    main()
