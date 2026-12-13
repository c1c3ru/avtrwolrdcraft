#!/usr/bin/env python3
"""Reconcilia, com evidencia ja commitada (nao palpite), quais dos 389 avatares de cena dos 57
interiores do catalogo NAO ganharam look renderizado - bullet de aceite da #203 "conferir... crianças,
pets, veiculos e persistencia entre cenas" (a parte de dados; persistencia entre cenas e Unity/device,
fora deste script).

tools/build_npc_looks.py so promove avatares com SpineType==1 (Character) pra
Resources/Interiors/<chave>/<chave>_npcs.json; os demais ficam de fora silenciosamente (comentario
"bebes/pets depois", sem registro de QUAIS ids nem POR QUE). Esse script nao reexecuta
build_npc_looks.py (exige out/assets/TextAsset/*.txt com AvatarSpineDatas, ausente neste checkout -
mesma classe de dado faltante ja documentada em docs/BACKLOG_ISSUES.md pra #189/#199); so cruza dois
dados ja commitados:

1. out/recon/interior_npcs.json - avatares/pets/scriptSpawns/backgroundCharacters por interior
   (tools/recon_interior_npcs.py).
2. Resources/Interiors/<chave>/<chave>_npcs.json - quem de fato ganhou look (saida de
   build_npc_looks.py).

A chave "office_build_t1s3_1" existe em interior_npcs.json mas NÃO tem pasta em Resources/Interiors
(so "office_build_t1s3" existe) - uma variante de cena extraida mas nunca ligada ao
InteriorCatalog.cs; fica fora da reconciliacao principal, listada à parte (pode ser uma cena extra
do dominio da #106, nao da #203 - nao decidido aqui).

uso: python3 tools/classify_npc_look_coverage.py
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INTERIOR_NPCS = ROOT / "out/recon/interior_npcs.json"
INTERIORS_DIR = ROOT / "client/AvatarWorldClient/Assets/Resources/Interiors"


def load_covered_ids() -> set[int]:
    covered = set()
    for path in INTERIORS_DIR.glob("*/*_npcs.json"):
        for n in json.loads(path.read_text())["npcs"]:
            covered.add(n["id"])
    return covered


def classify(all_interiors: dict, covered_ids: set[int], catalog_keys: set[str] | None = None) -> dict:
    if catalog_keys is None:
        catalog_keys = {p.parent.name for p in INTERIORS_DIR.glob("*/*_npcs.json")}
    orphan_keys = sorted(set(all_interiors) - catalog_keys)
    interiors = {k: v for k, v in all_interiors.items() if k in catalog_keys}

    total_avatars = 0
    uncovered = []
    for key, v in sorted(interiors.items()):
        pet_ids = {p["id"] for p in v.get("pets", [])}
        script_ids = {s["avatarId"] for s in v.get("scriptSpawns", [])}
        bg_ids = set(v.get("backgroundCharacters", []))
        for a in v["avatars"]:
            total_avatars += 1
            if a["id"] in covered_ids:
                continue
            reasons = [r for r, ids in (("pet", pet_ids), ("scriptSpawn", script_ids),
                                         ("backgroundCharacter", bg_ids)) if a["id"] in ids]
            uncovered.append({"key": key, "id": a["id"], "reasons": reasons or ["unknown"]})

    # Achado: ids fora de 9xxxxx (convencao de pet usada em docs/RECON_INTERIOR_NPCS.md) que ficaram
    # sem look E sem nenhuma razao conhecida - nao resolvidos por nenhuma das tres listas, nem pela
    # propria convencao de faixa de id que a doc usa pra identificar pets.
    unresolved = [u for u in uncovered if u["reasons"] == ["unknown"]]
    # Achado: id na faixa 9xxxxx (convencao de pet) mas AUSENTE da lista "pets" do seu proprio
    # interior - inconsistencia na extracao de tools/recon_interior_npcs.py, nao um pet novo.
    pet_range_but_untagged = [u for u in uncovered if u["id"] >= 900000 and "pet" not in u["reasons"]]

    return {
        "total_avatars": total_avatars,
        "covered": total_avatars - len(uncovered),
        "uncovered": uncovered,
        "unresolved_unknown_reason": unresolved,
        "pet_id_range_but_not_tagged_as_pet": pet_range_but_untagged,
        "orphan_interior_npc_keys_without_catalog_folder": orphan_keys,
    }


def main(argv=None) -> int:
    all_interiors = json.loads(INTERIOR_NPCS.read_text())
    covered_ids = load_covered_ids()
    report = classify(all_interiors, covered_ids)
    reason_counts = Counter(r for u in report["uncovered"] for r in u["reasons"])
    print(f"{report['total_avatars']} avatares em interiores catalogados, {report['covered']} com "
          f"look renderizado, {len(report['uncovered'])} sem look ({dict(reason_counts)}); "
          f"{len(report['unresolved_unknown_reason'])} sem nenhuma razao conhecida; "
          f"{len(report['pet_id_range_but_not_tagged_as_pet'])} na faixa de id de pet (9xxxxx) mas "
          f"ausente da lista de pets do proprio interior - inconsistencia de extracao; "
          f"{len(report['orphan_interior_npc_keys_without_catalog_folder'])} chave(s) de "
          f"interior_npcs.json sem pasta no catalogo: "
          f"{report['orphan_interior_npc_keys_without_catalog_folder']}")
    (ROOT / "out/recon/npc_look_coverage_gaps.json").write_text(
        json.dumps(report, indent=1, ensure_ascii=False) + "\n"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
