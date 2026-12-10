#!/usr/bin/env python3
"""Gera, por interior, a trilha de musica de fundo real.

Fonte principal (desde 2026-12-04): a caixa de som da propria cena (`LevelToggleableAudio` e
familia, `_soundName`), lida dos dumps reais out/mb/ - ver tools/scene_speaker_music.py pra
evidencia (enderecos da desmontagem). Fallback: casamento por nome do predio com uma trilha da
categoria "Music/" (tools/scene_music_match.py), so quando a cena nao tem caixa com trilha de musica.
GameExtraSettings.backgroundMusics esta vazio nesta build (LOOP_STATE.md 2026-12-02).

Saida: Resources/Interiors/<chave>/<chave>_music.json =
  {"track": "<nome>"|null, "source": "level_speaker"|"level_speaker_cycle"|"building_name"|null,
   "level": "levelN", "autoplay": true|false|null, ...}
`autoplay` = a trilha toca sozinha ao entrar (caixa com `_isOn` = 1); false = so quando o jogador
liga a caixa. Sem prova = `track: null`, nunca um palpite.

uso: python3 tools/export_scene_music.py            (os 58 do InteriorCatalog.cs)
"""
from __future__ import annotations

import argparse
import gzip
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scene_music_match as smm  # noqa: E402
import scene_speaker_music as ssm  # noqa: E402
from scene_music_controls import build_controls

ROOT = Path(__file__).resolve().parent.parent
MB_DIR = ROOT / "out/mb"
AUDIO_CLIP_PATHS = MB_DIR / "PazuCore.AudioClipPaths.jsonl.gz"
CATALOG = ROOT / "client/AvatarWorldClient/Assets/Scripts/Core/World/InteriorCatalog.cs"
DEST = ROOT / "client/AvatarWorldClient/Assets/Resources/Interiors"
SCENES = ROOT / "out/scene-extract"


def load_music_names() -> list[str]:
    rows = [json.loads(line) for line in gzip.open(AUDIO_CLIP_PATHS, "rt")]
    paths = rows[0]["paths"]
    return [p["name"] for p in paths if p["path"].split("/")[1] == "Music"]


def build_all(catalog_text: str, mb_dir: Path = MB_DIR) -> dict[str, dict]:
    names = load_music_names()
    music_index = smm.build_music_index(names)
    speakers = ssm.load_speakers(mb_dir)
    rows = ssm.parse_catalog(catalog_text)
    if not rows:
        raise ValueError("InteriorCatalog.cs sem linhas '<chave> // <predio> -> levelN'")
    results = {}
    for key, building, level in rows:
        result = ssm.resolve(level, building, speakers, set(names),
                             name_match=lambda b: smm.match_music(b, music_index))
        world = json.loads((SCENES / f'{level}_world.json').read_text())
        interior = json.loads((DEST / key / f'{key}.json').read_text())
        result['speakers'] = build_controls(speakers.get(level, []), set(names),
                                            world['renderers'], interior['renderers'])
        results[key] = result
    return results


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.parse_args(argv)
    results = build_all(CATALOG.read_text())
    for key, r in sorted(results.items()):
        (DEST / key / f"{key}_music.json").write_text(json.dumps(r, ensure_ascii=False))
        print(f"{key}: {r['source'] or '-'} {r['track'] or r.get('tracks') or r.get('candidates') or ''}")
    print(dict(Counter(r["source"] for r in results.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
