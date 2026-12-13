#!/usr/bin/env python3
"""Registra, dos 58 interiores do InteriorCatalog.cs, quais ainda nao tem proveniencia (fonte com
evidencia) pra sua trilha de fundo - bullet de aceite da #189 "Registrar fontes ainda sem
proveniencia".

`tools/export_scene_music.py` ja gerou e commitou, por interior, Resources/Interiors/<chave>/
<chave>_music.json (`source`: "level_speaker"|"level_speaker_cycle"|"building_name"|null). Esse
script nao refaz a extracao (exige out/scene-extract/<levelN>_world.json, ausente neste checkout
pra todo levelN - ver docs/BACKLOG_ISSUES.md, "Dados ausentes"); so consolida o que ja foi
commitado, com uma checagem extra: pra cada interior com `source: null`, confirma que a lista
`speakers` (vinda de scene_music_controls.build_controls, varredura independente de QUALQUER
componente de audio na cena, nao so os de musica) tambem esta vazia - ou seja, a ausencia de
trilha nao e so "nosso heuristico nao achou", e "nao ha nenhum componente de audio na cena".
Quando isso nao bate (speakers nao vazio mas source null), marca como achado novo a investigar,
nao presume.

uso: python3 tools/report_scene_music_provenance.py
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INTERIORS = ROOT / "client/AvatarWorldClient/Assets/Resources/Interiors"


def load_all() -> dict[str, dict]:
    results = {}
    for path in sorted(INTERIORS.glob("*/*_music.json")):
        key = path.parent.name
        results[key] = json.loads(path.read_text())
    if not results:
        raise FileNotFoundError(f"nenhum *_music.json encontrado em {INTERIORS}")
    return results


def build(results: dict[str, dict]) -> dict:
    by_source = Counter(r["source"] for r in results.values())
    without_provenance = []
    for key, r in sorted(results.items()):
        if r["source"] is not None:
            continue
        speakers_empty = not r.get("speakers")
        without_provenance.append({
            "key": key,
            "level": r["level"],
            "reason": r.get("reason"),
            "corroborated_no_audio_component": speakers_empty,
        })
    return {
        "total_interiors": len(results),
        "by_source": {str(k): v for k, v in by_source.items()},
        "without_provenance": without_provenance,
    }


def main(argv=None) -> int:
    report = build(load_all())
    uncorroborated = [r for r in report["without_provenance"] if not r["corroborated_no_audio_component"]]
    print(f"{report['total_interiors']} interiores, fontes: {report['by_source']}; "
          f"{len(report['without_provenance'])} sem proveniencia de trilha, dos quais "
          f"{len(report['without_provenance']) - len(uncorroborated)} corroborados (zero componente "
          f"de audio na cena) e {len(uncorroborated)} a investigar (tem componente de audio mas sem "
          f"trilha de musica resolvida)")
    (ROOT / "out/recon/scene_music_provenance.json").write_text(
        json.dumps(report, indent=1, ensure_ascii=False) + "\n"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
