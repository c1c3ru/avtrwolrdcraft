#!/usr/bin/env python3
"""Via 2 (independente) da causa dos itens "missing" de D4: lê o BINÁRIO da cena (UnityPy), não os JSONs
do pipeline do cliente.

Diferenças deliberadas em relação à via 1 (tools/classify_missing_items_cause.py), pra que as duas não
compartilhem o mesmo erro:
  - a lista de missing é recomputada pela lógica de tools/parity_scenarios.py::grade_items
    (reports/parity/scenarios/<chave>.json + <chave>_items.json), não lida de scenario_state.json;
  - a hierarquia vem de Transform.m_Children e GameObject.m_Component do levelN (não de
    tools/data/scene_items.json["descendants"] nem de <levelN>.inspect.json);
  - visibilidade é decidida pelos campos crus: SpriteRenderer.m_Enabled, m_Sprite != 0, m_Color.a > 0,
    m_MaskInteraction, e GameObject.m_IsActive do próprio objeto e de TODOS os ancestrais até a raiz;
  - o tipo de script dos MonoBehaviours vem de out/mb/*.jsonl.gz (extrator separado), só como contexto.

Precisa do UnityPy (tools/venv). Saída: out/recon/missing_items_cause_unitypy.json
  {chave: {goId: {name, level, levelitem_enabled, own_sr: [...], child_srs: [...], other_renderers: [...],
                  scripts: [...], structural_cause}}}

structural_cause (só estrutura do original, sem olhar o cliente):
  own_sprite_visible      - o GameObject do LevelItem tem SpriteRenderer próprio visível
  own_sprite_hidden       - tem SpriteRenderer próprio, mas desabilitado/sem sprite/alfa 0/inativo
  child_sprite_visible    - sem SpriteRenderer próprio; >=1 descendente com SpriteRenderer visível
  child_sprite_hidden     - sem SpriteRenderer próprio; descendentes com SpriteRenderer, nenhum visível
  no_sprite_renderer      - nenhum SpriteRenderer no GameObject nem em descendentes

uso: tools/venv/bin/python tools/verify_missing_items_cause_unitypy.py [--data-root <checkout com out/scene-extract>]
"""
from __future__ import annotations

import argparse
import collections
import gzip
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
from classify_missing_items_cause import default_data_root, level_by_key  # noqa: E402


def missing_by_grade_items(contract: dict, client_items: dict) -> list[int]:
    """Mesma regra de parity_scenarios.grade_items, reescrita aqui de propósito (via independente)."""
    entries = [e for e in contract.get("items", []) if e.get("status") != "unknown"]
    marked = set(client_items.get("items", []))
    out = []
    for e in entries:
        idx = e.get("client_renderer_index")
        if idx is None or idx not in marked:
            out.append(e["id"])
    return sorted(out)


def sr_visible(sr: dict) -> bool:
    return bool(sr["enabled"]) and sr["sprite_path_id"] != 0 and sr["alpha"] > 0 and sr["chain_active"]


def structural_cause(own_srs: list[dict], child_srs: list[dict]) -> str:
    if own_srs:
        return "own_sprite_visible" if any(sr_visible(s) for s in own_srs) else "own_sprite_hidden"
    if child_srs:
        return "child_sprite_visible" if any(sr_visible(s) for s in child_srs) else "child_sprite_hidden"
    return "no_sprite_renderer"


def scripts_by_go(mb_dir: Path, wanted: dict[str, set[int]]) -> dict[tuple[str, int], list[str]]:
    out = collections.defaultdict(list)
    for path in sorted(mb_dir.glob("*.jsonl.gz")):
        cls = path.name[:-len(".jsonl.gz")]
        for line in gzip.open(path, "rt"):
            if '"_file"' not in line:
                continue
            r = json.loads(line)
            f = r.get("_file")
            if f in wanted:
                g = (r.get("m_GameObject") or {}).get("m_PathID")
                if g in wanted[f]:
                    out[(f, g)].append(cls)
    return out


def analyse_level(scene_path: Path, level: str, go_ids: list[int]) -> dict[int, dict]:
    import UnityPy
    env = UnityPy.load(str(scene_path))
    objs = {o.path_id: o for o in env.objects if o.assets_file.name == level}
    cache: dict[int, dict] = {}

    def tt(pid):
        if pid not in cache:
            cache[pid] = objs[pid].read_typetree()
        return cache[pid]

    def components(gid):
        return [(objs[c["component"]["m_PathID"]].type.name, c["component"]["m_PathID"])
                for c in tt(gid)["m_Component"] if c["component"]["m_PathID"] in objs]

    def transform_of(gid):
        return next(pid for t, pid in components(gid) if t in ("Transform", "RectTransform"))

    def chain_active(gid):
        tpid = transform_of(gid)
        while tpid:
            g = tt(tpid)["m_GameObject"]["m_PathID"]
            if not tt(g)["m_IsActive"]:
                return False
            tpid = tt(tpid)["m_Father"]["m_PathID"]
        return True

    def renderers(gid):
        srs, others = [], []
        for t, pid in components(gid):
            if t == "SpriteRenderer":
                d = tt(pid)
                srs.append({"go_id": gid, "go": tt(gid)["m_Name"], "renderer_path_id": pid,
                            "enabled": bool(d["m_Enabled"]), "sprite_path_id": d["m_Sprite"]["m_PathID"],
                            "alpha": d["m_Color"]["a"], "mask_interaction": d.get("m_MaskInteraction", 0),
                            "sorting_order": d["m_SortingOrder"], "chain_active": chain_active(gid)})
            elif t in ("MeshRenderer", "SkinnedMeshRenderer", "ParticleSystemRenderer", "LineRenderer"):
                others.append({"go_id": gid, "go": tt(gid)["m_Name"], "type": t,
                               "enabled": bool(tt(pid).get("m_Enabled", 1))})
        return srs, others

    out = {}
    for gid in go_ids:
        own, own_other = renderers(gid)
        child_srs, child_other, subtree = [], [], []
        stack = [c["m_PathID"] for c in tt(transform_of(gid))["m_Children"]]
        while stack:
            tpid = stack.pop()
            if tpid not in objs:
                continue
            cg = tt(tpid)["m_GameObject"]["m_PathID"]
            subtree.append(cg)
            s, o = renderers(cg)
            child_srs += s
            child_other += o
            stack += [c["m_PathID"] for c in tt(tpid)["m_Children"]]
        out[gid] = {"name": tt(gid)["m_Name"], "item_chain_active": chain_active(gid),
                    "own_sr": own, "child_srs": child_srs, "other_renderers": own_other + child_other,
                    "subtree": subtree, "structural_cause": structural_cause(own, child_srs)}
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-root", type=Path, default=None)
    ap.add_argument("--out", type=Path, default=ROOT / "out/recon/missing_items_cause_unitypy.json")
    a = ap.parse_args(argv)
    data_root = a.data_root or default_data_root()
    levels = level_by_key(ROOT)
    interiors = ROOT / "client/AvatarWorldClient/Assets/Resources/Interiors"
    li = {}
    for line in gzip.open(ROOT / "out/mb/PWC.Level.LevelItem.jsonl.gz", "rt"):
        r = json.loads(line)
        li[(r["_file"], r["m_GameObject"]["m_PathID"])] = r

    per_key = {}
    for cpath in sorted((ROOT / "reports/parity/scenarios").glob("*.json")):
        key = cpath.stem
        items_path = interiors / key / f"{key}_items.json"
        if key not in levels or not items_path.exists():
            continue
        contract = json.loads(cpath.read_text())
        missing = missing_by_grade_items(contract, json.loads(items_path.read_text()))
        if missing:
            per_key[key] = missing

    result, wanted = {}, collections.defaultdict(set)
    for key, missing in sorted(per_key.items()):
        level = levels[key]
        info = analyse_level(data_root / "out/scene-extract" / level, level, missing)
        for gid, d in info.items():
            rec = li.get((level, gid))
            d["level"] = level
            d["levelitem_enabled"] = bool(rec["m_Enabled"]) if rec else None
            d["levelitem_renderer_ref"] = rec["_renderer"]["m_PathID"] if rec else None
            wanted[level].add(gid)
            wanted[level].update(d["subtree"])
        result[key] = {str(g): info[g] for g in missing}
    scripts = scripts_by_go(ROOT / "out/mb", wanted)
    for key, items in result.items():
        for g, d in items.items():
            d["scripts"] = sorted(set(scripts.get((d["level"], int(g)), [])))
            d["subtree_scripts"] = sorted({c for sg in d["subtree"] for c in scripts.get((d["level"], sg), [])})
            del d["subtree"]
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(result, separators=(",", ":"), ensure_ascii=False) + "\n")
    counts = collections.Counter(d["structural_cause"] for items in result.values() for d in items.values())
    print(f"{len(result)} interiores, {sum(counts.values())} missing (via grade_items): {dict(counts)} -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
