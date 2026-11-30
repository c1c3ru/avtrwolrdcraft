#!/usr/bin/env python3
"""Exporta os drops de roupa do original (PWC.Level.ClothesDropDataMap + PDTextBulkData) para Resources/ClothesDrops/drops.json.

Cada ClothesDropDataMap_<Loja>_L<level> e uma lista de (data, conjunto de pecas); o conjunto e um PDTextBulkData
"ClothesDrop_BulkData_<Tema>[_LD<n>]_L<level>" com skins por tipo de esqueleto (so spineType 1 = adulto humano tem pecas aqui).
Skin "Shirt_Special/643" vira o id do editor "shirt_special_643". Conjunto "Empty" = sem drop naquela data.

Fonte: out/mb/*.jsonl.gz (dumps do datapack). uso: python3 tools/export_clothes_drops.py [--mb out/mb] [--out saida.json]   (padrao: out/mb -> Resources do cliente)
"""
import argparse, gzip, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / "client/AvatarWorldClient/Assets/Resources/ClothesDrops/drops.json"


MB = ROOT / "out/mb"


def level_type_values():
    """Valores do enum PWC.Game.LevelType (nome -> numero) lidos do cpp2il; o sufixo `_L<n>` dos mapas faz parte do NOME, nao e o valor
    (EnsureData carrega `ClothesDropMap_` + LevelType.ToString())."""
    f = ROOT / "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Game/LevelType.cs"
    vals = {}
    if f.is_file():
        for m in re.finditer(r"^\s*([A-Za-z0-9_]+) = (\d+),", f.read_text(), re.M):
            vals[m.group(1)] = int(m.group(2))
    return vals


def rows(name):
    for l in gzip.open(MB / f"{name}.jsonl.gz", "rt"):
        r = json.loads(l)
        if r.get("_file") == "resources.assets":
            yield r


def main():
    global MB
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mb", type=Path, default=MB)
    ap.add_argument("--out", type=Path, default=DEST)
    a = ap.parse_args()
    MB = a.mb
    bulk = {r["_path_id"]: r for r in rows("PWC.PersistentData.PDTextBulkData") if r["m_Name"].startswith("ClothesDrop")}
    stores = []
    levels = level_type_values()
    for m in sorted(rows("PWC.Level.ClothesDropDataMap"), key=lambda r: r["m_Name"]):
        match = re.match(r"ClothesDropMap_(.+?)_L(\d+)$", m["m_Name"])
        level_name = m["m_Name"][len("ClothesDropMap_"):]
        drops = []
        for d in m["_timeToClothesData"]:
            b = bulk[d["data"]["m_PathID"]]
            n = re.match(r"ClothesDrop_BulkData_(.+?)(?:_LD\d+)?_L\d+$", b["m_Name"])
            items = []
            for sp in b["_clothingItemsBySpineType"]:
                if sp["spineType"] != 1:
                    continue
                for c in sp["clothingPD"]:
                    i = c["skinName"].lower().replace("/", "_")
                    if i not in items:
                        items.append(i)
            drops.append({"date": "%04d-%02d-%02d" % (d["year"], d["month"], d["day"]),
                          "name": n.group(1) if n else b["m_Name"], "items": items})
        drops.sort(key=lambda x: x["date"])
        stores.append({"key": match.group(1), "levelTypeName": level_name,
                       "levelType": levels.get(level_name, -1), "drops": drops})
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps({"stores": stores}, ensure_ascii=False))
    print(len(stores), "lojas,", sum(len(s["drops"]) for s in stores), "drops ->", a.out)


if __name__ == "__main__":
    main()
