#!/usr/bin/env python3
"""Via 1: causa COMPROVADA, item a item, dos itens "missing" de D4 (issue #104, plano seção 15).

Cadeia real que produz o que o cliente desenha/arrasta num interior (tools/export_interior.py):
  1. tools/export_world_map.py --level levelN  -> out/scene-extract/levelN_world.json["renderers"]
     (um row por SpriteRenderer da cena; descarta, linhas 190-208: sem sprite exportado,
     `m_Enabled` falso, hierarquia inativa (m_IsActive de ancestrais, linha 99/197), badge, nomes
     Fashion_Drop/Iris e qualquer GameObject/sprite com "night" no nome; alfa/cor NÃO filtra,
     só é copiado; SpriteMask/maskInteraction e sorting layer não são lidos).
  2. tools/build_interior_slice.py -> Resources/Interiors/<chave>/<chave>.json["renderers"]
     (descarta clima fora de Clear/Rain/Snow e PNG ausente).
  3. tools/mark_interior_items.py -> <chave>_items.json["items"]: marca como arrastável SÓ o renderer
     cujo go_id é o PRÓPRIO GameObject do LevelItem ("So o proprio GameObject do LevelItem e marcado
     (filhos nao)") - casando por (go, sprite, x, y).
  4. tools/parity_scenarios.py::grade_items: missing = item do original cujo renderer não está em
     <chave>_items.json["items"].

Este script junta, por item missing, a evidência de cada etapa (inspect.json do levelN, world.json,
<chave>.json, <chave>_items.json, PWC.Level.LevelItem de out/mb) e decide a causa por regra
(`cause_from_evidence`). A via 2 independente (binário da cena, UnityPy) está em
tools/verify_missing_items_cause_unitypy.py; tools/test_classify_missing_items_cause.py exige que as
duas concordem item a item.

Saída: out/recon/missing_items_cause.json
uso: python3 tools/classify_missing_items_cause.py [--data-root <checkout com out/scene-extract>]
"""
from __future__ import annotations

import argparse
import collections
import gzip
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import classify_missing_items as cmi  # noqa: E402

CAUSES = (
    "child_sprite_not_marked",          # sprite do item mora num filho; o filho chega ao cliente mas mark_interior_items só marca o GO do LevelItem
    "child_sprite_not_in_client",       # sprite em filho visível pelos campos, mas o filho não chegou ao <chave>.json
    "child_sprite_hidden",              # só filhos com SpriteRenderer desabilitado/sem sprite/alfa 0
    "spine_only_not_marked",            # sem SpriteRenderer; desenhado por Spine (SkeletonAnimation) que o cliente já desenha em animations.spines, sem marcar como item
    "spine_only_not_in_client",         # sem SpriteRenderer; Spine no original, ausente do <chave>.json
    "no_sprite_renderer",               # nenhum SpriteRenderer nem SkeletonAnimation no GO/descendentes
    "own_sprite_dropped_by_night_filter",  # SpriteRenderer próprio visível, descartado pela heurística "night" (export_world_map.py:206)
    "own_sprite_disabled",              # SpriteRenderer próprio com m_Enabled=0
    "own_sprite_hidden",                # SpriteRenderer próprio sem sprite/alfa 0
    "own_sprite_not_in_client_other",   # próprio visível, fora do cliente por outro filtro
    "own_sprite_in_client_not_marked",  # próprio no cliente, mas não marcado/casado
    "levelitem_disabled",               # LevelItem.m_Enabled=0 no original (não arrasta lá também)
    "not_missing",
)
SHOULD_DRAG = {"child_sprite_not_marked", "spine_only_not_marked", "own_sprite_dropped_by_night_filter", "own_sprite_in_client_not_marked"}
_ALL_STRUCT = {"own_sprite_visible", "own_sprite_hidden", "child_sprite_visible", "child_sprite_hidden",
               "no_sprite_renderer"}
# causa da via 1 -> causas estruturais (via 2) compatíveis
EXPECTED_STRUCTURAL = {
    "child_sprite_not_marked": {"child_sprite_visible"},
    "child_sprite_not_in_client": {"child_sprite_visible", "child_sprite_hidden"},
    "child_sprite_hidden": {"child_sprite_hidden"},
    "spine_only_not_marked": {"no_sprite_renderer"},
    "spine_only_not_in_client": {"no_sprite_renderer"},
    "no_sprite_renderer": {"no_sprite_renderer"},
    "own_sprite_dropped_by_night_filter": {"own_sprite_visible"},
    "own_sprite_disabled": {"own_sprite_hidden"},
    "own_sprite_hidden": {"own_sprite_hidden"},
    "own_sprite_not_in_client_other": {"own_sprite_visible", "own_sprite_hidden"},
    "own_sprite_in_client_not_marked": {"own_sprite_visible"},
    "levelitem_disabled": _ALL_STRUCT,
    "not_missing": {"own_sprite_visible"},
}


SPINE_NEAR = 2.0  # distância Manhattan (unidades de mundo) entre o LevelItem e o esqueleto Spine do cliente


def _visible(s: dict) -> bool:
    return bool(s["enabled"]) and s["sprite_path_id"] != 0 and s["alpha"] > 0


def cause_from_evidence(ev: dict) -> str:
    if ev.get("levelitem_enabled") is False:
        return "levelitem_disabled"
    if ev.get("marked"):
        return "not_missing"
    own = ev.get("own_sr") or []
    if own:
        if any(s.get("client_index") is not None for s in own):
            return "own_sprite_in_client_not_marked"
        if not any(s["enabled"] for s in own):
            return "own_sprite_disabled"
        if not any(_visible(s) for s in own):
            return "own_sprite_hidden"
        if "night" in ev["name"].lower() or any("night" in (s.get("sprite_file") or "").lower() for s in own):
            return "own_sprite_dropped_by_night_filter"
        return "own_sprite_not_in_client_other"
    children = ev.get("child_srs") or []
    if children:
        visible = [s for s in children if _visible(s)]
        if not visible:
            return "child_sprite_hidden"
        if any(s.get("client_index") is not None for s in visible):
            return "child_sprite_not_marked"
        return "child_sprite_not_in_client"
    spine = ev.get("spine") or []
    if spine:
        if any(sp.get("client_spine") is not None for sp in spine):
            return "spine_only_not_marked"
        return "spine_only_not_in_client"
    return "no_sprite_renderer"


def should_drag(ev: dict) -> bool:
    return cause_from_evidence(ev) in SHOULD_DRAG


def default_data_root() -> Path:
    """Onde estão os dados ignorados pelo git (out/scene-extract/levelN*). Ordem: $AW_DATA_ROOT, este
    checkout, o checkout principal do repositório (pai de `git rev-parse --git-common-dir`)."""
    if os.environ.get("AW_DATA_ROOT"):
        return Path(os.environ["AW_DATA_ROOT"])
    if (ROOT / "out/scene-extract/level15_world.json").exists():
        return ROOT
    common = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=ROOT,
                            capture_output=True, text=True, check=True).stdout.strip()
    return Path(common).parent


def level_by_key(root: Path) -> dict[str, str]:
    catalog = (root / "client/AvatarWorldClient/Assets/Scripts/Core/World/InteriorCatalog.cs").read_text()
    return dict(re.findall(r'"(\w+)" \}, // .*? -> (level\d+)', catalog))


def _missing_from_state(note: str) -> list[int]:
    m = re.search(r"missing=\[([^\]]*)\]", note)
    return [int(x) for x in m.group(1).split(", ") if x] if m and m.group(1) else []


def _levelitems(root: Path) -> dict[tuple[str, int], dict]:
    out = {}
    for line in gzip.open(root / "out/mb/PWC.Level.LevelItem.jsonl.gz", "rt"):
        r = json.loads(line)
        out[(r["_file"], r["m_GameObject"]["m_PathID"])] = r
    return out



def min_cost_assignment(cost):
    """Atribuicao 1-para-1 de custo total minimo (algoritmo hungaro, O(n^2 m)); devolve pares (linha, coluna).
    Retangular: atribui min(linhas, colunas) pares. Equivale a scipy.optimize.linear_sum_assignment, sem a dependencia."""
    if not cost or not cost[0]:
        return []
    transposed = len(cost) > len(cost[0])
    a = [list(col) for col in zip(*cost)] if transposed else cost
    n, m = len(a), len(a[0])
    INF = float("inf")
    u, v = [0.0] * (n + 1), [0.0] * (m + 1)
    p, way = [0] * (m + 1), [0] * (m + 1)
    for i in range(1, n + 1):
        p[0], j0 = i, 0
        minv, used = [INF] * (m + 1), [False] * (m + 1)
        while True:
            used[j0] = True
            i0, delta, j1 = p[j0], INF, 0
            for j in range(1, m + 1):
                if not used[j]:
                    cur = a[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j], way[j] = cur, j0
                    if minv[j] < delta:
                        delta, j1 = minv[j], j
            for j in range(m + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while j0:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
    pairs = [(p[j] - 1, j - 1) for j in range(1, m + 1) if p[j]]
    return sorted((c, r) for r, c in pairs) if transposed else sorted(pairs)

def evidence_for_level(root: Path, data_root: Path, key: str, level: str, missing: list[int],
                       levelitems: dict) -> tuple[list[dict], dict]:
    scene = data_root / "out/scene-extract"
    inspect = json.loads((scene / f"{level}.inspect.json").read_text())
    world = json.loads((scene / f"{level}_world.json").read_text())
    interior = root / f"client/AvatarWorldClient/Assets/Resources/Interiors/{key}"
    client = json.loads((interior / f"{key}.json").read_text())["renderers"]
    marked = set(json.loads((interior / f"{key}_items.json").read_text())["items"])
    items = json.loads((root / "tools/data/scene_items.json").read_text())[level]["items"]
    by_id = {it["goId"]: it for it in items}

    exported = {(e["source"]["file"], e["source"]["path_id"]): e["file"] for e in inspect["exported_sprites"]}
    srs = collections.defaultdict(list)
    for s in inspect["sprite_renderers"]:
        srs[s["game_object_path_id"]].append(s)
    skel_gos = {b["game_object_path_id"] for b in inspect["behaviours"]
                if b["script"]["name"] == "SkeletonAnimation" and b["script"].get("namespace") == "Spine.Unity"}
    client_spines = json.loads((interior / f"{key}.json").read_text())["animations"].get("spines", [])
    world_rows = collections.defaultdict(list)
    for r in world["renderers"]:
        world_rows[r["go_id"]].append(r)
    client_at = collections.defaultdict(list)
    for i, r in enumerate(client):
        client_at[(r["go"], r["sprite"], round(r["x"], 4), round(r["y"], 4))].append(i)

    def sr_ev(gid: int) -> list[dict]:
        out = []
        rows = world_rows.get(gid, [])
        for s in srs.get(gid, []):
            sprite_file = exported.get((s["sprite"]["file"], s["sprite"]["path_id"]), "")
            row = next((r for r in rows if r["sprite"] == sprite_file), None)
            idx = None
            if row is not None:
                cands = client_at.get((row["go"], row["sprite"].removesuffix(".png"),
                                       round(row["x"], 4), round(row["y"], 4)), [])
                idx = cands[0] if cands else None
            out.append({"go_id": gid, "go": s["game_object"], "enabled": bool(s["enabled"]),
                        "sprite_path_id": s["sprite"]["path_id"], "sprite_file": sprite_file,
                        "alpha": s["color"]["a"], "in_world": row is not None, "client_index": idx})
        return out

    groups = cmi.classify_missing_for_level(missing, items)
    group_of = {g: name for name in ("numbered_duplicate", "bare_duplicate", "unique") for g in groups[name]}
    # Spine do item -> esqueleto em <chave>.json["animations"]["spines"]: atribuição 1-para-1 de custo total
    # mínimo (distância Manhattan ao LevelItem; min_cost_assignment, hungaro sem scipy). Gulosa errava quando dois itens
    # ficam a distâncias parecidas de dois esqueletos (mall_t1s4: tesouras 01/02).
    spine_ds = [d for g in missing for d in by_id[g]["descendants"] if d in skel_gos]
    owner = {d: g for g in missing for d in by_id[g]["descendants"] if d in skel_gos}
    spine_hit = {}
    if spine_ds and client_spines:
        cost = [[abs(sp["x"] - by_id[owner[d]]["x"]) + abs(sp["y"] - by_id[owner[d]]["y"]) for sp in client_spines]
                for d in spine_ds]
        big = [[c if c <= SPINE_NEAR else 1e6 for c in row] for row in cost]
        for r, c in min_cost_assignment(big):
            if cost[r][c] <= SPINE_NEAR:
                spine_hit[spine_ds[r]] = int(c)
    out = []
    for gid in missing:
        it = by_id[gid]
        li = levelitems.get((level, gid))
        own = sr_ev(gid)
        children = [e for d in it["descendants"] if d != gid for e in sr_ev(d)]
        spine = [{"go_id": d, "client_spine": spine_hit.get(d),
                  "client_skeleton": client_spines[spine_hit[d]]["skeleton"] if d in spine_hit else None}
                 for d in it["descendants"] if d in skel_gos]
        ev = {"key": key, "level": level, "goId": gid, "name": it["go"], "name_group": group_of.get(gid, "unknown_id"),
              "x": it["x"], "y": it["y"],
              "levelitem_enabled": bool(li["m_Enabled"]) if li else None,
              "levelitem_mb_path_id": li["_path_id"] if li else None,
              "own_sr": own, "child_srs": children, "spine": spine,
              "marked": any(s["client_index"] in marked for s in own)}
        # estados alternativos (Open/Hanged/__Powder...): SpriteRenderer filho que não chega ao world.json
        # (desabilitado ou sob GameObject inativo). Não é a causa do missing - convive com um filho visível.
        ev["hidden_alt_state_children"] = [s["go"] for s in children if not s["in_world"]]
        ev["cause"] = cause_from_evidence(ev)
        ev["should_drag"] = ev["cause"] in SHOULD_DRAG
        ev["evidence"] = [
            f"out/mb/PWC.Level.LevelItem.jsonl.gz _file={level} m_GameObject={gid} m_Enabled={ev['levelitem_enabled']}",
            f"out/scene-extract/{level}.inspect.json sprite_renderers game_object_path_id={gid}: {len(own)} (proprio)",
            f"tools/data/scene_items.json[{level}] goId={gid} descendants com SpriteRenderer: "
            + ", ".join(f"{s['go']}#{s['go_id']}" for s in children),
            f"out/scene-extract/{level}_world.json renderers go_id em descendants: "
            + str(sum(s["in_world"] for s in children)),
            f"out/scene-extract/{level}.inspect.json behaviours SkeletonAnimation em descendants: "
            + str([sp["go_id"] for sp in spine]) + f"; {key}.json animations.spines: "
            + str([(sp["client_spine"], sp["client_skeleton"]) for sp in spine]),
            f"Interiors/{key}/{key}.json indices: {[s['client_index'] for s in own + children if s['client_index'] is not None]}"
            f" (nenhum em {key}_items.json)",
        ]
        out.append(ev)
    own_gids = set(srs)
    miss = set(missing)
    non_missing = collections.Counter("own_sr" if it["goId"] in own_gids else "no_own_sr"
                                      for it in items if it["goId"] not in miss)
    return out, non_missing


def classify_all(root: Path, data_root: Path) -> dict:
    state = json.loads((root / "reports/parity/scenario_state.json").read_text())
    levels = level_by_key(root)
    levelitems = _levelitems(root)
    by_key, non_missing = {}, collections.Counter({"own_sr": 0, "no_own_sr": 0})
    for key, dims in sorted(state.items()):
        d4 = dims.get("D4", {})
        if d4.get("state") not in ("red", "green"):
            continue
        missing = _missing_from_state(d4.get("last_note", ""))
        evs, nm = evidence_for_level(root, data_root, key, levels[key], missing, levelitems)
        non_missing.update(nm)
        if evs:
            by_key[key] = evs
    return {"by_key": by_key, "non_missing": dict(non_missing)}


def summarize(result: dict) -> dict:
    items = [it for evs in result["by_key"].values() for it in evs]
    per_interior = {}
    for key, evs in result["by_key"].items():
        per_interior[key] = {
            "level": evs[0]["level"], "missing": len(evs),
            "by_cause": dict(collections.Counter(e["cause"] for e in evs)),
            "by_name_group": dict(collections.Counter(e["name_group"] for e in evs)),
            "should_drag": sum(e["should_drag"] for e in evs),
        }
    return {
        "total_missing": len(items),
        "by_cause": dict(collections.Counter(e["cause"] for e in items)),
        "by_cause_unique_419": dict(collections.Counter(e["cause"] for e in items if e["name_group"] != "numbered_duplicate")),
        "by_name_group": dict(collections.Counter(e["name_group"] for e in items)),
        "should_drag": sum(e["should_drag"] for e in items),
        "items_with_hidden_alt_state_children": sum(bool(e["hidden_alt_state_children"]) for e in items),
        "non_missing_items_sprite_ownership": result["non_missing"],
        "per_interior": per_interior,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-root", type=Path, default=None)
    ap.add_argument("--out", type=Path, default=ROOT / "out/recon/missing_items_cause.json")
    a = ap.parse_args(argv)
    result = classify_all(ROOT, a.data_root or default_data_root())
    summary = summarize(result)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps({"summary": summary, "items": result["by_key"]}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "per_interior"}, indent=1, ensure_ascii=False))
    print(f"-> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
