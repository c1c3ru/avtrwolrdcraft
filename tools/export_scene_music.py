#!/usr/bin/env python3
"""Gera, por interior, a trilha de música de fundo real, quando o nome do prédio bate (sem
ambiguidade) com uma trilha catalogada em PazuCore.AudioClipPaths (categoria "Music/"); ver
tools/scene_music_match.py pro porquê de não usar GameExtraSettings.backgroundMusics (confirmado
vazio nesta build, LOOP_STATE.md 2026-12-02).

Saída: Resources/Interiors/<chave>/<chave>_music.json = {"track": "<nome>"} quando resolvido, ou
{"track": null} quando não há match único - nunca um palpite.

uso: python3 tools/export_scene_music.py <chave> <NomeDoPredioComoNoCatalogo>
"""
from __future__ import annotations

import argparse
import gzip
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scene_music_match as smm  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
AUDIO_CLIP_PATHS = ROOT / "out/mb/PazuCore.AudioClipPaths.jsonl.gz"


def load_music_names() -> list[str]:
    rows = [json.loads(line) for line in gzip.open(AUDIO_CLIP_PATHS, "rt")]
    paths = rows[0]["paths"]
    return [p["name"] for p in paths if p["path"].split("/")[1] == "Music"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("key")
    ap.add_argument("building_name")
    a = ap.parse_args(argv)

    music_index = smm.build_music_index(load_music_names())
    track = smm.match_music(a.building_name, music_index)

    out_path = ROOT / f"client/AvatarWorldClient/Assets/Resources/Interiors/{a.key}/{a.key}_music.json"
    out_path.write_text(json.dumps({"track": track}))
    print(f"{a.key}: {'OK ' + track if track else 'sem match'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
