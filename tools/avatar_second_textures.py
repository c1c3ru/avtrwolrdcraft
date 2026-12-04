"""Attach the original `_ST` (second texture) art to items already in the avatar clothing manifest.

In the original, `SUTUtils.TryAddSkin` takes every texture whose name ends in `_ST` of a colored (`_Color`) skin,
strips the suffix to find the template page and sets it as `_SecondTex` (keyword USE_SECOND_TEXTURE) on that page's
material. Shader `Custom/SkeletonMultiColor`: `out = lerp(tinted main, second, second.a)`, i.e. untinted art painted
over the colored piece in the same UV space. Evidence: out/recon/tasks/T034/ST_SUFFIX_FINDINGS.md.

This step only adds `"second": "<png>"` to manifest pieces (idempotent), copying the PNG next to the others with a
Unity .meta cloned from an existing one. It never adds or removes items.

uso: python3 tools/avatar_second_textures.py [--dry-run]
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import re
import shutil
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UNITY = ROOT / "client/AvatarWorldClient/Assets"
CLOTHING = UNITY / "Resources/AvatarSpine/Clothing"
MANIFEST = UNITY / "Resources/AvatarSpine/clothing-manifest.json"
TEXTURES = ROOT / "out/assets/Texture2D"
ROWS = ROOT / "out/assets/avatar-resources.json"


def plan(rows, texture_names, items):
    """({(item_id, template): (source_png, output_png)}, [skipped]) for every `_st` piece of a manifest item."""
    tex = collections.defaultdict(list)
    for name in texture_names:
        tex[name.casefold()].append(name)
    pieces = collections.defaultdict(lambda: collections.defaultdict(set))
    for r in rows:
        parts = r["path"].casefold().split("/")
        pieces[parts[-2]][parts[-1]].add(r["path_id"])
    by_id = {it["id"]: it for it in items}
    out, skipped = {}, []
    for item_id in sorted(pieces):
        if item_id not in by_id:
            continue
        for piece in sorted(pieces[item_id]):
            if not piece.endswith("_st"):
                continue
            base = "templates/" + piece[:-3]
            target = next((p["template"] for p in by_id[item_id]["pieces"] if p["template"].casefold() == base), None)
            if target is None:
                skipped.append({"item": item_id, "piece": piece, "reason": "base piece not in manifest item"})
                continue
            cands = sorted((name, pid) for pid in pieces[item_id][piece] for name in tex.get(f"{piece}_{pid}.png", []))
            if len(cands) != 1:
                skipped.append({"item": item_id, "piece": piece, "reason": f"{len(cands)} texture candidates"})
                continue
            name, pid = cands[0]
            out[(item_id, target)] = (name, f"{piece}__{pid}.png")
    return out, skipped


def apply(items, planned):
    """Set piece["second"] from the plan; returns how many pieces changed."""
    changed = 0
    for it in items:
        for p in it["pieces"]:
            hit = planned.get((it["id"], p["template"]))
            if hit and p.get("second") != hit[1]:
                p["second"] = hit[1]
                changed += 1
    return changed


def png_size(path):
    with open(path, "rb") as fh:
        return struct.unpack(">II", fh.read(24)[16:24])


def ensure_meta(path, template):
    meta = Path(str(path) + ".meta")
    if meta.exists():
        return
    guid = hashlib.sha256(("avatarworld-re:" + path.relative_to(UNITY).as_posix()).encode()).hexdigest()[:32]
    text = re.sub(r"^guid:\s*[0-9a-fA-F]{32}\s*$", "guid: " + guid, template, count=1, flags=re.M)
    meta.write_text("\n".join(line.rstrip() for line in text.splitlines()) + "\n", encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    rows = json.loads(ROWS.read_text(encoding="utf-8"))
    planned, skipped = plan(rows, [p.name for p in TEXTURES.iterdir()], manifest["items"])
    base_file = {(it["id"], p["template"]): p["file"] for it in manifest["items"] for p in it["pieces"]}
    for key, (src, _) in list(planned.items()):
        if png_size(TEXTURES / src) != png_size(CLOTHING / base_file[key]):
            skipped.append({"item": key[0], "piece": key[1], "reason": "canvas differs from base piece"})
            del planned[key]
    print(json.dumps({"planned": len(planned), "items": len({k[0] for k in planned}), "skipped": skipped}, indent=1))
    if a.dry_run:
        return
    template = next(CLOTHING.glob("*.png.meta")).read_text(encoding="utf-8")
    for src, out_name in planned.values():
        if not (CLOTHING / out_name).exists():
            shutil.copyfile(TEXTURES / src, CLOTHING / out_name)
        ensure_meta(CLOTHING / out_name, template)
    if apply(manifest["items"], planned):
        MANIFEST.write_text(json.dumps(manifest, indent=2), encoding="utf-8")  # mesmo formato do arquivo atual


if __name__ == "__main__":
    main()
