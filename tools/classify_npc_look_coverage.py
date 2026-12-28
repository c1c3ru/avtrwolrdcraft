#!/usr/bin/env python3
"""Reconcilia registros de avatares do mapa com manifestos de look por cena (#203).

O catálogo C# define o universo de interiores, inclusive os que não têm
manifesto NPC. A identidade de cobertura é (chave da cena, ID), não ID global.
O relatório mede presença de entradas no manifesto, não renderização Unity.

Uso: python3 tools/classify_npc_look_coverage.py
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

from audit_interior_catalog_completeness import CATALOG, parse_catalog

ROOT = Path(__file__).resolve().parent.parent
INTERIOR_NPCS = ROOT / "out/recon/interior_npcs.json"
INTERIORS_DIR = ROOT / "client/AvatarWorldClient/Assets/Resources/Interiors"


def load_covered_ids() -> dict[str, set[int]]:
    covered = {}
    for path in INTERIORS_DIR.glob("*/*_npcs.json"):
        key = path.parent.name
        if path.name != f"{key}_npcs.json":
            continue
        covered[key] = {n["id"] for n in json.loads(path.read_text())["npcs"]}
    return covered


def classify(all_interiors: dict, covered_ids: dict[str, set[int]],
             catalog_keys: set[str] | None = None) -> dict:
    if catalog_keys is None:
        catalog_keys = {key for key, _, _ in parse_catalog(CATALOG.read_text())}
    source_keys_outside_catalog = sorted(set(all_interiors) - catalog_keys)
    catalog_keys_without_npc_manifest = sorted(catalog_keys - set(covered_ids))
    catalog_keys_without_source_data = sorted(catalog_keys - set(all_interiors))
    interiors = {k: v for k, v in all_interiors.items() if k in catalog_keys}

    total_avatars = 0
    uncovered = []
    for key, v in sorted(interiors.items()):
        pet_ids = {p["id"] for p in v.get("pets", [])}
        script_ids = {s["avatarId"] for s in v.get("scriptSpawns", [])}
        bg_ids = set(v.get("backgroundCharacters", []))
        for a in v["avatars"]:
            total_avatars += 1
            if a["id"] in covered_ids.get(key, set()):
                continue
            reasons = [r for r, ids in (("pet", pet_ids), ("scriptSpawn", script_ids),
                                         ("backgroundCharacter", bg_ids)) if a["id"] in ids]
            if key not in covered_ids:
                reasons.insert(0, "missingNpcManifest")
            uncovered.append({"key": key, "id": a["id"], "reasons": reasons or ["unknown"]})

    # Achado: ids fora de 9xxxxx (convencao de pet usada em docs/RECON_INTERIOR_NPCS.md) que ficaram
    # sem look E sem nenhuma razao conhecida - nao resolvidos por nenhuma das tres listas, nem pela
    # propria convencao de faixa de id que a doc usa pra identificar pets.
    unresolved = [u for u in uncovered if u["reasons"] == ["unknown"]]
    # Achado: id na faixa 9xxxxx (convencao de pet) mas AUSENTE da lista "pets" do seu proprio
    # interior - inconsistencia na extracao de tools/recon_interior_npcs.py, nao um pet novo.
    pet_range_but_untagged = [u for u in uncovered if u["id"] >= 900000 and "pet" not in u["reasons"]]

    return {
        "coverage_basis": "scene_key_and_avatar_id_manifest_only",
        "total_avatars": total_avatars,
        "covered": total_avatars - len(uncovered),
        "uncovered": uncovered,
        "unresolved_unknown_reason": unresolved,
        "pet_id_range_but_not_tagged_as_pet": pet_range_but_untagged,
        "source_keys_outside_catalog": source_keys_outside_catalog,
        "catalog_keys_without_npc_manifest": catalog_keys_without_npc_manifest,
        "catalog_keys_without_source_data": catalog_keys_without_source_data,
    }


def main(argv=None) -> int:
    all_interiors = json.loads(INTERIOR_NPCS.read_text())
    covered_ids = load_covered_ids()
    report = classify(all_interiors, covered_ids)
    reason_counts = Counter(r for u in report["uncovered"] for r in u["reasons"])
    print(f"{report['total_avatars']} registros de avatar em interiores catalogados, "
          f"{report['covered']} com entrada no manifesto de look, "
          f"{len(report['uncovered'])} sem entrada ({dict(reason_counts)}); "
          f"sem manifesto: {report['catalog_keys_without_npc_manifest']}; "
          f"sem fonte: {report['catalog_keys_without_source_data']}; "
          f"fora do catálogo: {report['source_keys_outside_catalog']}")
    (ROOT / "out/recon/npc_look_coverage_gaps.json").write_text(
        json.dumps(report, indent=1, ensure_ascii=False) + "\n"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
