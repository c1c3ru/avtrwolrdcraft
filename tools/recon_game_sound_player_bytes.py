#!/usr/bin/env python3
"""Contrato de `PWC.GameSoundPlayer` (volume, loop, distância, mute) lido dos BYTES de libil2cpp.so (1.230).

Issue #103, item 2 ("Definir contrato de GameSoundPlayer por nome: volume, loop, distância e mute").
Sem Ghidra (OOM nesta máquina): capstone só nos ~15 métodos da classe + PWCUtils.SyncMuteStateForSound.

Método: cada corpo é desmontado até o primeiro `ret`/desvio final e normalizado em texto:
  - `bl/b #alvo` vira `bl <Tipo.Metodo>` (alvo resolvido por metadata_methods.jsonl; stub de PLT vira
    `bl <plt:símbolo>` pela relocação JUMP_SLOT + .dynsym);
  - `ldr sN, [xM, #off]` com xM carregado por `adrp` no mesmo corpo vira `ldr sN, =f32(<valor>)`
    (constante lida do .rodata).
Depois, uma lista ORDENADA de expressões regulares por método precisa casar como subsequência; os
grupos nomeados são os valores do contrato. Qualquer forma diferente = `Refused` (nada é inferido).

uso:
  tools/venv/bin/python3 tools/recon_game_sound_player_bytes.py [--data <dir com libil2cpp.so e
      metadata_methods.jsonl>] [--out out/recon/game_sound_player/contract.json]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import recon_il2cpp as r  # noqa: E402

DEFAULT_DATA = ROOT / "out" / "recon" / "il2cpp"
DEFAULT_OUT = ROOT / "out" / "recon" / "game_sound_player" / "contract.json"
CAP = 0x400
GSP = "PWC.GameSoundPlayer"
IL2CPP_VTABLE_BASE = 0x138  # Il2CppClass.vtable (v31): klass+0x138, 16 bytes por slot (methodPtr, method)

# Campos de instância (cpp2il, out/cpp2il/DiffableCs/Assembly-CSharp/PWC/GameSoundPlayer.cs)
FIELDS = {0x20: "_ignoreDistance", 0x21: "_ignorePD", 0x24: "_distanceFactor", 0x28: "_audioSource",
          0x30: "_screenWidth", 0x34: "_screenExtent", 0x38: "_isPlaying", 0x39: "_isLoop",
          0x3A: "_isMuted", 0x3C: "_baseVolume"}
F = r"(?P<{}>-?[0-9.e+-]+)"


class Refused(ValueError):
    """O corpo do método não tem a forma provada; nada é inferido."""


class Binary:
    def __init__(self, elf_bytes, rows):
        from capstone import Cs, CS_ARCH_ARM64, CS_MODE_ARM
        self.elf = r.Elf(elf_bytes)
        self.sha256 = hashlib.sha256(elf_bytes).hexdigest()
        self.by_va: dict[int, str] = {}
        self.by_name: dict[str, int] = {}
        for d in rows:
            if not d.get("vaddr"):
                continue
            name = f"{d['declaring_type']}.{d['name']}"
            va = int(d["vaddr"], 16)
            self.by_va.setdefault(va, name)
            self.by_name.setdefault(name, va)
        self.cs = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
        self.plt = self._plt_symbols()

    @classmethod
    def load(cls, data: Path = DEFAULT_DATA, mutable=False):
        elf = (data / "libil2cpp.so").read_bytes()
        rows = []
        with (data / "metadata_methods.jsonl").open() as fh:
            for line in fh:
                if '"vaddr"' in line:
                    d = json.loads(line)
                    rows.append({k: d.get(k) for k in ("declaring_type", "name", "vaddr")})
        return cls(bytearray(elf) if mutable else elf, rows)

    def _plt_symbols(self) -> dict[int, str]:
        """GOT de JUMP_SLOT (.rela.plt) -> nome do símbolo (.dynsym/.dynstr)."""
        secs = {s["name"]: s for s in self.elf.sections}
        dynsym, dynstr, rela = secs.get(".dynsym"), secs.get(".dynstr"), secs.get(".rela.plt")
        if not (dynsym and dynstr and rela):
            return {}
        d = self.elf.data
        out = {}
        for off in range(rela["file_offset"], rela["file_offset"] + rela["bytes"], 24):
            addr, info, _ = struct.unpack_from("<QQq", d, off)
            if info & 0xFFFFFFFF != 1026:  # R_AARCH64_JUMP_SLOT
                continue
            st_name = struct.unpack_from("<I", d, dynsym["file_offset"] + (info >> 32) * 24)[0]
            s = dynstr["file_offset"] + st_name
            out[addr] = bytes(d[s:d.index(b"\0", s)]).decode()
        return out

    def plt_target(self, va: int) -> str | None:
        """Stub `adrp x16, P; ldr x17, [x16, #o]; add x16, x16, #o; br x17` -> símbolo do GOT P+o."""
        ins = list(self.cs.disasm(self.code(va, 16), va))
        if len(ins) != 4 or [i.mnemonic for i in ins] != ["adrp", "ldr", "add", "br"]:
            return None
        page = int(ins[0].op_str.split("#")[1], 16)
        m = re.fullmatch(r"x17, \[x16, #(0x[0-9a-f]+)\]", ins[1].op_str)
        return self.plt.get(page + int(m.group(1), 16)) if m else None

    def code(self, va, n):
        off = self.elf.offset(va, n)
        return bytes(self.elf.data[off:off + n])

    def f32(self, va) -> float:
        return struct.unpack_from("<f", self.elf.data, self.elf.offset(va, 4))[0]

    def method(self, name: str) -> int:
        if name not in self.by_name:
            raise Refused(f"{name} ausente da tabela de métodos")
        return self.by_name[name]

    def extent(self, va: int, cap: int = CAP) -> int:
        """Até o início do próximo método conhecido (corpos il2cpp são contíguos), limitado a `cap`."""
        if not hasattr(self, "_sorted"):
            self._sorted = sorted(self.by_va)
        import bisect
        i = bisect.bisect_right(self._sorted, va)
        nxt = self._sorted[i] if i < len(self._sorted) else va + cap
        return min(nxt - va, cap)

    def normalized(self, va: int, cap: int = CAP) -> list[str]:
        """Corpo inteiro (linear, até o próximo método), em texto normalizado."""
        pages: dict[str, int] = {}
        lines = []
        for ins in self.cs.disasm(self.code(va, self.extent(va, cap)), va):
            mn, ops = ins.mnemonic, ins.op_str
            text = f"{mn} {ops}".strip()
            if mn == "adrp":
                reg, imm = ops.split(", #")
                pages[reg] = int(imm, 16)
            elif mn in ("bl", "b") and ops.startswith("#"):
                tgt = int(ops[1:], 16)
                name = self.by_va.get(tgt)
                if name is None and not (va <= tgt < va + cap):
                    sym = self.plt_target(tgt)
                    name = f"plt:{sym}" if sym else None
                if name is not None:
                    text = f"{mn} <{name}>"
            else:
                m = re.fullmatch(r"([sx]\d+), \[(x\d+), #(0x[0-9a-f]+)\]", ops)
                if mn == "ldr" and m and m.group(2) in pages:
                    addr = pages[m.group(2)] + int(m.group(3), 16)
                    if m.group(1).startswith("s"):
                        text = f"ldr {m.group(1)}, =f32({self.f32(addr)!r})"
                    else:
                        text = f"ldr {m.group(1)}, =got({addr:#x})"
                        pages.pop(m.group(1), None)
            lines.append(text)
        return lines


def match_shape(lines: list[str], patterns: list[str], where: str) -> dict:
    """Cada padrão precisa casar (fullmatch) uma linha posterior à anterior; devolve os grupos."""
    got, i = {}, 0
    for pat in patterns:
        rx = re.compile(pat)
        while i < len(lines) and not rx.fullmatch(lines[i]):
            i += 1
        if i == len(lines):
            raise Refused(f"{where}: forma não reconhecida, falta `{pat}`")
        got.update(rx.fullmatch(lines[i]).groupdict())
        i += 1
    return got


def vslot(off_hex: str) -> int:
    off = int(off_hex, 16)
    if off < IL2CPP_VTABLE_BASE or (off - IL2CPP_VTABLE_BASE) % 16:
        raise Refused(f"offset de vtable inesperado {off_hex}")
    return (off - IL2CPP_VTABLE_BASE) // 16


AS = "UnityEngine.AudioSource"

SHAPES = {
    # x0=this, s0/s1 = posição da câmera (x, y), s2/s3 = posição do som (x, y). Só o eixo X entra.
    "GetVolumeFactorForDistance": [
        r"fsub s1, s0, s2",
        r"fcmp s1, #0\.0",
        r"ldr s1, =f32\(" + F.format("min_distance") + r"\)",
        r"fabd s0, s0, s2",
        r"ldr s2, \[x0, #0x24\]",                                 # _distanceFactor
        r"ldr s3, \[x0, #0x34\]",                                 # _screenExtent
        r"ldr s4, =f32\(" + F.format("falloff_scale") + r"\)",
        r"fcsel s0, s1, s0, eq",
        r"fmul s0, s0, s2", r"fdiv s0, s0, s3", r"fmul s0, s0, s4",
        r"fmov s1, #" + F.format("exponent"),
        r"bl <plt:(?P<pow_fn>powf)>",
        r"fmov s1, #1\.0+", r"fsub s0, s1, s0", r"ret",
    ],
    "Awake": [
        r"bl <PazuCore\.Utils\.GetScreenAspectRatio>",
        r"ldr s1, =f32\(" + F.format("screen_width_per_aspect") + r"\)",
        r"fmov s2, #" + F.format("extent_ratio"),
        r"fmul s0, s0, s1", r"fmul s1, s0, s2",
        r"stp s0, s1, \[x19, #0x30\]",                            # _screenWidth, _screenExtent
        r"bl <PWC\.PersistentData\.PersistentDataManager\.add_OnDataLoadedAction>",
    ],
    "Start": [r"b <PWC\.CameraMovementClampper\.add_OnChangePositionAction>"],
    "OnGameCameraChangePosition": [r"b <PWC\.GameSoundPlayer\.SyncVolumeToCameraPosition>"],
    "SyncVolumeToCameraPosition": [
        r"bl <PWC\.GameSoundPlayer\.IsPlaying>",
        r"tbz w0, #0, #0x[0-9a-f]+",
        r"ldrb w8, \[x19, #0x20\]",                               # _ignoreDistance
        r"cbz w8, #0x[0-9a-f]+",
        r"bl <UnityEngine\.Component\.get_transform>",
        r"bl <UnityEngine\.Transform\.get_position>",
        r"ldp x9, x1, \[x8, #(?P<factor_vslot_off>0x[0-9a-f]+)\]", r"blr x9",
        r"ldr s1, \[x19, #0x3c\]",                                # _baseVolume
        r"fmov s2, #1\.0+", r"fmin s2, s0, s2", r"fcmp s0, #0\.0", r"fmov s0, wzr",
        r"fcsel s0, s2, s0, pl", r"fmul s0, s0, s1",
        rf"b <{AS}\.set_volume>",
    ],
    "SetVolume": [
        r"ldrb w8, \[x0, #0x20\]", r"str s0, \[x0, #0x3c\]", r"cbz w8, #0x[0-9a-f]+",
        rf"b <{AS}\.set_volume>",
    ],
    "SetDistanceFactor": [r"ldrb w8, \[x0, #0x20\]", r"str s0, \[x0, #0x24\]", r"cbz w8, #0x[0-9a-f]+", r"ret"],
    "Play": [
        r"bl <System\.String\.IsNullOrWhiteSpace>",
        r"bl <UnityEngine\.Debug\.LogError>",
        r"bl <PWC\.GameSoundPlayer\.EnsureAudioSource>",
        r"bl <PazuCore\.SoundManager\.GetAudioClip>",
        r"bl <UnityEngine\.Object\.op_Equality>",
        r"bl <PWC\.PWCUtils\.LogErrorWithInfo>",
        r"fmov s0, wzr",                                          # nome vazio / clip ausente -> 0
        r"fmov s0, #1\.0+", r"fmin s0, s8, s0", r"fcmp s8, #0\.0", r"fmov s1, wzr",
        r"fcsel s8, s0, s1, pl",                                  # volume = clamp01
        rf"bl <{AS}\.set_loop>", rf"bl <{AS}\.set_clip>",
        r"bl <PWC\.PWCUtils\.SyncMuteStateForSound>",
        rf"bl <{AS}\.Play>",
        r"bl <PWC\.GameSoundPlayer\.SetVolume>",
        r"strb w20, \[x19, #0x39\]",                              # _isLoop = loop
        r"strb w9, \[x19, #0x38\]",                               # _isPlaying = true
        r"ldp x9, x1, \[x8, #(?P<onplay_vslot_off>0x[0-9a-f]+)\]", r"blr x9",
        r"b <UnityEngine\.AudioClip\.get_length>",
    ],
    "Stop": [
        r"bl <PWC\.GameSoundPlayer\.IsPlaying>", rf"bl <{AS}\.Stop>",
        r"strb wzr, \[x19, #0x38\]",
        r"ldp x2, x1, \[x8, #(?P<onstop_vslot_off>0x[0-9a-f]+)\]", r"br x2",
    ],
    "IsPlaying": [r"bl <UnityEngine\.Object\.op_Equality>", r"mov w0, wzr", rf"b <{AS}\.get_isPlaying>"],
    "OnEnable": [
        r"bl <UnityEngine\.Object\.op_Inequality>", r"ldrb w8, \[x19, #0x38\]",
        rf"bl <{AS}\.get_isPlaying>", rf"bl <{AS}\.Play>",
        r"ldp x2, x1, \[x8, #(?P<resume_vslot_off>0x[0-9a-f]+)\]", r"br x2",
    ],
    "SetMute": [
        r"and w21, w1, #1", r"strb w21, \[x19, #0x3a\]",          # _isMuted
        r"bl <UnityEngine\.Object\.op_Equality>", r"ldrb w1, \[x19, #0x3a\]",
        rf"b <{AS}\.set_mute>",
    ],
    "SetPersistentData": [
        r"ldrb w8, \[x19, #0x21\]", r"cbnz w8, #0x[0-9a-f]+",      # _ignorePD -> não restaura
        r"ldrb w9, \[x8, #0x10\]", r"cbz w9, #0x[0-9a-f]+",       # PD.isPlayingLoop
        r"mov w2, #(?P<restore_loop>1)",
        r"bl <PWC\.GameSoundPlayer\.Play>",
        r"fcmp s0, #0\.0", r"b\.le #0x[0-9a-f]+",
        r"bl <PWC\.GameSoundPlayer\.SetPitch>",
    ],
    ".ctor": [r"mov w8, #(?P<default_distance_factor_bits>0x[0-9a-f]+)", r"str w8, \[x0, #0x24\]"],
}

MUTE_SHAPE = [
    r"ldr x20, =got\((?P<settings_slot>0x[0-9a-f]+)\)",
    r"ldrb w9, \[x8, #1\]", r"cbnz w9, #0x[0-9a-f]+",
    r"ldrb w8, \[x8\]", r"cbz w8, #0x[0-9a-f]+",                # nada mudo -> não mexe no mute
    r"bl <UnityEngine\.Object\.op_Equality>", r"b <UnityEngine\.Debug\.LogError>",
    rf"bl <{AS}\.get_clip>", r"bl <UnityEngine\.Object\.op_Equality>",
    r"bl <UnityEngine\.Object\.get_name>",
    r"bl <PWC\.PWCUtils\.IsSoundNameMusic>", r"tbz w0, #0, #0x[0-9a-f]+",
    r"ldrb w1, \[x8\]",                                         # música -> static byte 0
    r"ldrb w1, \[x8, #1\]",                                     # sfx    -> static byte 1
    rf"b <{AS}\.set_mute>",
]
SETTINGS_GETTER_SHAPE = [r"ldr x20, =got\((?P<settings_slot>0x[0-9a-f]+)\)", r"ldrb w0, \[x8(?:, #(?P<byte>0x[0-9a-f]+|\d+))?\]"]


def extract(b: Binary) -> dict:
    evidence, got = {}, {}
    for meth, shape in SHAPES.items():
        va = b.method(f"{GSP}.{meth}")
        got[meth] = match_shape(b.normalized(va), shape, f"{GSP}.{meth}@{va:#x}")
        evidence[meth] = hex(va)

    mute_va = b.method("PWC.PWCUtils.SyncMuteStateForSound")
    mute = match_shape(b.normalized(mute_va, 0x300), MUTE_SHAPE, f"SyncMuteStateForSound@{mute_va:#x}")
    evidence["PWCUtils.SyncMuteStateForSound"] = hex(mute_va)
    slot = mute["settings_slot"]
    owners = {}
    for prop, byte in (("IsMusicMute", 0), ("IsSFXMute", 1)):
        gva = b.method(f"PWC.AWGameSettings.get_{prop}")
        g = match_shape(b.normalized(gva, 0x60), SETTINGS_GETTER_SHAPE, f"AWGameSettings.get_{prop}@{gva:#x}")
        if g["settings_slot"] != slot:
            raise Refused(f"SyncMuteStateForSound não lê a classe de AWGameSettings.get_{prop}")
        if int(g["byte"] or "0", 0) != byte:
            raise Refused(f"AWGameSettings.get_{prop} lê byte {g['byte']}, esperado {byte}")
        owners[prop] = hex(gva)
        evidence[f"AWGameSettings.get_{prop}"] = hex(gva)

    vf = got["GetVolumeFactorForDistance"]
    aw = got["Awake"]
    slots = {k: vslot(v) for k, v in (("GetVolumeFactorForDistance", got["SyncVolumeToCameraPosition"]["factor_vslot_off"]),
                                      ("OnPlay(Play)", got["Play"]["onplay_vslot_off"]),
                                      ("OnPlay(OnEnable)", got["OnEnable"]["resume_vslot_off"]),
                                      ("OnStop", got["Stop"]["onstop_vslot_off"]))}
    # slots declarados no metadata: OnPlay=8, OnStop=9, GetVolumeFactorForDistance=10
    if slots != {"GetVolumeFactorForDistance": 10, "OnPlay(Play)": 8, "OnPlay(OnEnable)": 8, "OnStop": 9}:
        raise Refused(f"slots de vtable inesperados: {slots}")
    dflt = struct.unpack("<f", struct.pack("<I", int(got[".ctor"]["default_distance_factor_bits"], 16)))[0]

    return {
        "class": GSP,
        "source": {"elf_sha256": b.sha256, "method_vaddrs": evidence, "status": "sourced_from_bytes"},
        "fields": {v: hex(k) for k, v in FIELDS.items()},
        "defaults": {"_distanceFactor": dflt},
        "constants": {
            "min_distance": float(vf["min_distance"]),
            "falloff_scale": float(vf["falloff_scale"]),
            "exponent": float(vf["exponent"]),
            "pow_fn": vf["pow_fn"],
            "screen_width_per_aspect": float(aw["screen_width_per_aspect"]),
            "extent_ratio": float(aw["extent_ratio"]),
        },
        "volume": {
            "screen_extent": "Awake: _screenWidth = Utils.GetScreenAspectRatio() * screen_width_per_aspect; "
                             "_screenExtent = _screenWidth * extent_ratio",
            "distance_factor": "dx = |camera.x - source.x| (só eixo X; dx==0 vira min_distance); "
                               "factor = 1 - powf(dx * _distanceFactor / _screenExtent * falloff_scale, exponent)",
            "applied": "AudioSource.volume = clamp(factor, 0, 1) * _baseVolume, só se IsPlaying() e !_ignoreDistance",
            "ignore_distance": "SetVolume com _ignoreDistance: AudioSource.volume = volume direto (sem fator)",
            "set_volume": "SetVolume(v): _baseVolume = v; sem _ignoreDistance re-sincroniza pela posição da câmera",
            "camera_updates": "Start assina CameraMovementClampper.OnChangePositionAction -> "
                              "OnGameCameraChangePosition -> SyncVolumeToCameraPosition",
        },
        "play": {
            "signature": "float Play(string clipName, bool loop = false, float volume = 1)",
            "invalid_name": "IsNullOrWhiteSpace(clipName) -> Debug.LogError, retorna 0, não toca",
            "missing_clip": "SoundManager.GetAudioClip(clipName) nulo -> LogErrorWithInfo, retorna 0",
            "order": ["volume = clamp01(volume)", "AudioSource.loop = loop", "AudioSource.clip = clip",
                      "PWCUtils.SyncMuteStateForSound(AudioSource)", "AudioSource.Play()", "SetVolume(volume)",
                      "_isLoop = loop", "_isPlaying = true", "OnPlay() (virtual, slot 8; vazio na base)"],
            "returns": "AudioClip.length (segundos)",
        },
        "stop": "Stop: só se IsPlaying(); AudioSource.Stop(); _isPlaying = false; OnStop() (slot 9; vazio na base)",
        "is_playing": "IsPlaying: AudioSource nulo -> false; senão AudioSource.isPlaying",
        "resume_on_enable": "OnEnable: se AudioSource existe, _isPlaying e !AudioSource.isPlaying -> Play() + OnPlay()",
        "mute": {
            "per_instance": "SetMute(m): _isMuted = m; se AudioSource existe, AudioSource.mute = _isMuted",
            "global": "PWCUtils.SyncMuteStateForSound (chamado em todo Play): se nem música nem SFX estão "
                      "mudos, não toca no mute; senão AudioSource.mute = IsSoundNameMusic(clip.name) ? "
                      "AWGameSettings.IsMusicMute : AWGameSettings.IsSFXMute",
            "settings_class_getters": owners,
            "music_rule": "PWCUtils.IsSoundNameMusic: prefixo \"Sound/Music/\" (ver PLANO_PARIDADE seção 12)",
        },
        "persistence": "SetPersistentData: se !_ignorePD e PD.isPlayingLoop -> Play(PD.clipName, loop=true, "
                       "PD.volume); se PD.pitch > 0 -> SetPitch(PD.pitch)",
        "unknown": ["semântica fina de SoundManager.GetAudioClip (3º/4º argumentos) não decodificada",
                    "textos exatos das mensagens de erro (literais) não lidos"],
    }


def volume_factor(c: dict, camera_x: float, source_x: float, distance_factor: float, aspect: float) -> float:
    """Referência em Python da fórmula lida dos bytes (float64; o original usa float32)."""
    k = c["constants"]
    extent = aspect * k["screen_width_per_aspect"] * k["extent_ratio"]
    dx = abs(camera_x - source_x) or k["min_distance"]
    return 1.0 - (dx * distance_factor / extent * k["falloff_scale"]) ** k["exponent"]


def effective_volume(c: dict, base_volume: float, camera_x: float, source_x: float,
                     distance_factor: float, aspect: float, ignore_distance: bool = False) -> float:
    if ignore_distance:
        return base_volume
    f = volume_factor(c, camera_x, source_x, distance_factor, aspect)
    return (min(f, 1.0) if f >= 0 else 0.0) * base_volume


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--data", type=Path, default=DEFAULT_DATA)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    a = ap.parse_args(argv)
    contract = extract(Binary.load(a.data))
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(contract, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"ok: {a.out} ({len(contract['source']['method_vaddrs'])} métodos verificados)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
