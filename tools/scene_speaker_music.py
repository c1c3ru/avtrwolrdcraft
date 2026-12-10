#!/usr/bin/env python3
"""Fonte REAL da musica de fundo de cada cena (level): a caixa de som da propria cena.

Achado (LOOP_STATE.md 2026-12-04, D5 musica por cena): nenhuma tabela cena->musica e usada nos
interiores (GameExtraSettings.backgroundMusics esta vazio; PazuCore.BackgroundMusic so tem o
componente, sem dicionario serializado). Quem toca a trilha de um interior e um componente da
propria cena da familia `PWC.Level.LevelToggleableAudio` (caixa de som/radio/TV), com o nome da
trilha serializado em `_soundName`:

- `LevelToggleableAudio.OnLevelPostInit` (0x22be448): se nao ha dado persistido (`_hasPersistentData`
  @0x8c == 0) chama `SyncSound` (0x22b7cb0), que retorna se `_soundName` (@0x48) for vazio, e se
  `_isOn` (@0x28) for verdadeiro chama `PlaySound(_soundName)` (virtual); senao `GameSoundPlayer.Stop`.
  Ou seja: a trilha toca SOZINHA ao entrar so quando `_isOn == 1`; com `_isOn == 0` e a trilha que
  a caixa toca quando o jogador liga.
- Subclasses `LevelToggleableAudioItemHandler` (item) usam o mesmo `SyncSound`.
- `LevelToggleableMultipleAudio`: `_soundName` vem vazio, a lista fica em `_soundNames`;
  `ToggleState` (0x22bfcf0) avanca `_currentIndex` e copia `_soundNames[i]` pra `_soundName` antes de
  `SyncSound`. Nada toca ao entrar (nome vazio) e a caixa cicla entre as trilhas: nao ha UMA trilha.
- `Game.Level.LevelSimpleToggleableAudioStationaryItem`: so `ToggleSound` (via clique) toca;
  `SetPersistentData` (0x1ef69a4) restaura so sprite/particula. Nunca toca sozinho ao entrar.

"E musica?" usa a regra do proprio jogo: `PWCUtils.IsSoundNameMusic` (0x2084c74..) pega o caminho
via `SoundManager.TryGetPathForClipName` e testa o prefixo literal "Sound/Music/". Aqui: categoria
`Music` em `PazuCore.AudioClipPaths`. Isso descarta TV/efeito (`Girls_Room_Dance_Carpet_Loop`,
`Yoga_Studio_Loop`, `Cabin_Loop` sao `Sound/SFX/`).

Descartados de proposito (nao sao trilha da cena): `Game.Level.LevelPlaySound` (efeito de clima -
`Cold_Loop`/`Rain_Loop`/`Main_Theme_Snow_Loop`, so toca via `Play()` externo, sem ciclo de vida
proprio) e itens de clique (`LevelSimpleSoundOnClickItem`).
"""
from __future__ import annotations

import gzip
import json
import re
from collections import defaultdict
from pathlib import Path

# componentes de cena que seguram a trilha da cena -> se tocam sozinhos ao entrar quando _isOn == 1
SPEAKER_CLASSES = {
    "PWC.Level.LevelToggleableAudio": True,
    "PWC.Level.LevelToggleableAudioItemHandler": True,
    "PWC.Level.LevelToggleableMultipleAudio": True,  # mas _soundName vazio => nada toca ao entrar
    "PWC.Level.LevelMultiToggleableAudio": True,
    "Game.Level.LevelSimpleToggleableAudioStationaryItem": False,  # so por clique
}
_LIST_FIELDS = ("_soundNames", "_soundsNames")

_CATALOG_LINE = re.compile(r'\{\s*\d+\s*,\s*"([^"]+)"\s*\}\s*,\s*//\s*(.+?)\s*->\s*(level\d+)')


def parse_catalog(text: str) -> list[tuple[str, str, str]]:
    """(chave, nome do predio, levelN) das linhas de InteriorCatalog.cs geradas por
    export_all_interiors.py (`{ <defaultLevel>, "<chave>" }, // <predio> -> <levelN>`)."""
    return [(m.group(1), m.group(2), m.group(3)) for m in _CATALOG_LINE.finditer(text)]


def load_speakers(mb_dir: Path) -> dict[str, list[dict]]:
    """levelN -> caixas de som da cena, lidas dos dumps reais out/mb/<classe>.jsonl.gz. Dump ausente
    e erro (FileNotFoundError), nao lista vazia."""
    by_level: dict[str, list[dict]] = defaultdict(list)
    for cls, autoplays in SPEAKER_CLASSES.items():
        for line in gzip.open(mb_dir / f"{cls}.jsonl.gz", "rt"):
            row = json.loads(line)
            names = next((row[f] for f in _LIST_FIELDS if row.get(f)), None)
            by_level[row["_file"]].append({
                "component": cls.rsplit(".", 1)[1],
                "soundName": row.get("_soundName", ""),
                "soundNames": list(names) if names else [],
                "isOn": bool(row.get("_isOn")),
                "selfStarts": autoplays,
                "path_id": row["_path_id"],
                "gameObject": row["m_GameObject"]["m_PathID"],
                "enabled": bool(row.get("m_Enabled", 1)),
                "loop": bool(row.get("_isLoop", 1)),
            })
    return dict(by_level)


def resolve(level: str, building: str, speakers: dict[str, list[dict]], music_names: set[str],
            name_match=None) -> dict:
    """Trilha da cena. Ordem: caixa de som da cena (prova direta) > nome do predio (match antigo,
    so quando a cena nao tem caixa com trilha de musica) > null. Nunca escolhe entre trilhas
    diferentes."""
    out = {"track": None, "source": None, "level": level, "autoplay": None}
    single, cycles = [], []
    for s in speakers.get(level, []):
        if s["soundName"] in music_names:
            single.append(s)
        elif not s["soundName"]:
            tr = [n for n in s["soundNames"] if n in music_names]
            if tr:
                cycles.append((s, tr))
    tracks = sorted({s["soundName"] for s in single})
    if len(tracks) == 1:
        out.update(track=tracks[0], source="level_speaker",
                   autoplay=any(s["selfStarts"] and s["isOn"] for s in single),
                   components=sorted({s["component"] for s in single}))
        return out
    if len(tracks) > 1:
        out.update(source=None, candidates=tracks, reason="caixas de som com trilhas diferentes na mesma cena")
        return out
    if cycles:
        allt = sorted({t for _, tr in cycles for t in tr})
        out.update(source="level_speaker_cycle", tracks=allt, autoplay=False,
                   components=sorted({s["component"] for s, _ in cycles}),
                   reason="caixa cicla entre as trilhas a cada toque; _soundName vazio, nada toca ao entrar")
        return out
    if name_match:
        t = name_match(building)
        if t:
            out.update(track=t, source="building_name")
            return out
    out["reason"] = "cena sem caixa de som com trilha da categoria Music"
    return out
