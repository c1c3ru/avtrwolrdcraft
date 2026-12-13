#!/usr/bin/env python3
"""Classifica, com evidencia do proprio catalogo ja commitado (nao palpite), os 974 handlers de
animacao contextual (CA) do Resources/ContextualAnimations/ca-catalog.json nos quatro eixos que a
#197 pede para "verificar separadamente": "interacao com objetos, elegibilidade, transicoes e
variantes".

docs/CONTEXTUAL_PREVIEW_PILOT.md ja lista essas quatro coisas como NAO reproduzidas pelo piloto
("amarracao de objetos, elegibilidade por alvo, pre-animacoes, idle alternativo... repeticoes ou
trilhas multiplas"); client/.../ContextualAnimationRules.cs ja modela elegibilidade por SpineKind
(ValidateStart/HasCAPrefix) e o enum CAPlayType (transicoes), mas nenhum dos dois foi cruzado
contra contagens reais do catalogo. Este script fecha essa lacuna de documentacao - sem mudar
ContextualAnimationRules.cs nem o piloto de preview, so lendo o catalogo:

- Objetos: `boneName` nao vazio = a animacao prende algo a um osso do avatar (ex. "Hold_Point_L",
  "Cart", "Trolley", "Kite_Holder" - objetos do mundo, nao so maos vazias).
- Elegibilidade: `spineType` por handler - cruzado contra
  ContextualAnimationRules.SpineKind (Character=1/Baby=2/Cat=3/Dog=4/Toddler=13/Horse=14, os unicos
  com esqueleto extraido) vs os demais (5/8/11/15/16), que a propria classe ja documenta como "configs
  de CA mas esqueleto nao extraido" - e vs spineType=0 (EmptyCAData/EmptyCADataLeftHand, placeholder
  sem elegibilidade real).
- Transicoes: configs com `preAnimation`/`alternateIdleAnimation`/`keepCurrentAnimation`/
  `isDisableOtherAnimations` preenchidos - o CAPlayType.PlayingPreAnimation/PlayingAlternateIdle do
  enum ja existe no client, mas sem nenhuma contagem real de quantos configs os usam.
- Variantes: handlers com mais de um `config` (varias animacoes nomeadas pra mesma interacao
  logica, ex. Put_On_Hat vs Throw_On_Hat).

uso: python3 tools/classify_contextual_animation_catalog.py
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "client/AvatarWorldClient/Assets/Resources/ContextualAnimations/ca-catalog.json"

# PWC.AvatarSpine.SpineType com esqueleto real extraido (ContextualAnimationRules.SpineKind).
KNOWN_SPINE_TYPES = {1: "Character", 2: "Baby", 3: "Cat", 4: "Dog", 13: "Toddler", 14: "Horse"}
EMPTY_PLACEHOLDER_SPINE_TYPE = 0


def classify(handlers: list[dict]) -> dict:
    object_binding = [h["name"] for h in handlers if h["boneName"].strip()]
    bone_names = sorted({h["boneName"] for h in handlers if h["boneName"].strip()})

    spine_counts = Counter(h["spineType"] for h in handlers)
    eligibility = {
        "known_skeleton": {KNOWN_SPINE_TYPES[t]: c for t, c in spine_counts.items() if t in KNOWN_SPINE_TYPES},
        "unextracted_skeleton": {str(t): c for t, c in spine_counts.items()
                                  if t not in KNOWN_SPINE_TYPES and t != EMPTY_PLACEHOLDER_SPINE_TYPE},
        "empty_placeholder": spine_counts.get(EMPTY_PLACEHOLDER_SPINE_TYPE, 0),
    }

    variants = [h["name"] for h in handlers if len(h["configs"]) > 1]

    transitions = {"preAnimation": [], "alternateIdleAnimation": [], "keepCurrentAnimation": [],
                    "isDisableOtherAnimations": []}
    for h in handlers:
        for c in h["configs"]:
            label = f"{h['name']}/{c['name']}"
            if c["preAnimation"]:
                transitions["preAnimation"].append((label, c["preAnimation"]))
            if c["alternateIdleAnimation"]:
                transitions["alternateIdleAnimation"].append((label, c["alternateIdleAnimation"]))
            if c["keepCurrentAnimation"]:
                transitions["keepCurrentAnimation"].append(label)
            if c["isDisableOtherAnimations"]:
                transitions["isDisableOtherAnimations"].append(label)

    return {
        "total_handlers": len(handlers),
        "total_configs": sum(len(h["configs"]) for h in handlers),
        "object_interaction": {
            "handlers_with_bone_binding": len(object_binding),
            "bone_names": bone_names,
        },
        "eligibility": eligibility,
        "transitions": {k: sorted(v) for k, v in transitions.items()},
        "variants": {
            "handlers_with_multiple_configs": len(variants),
        },
    }


def main(argv=None) -> int:
    handlers = json.loads(CATALOG.read_text())["handlers"]
    report = classify(handlers)
    print(f"{report['total_handlers']} handlers CA, {report['total_configs']} configs - "
          f"objetos: {report['object_interaction']['handlers_with_bone_binding']} com osso "
          f"preso ({len(report['object_interaction']['bone_names'])} ossos distintos); "
          f"elegibilidade: {report['eligibility']['known_skeleton']} com esqueleto extraido, "
          f"{report['eligibility']['unextracted_skeleton']} sem esqueleto extraido, "
          f"{report['eligibility']['empty_placeholder']} placeholder vazio; "
          f"transicoes: pre={len(report['transitions']['preAnimation'])} "
          f"altIdle={len(report['transitions']['alternateIdleAnimation'])} "
          f"keep={len(report['transitions']['keepCurrentAnimation'])} "
          f"disableOthers={len(report['transitions']['isDisableOtherAnimations'])}; "
          f"variantes: {report['variants']['handlers_with_multiple_configs']} handlers com mais "
          f"de uma config")
    (ROOT / "out/recon/contextual_animation_catalog_axes.json").write_text(
        json.dumps(report, indent=1, ensure_ascii=False) + "\n"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
