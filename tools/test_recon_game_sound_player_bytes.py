"""Fixa o contrato de PWC.GameSoundPlayer (volume por distância, loop, mute) lido dos BYTES reais de
libil2cpp.so (1.230), e que a verificação recusa corpos adulterados.

Precisa de capstone e de out/recon/il2cpp (libil2cpp.so, metadata_methods.jsonl). Dado ausente = FALHA,
não skip. Diretório: $RECON_IL2CPP_DATA, senão out/recon/il2cpp desta árvore, senão o do checkout
principal (quando rodando numa worktree).

uso: tools/venv/bin/python3 -m unittest discover -s tools -p 'test_recon_game_sound_player_bytes.py'
"""
import json
import os
import struct
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import recon_game_sound_player_bytes as gsp  # noqa: E402

NOP = 0xD503201F


def _data_dir() -> Path:
    main_checkout = gsp.ROOT.parents[2] if gsp.ROOT.parent.name == "worktrees" else gsp.ROOT
    for cand in (os.environ.get("RECON_IL2CPP_DATA"), gsp.DEFAULT_DATA, main_checkout / "out/recon/il2cpp"):
        if cand and (Path(cand) / "libil2cpp.so").is_file():
            return Path(cand)
    raise AssertionError("libil2cpp.so ausente: defina RECON_IL2CPP_DATA (dado ausente = falha)")


_BIN = None


def binary():
    global _BIN
    if _BIN is None:  # um carregamento (74 MB) pra suíte inteira, mutável pros negativos
        _BIN = gsp.Binary.load(_data_dir(), mutable=True)
    return _BIN


class Patch:
    """Troca uma palavra de 32 bits no ELF em memória e restaura ao sair."""

    def __init__(self, b, va, new_word):
        self.b, self.off, self.new = b, b.elf.offset(va, 4), new_word

    def __enter__(self):
        self.old = struct.unpack_from("<I", self.b.elf.data, self.off)[0]
        struct.pack_into("<I", self.b.elf.data, self.off, self.new(self.old))

    def __exit__(self, *exc):
        struct.pack_into("<I", self.b.elf.data, self.off, self.old)


class ContractFromBytes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = gsp.extract(binary())

    def test_distance_constants(self):
        k = self.c["constants"]
        self.assertAlmostEqual(k["min_distance"], 1e-4, places=9)
        self.assertAlmostEqual(k["falloff_scale"], 0.6, places=6)
        self.assertEqual(k["exponent"], 4.0)
        self.assertEqual(k["pow_fn"], "powf")
        self.assertAlmostEqual(k["screen_width_per_aspect"], 10.24, places=5)
        self.assertEqual(k["extent_ratio"], 0.5)
        self.assertEqual(self.c["defaults"]["_distanceFactor"], 1.0)

    def test_mute_reads_awgamesettings(self):
        g = self.c["mute"]["settings_class_getters"]
        self.assertEqual(set(g), {"IsMusicMute", "IsSFXMute"})
        self.assertIn("IsSoundNameMusic", self.c["mute"]["global"])

    def test_play_order_and_evidence(self):
        order = self.c["play"]["order"]
        self.assertLess(order.index("AudioSource.loop = loop"), order.index("AudioSource.Play()"))
        self.assertLess(order.index("PWCUtils.SyncMuteStateForSound(AudioSource)"), order.index("AudioSource.Play()"))
        self.assertEqual(self.c["source"]["method_vaddrs"]["GetVolumeFactorForDistance"], "0x2074e54")
        self.assertEqual(self.c["source"]["method_vaddrs"]["Play"], "0x207487c")
        self.assertEqual(len(self.c["source"]["elf_sha256"]), 64)

    def test_committed_contract_matches_bytes(self):
        committed = json.loads(gsp.DEFAULT_OUT.read_text(encoding="utf-8"))
        self.assertEqual(committed, self.c)


class ReferenceFormula(unittest.TestCase):
    """A referência em Python reproduz a fórmula do binário (aspecto 16:9)."""

    @classmethod
    def setUpClass(cls):
        cls.c = gsp.extract(binary())
        cls.aspect = 16 / 9
        cls.extent = cls.aspect * 10.24 * 0.5

    def vol(self, dx, base=1.0, df=1.0, ignore=False):
        return gsp.effective_volume(self.c, base, 100.0 + dx, 100.0, df, self.aspect, ignore)

    def test_same_x_is_full_volume(self):
        self.assertAlmostEqual(self.vol(0.0), 1.0, places=9)

    def test_symmetric_left_right(self):  # fabd = |cam.x - src.x|
        self.assertEqual(gsp.volume_factor(self.c, -1.0, 1.0, 1.0, self.aspect),
                         gsp.volume_factor(self.c, 3.0, 1.0, 1.0, self.aspect))

    def test_quartic_falloff(self):
        silent = self.extent / 0.6
        self.assertAlmostEqual(self.vol(silent / 2), 1 - 0.5 ** 4, places=5)
        self.assertAlmostEqual(self.vol(silent), 0.0, places=5)

    def test_beyond_range_clamps_to_zero(self):
        self.assertEqual(self.vol(self.extent * 10), 0.0)

    def test_distance_factor_and_base_volume(self):
        silent = self.extent / 0.6
        self.assertAlmostEqual(self.vol(silent / 2, df=2.0), 0.0, places=5)
        self.assertAlmostEqual(self.vol(silent / 2, base=0.5), 0.5 * (1 - 0.5 ** 4), places=5)

    def test_ignore_distance_uses_base_volume(self):
        self.assertEqual(self.vol(self.extent * 10, base=0.7, ignore=True), 0.7)


class RefusesTamperedBytes(unittest.TestCase):
    def assertRefused(self, va, new_word):
        b = binary()
        with Patch(b, va, new_word):
            with self.assertRaises(gsp.Refused):
                gsp.extract(b)

    def test_exponent_removed(self):  # fmov s1, #4.0 em GetVolumeFactorForDistance
        self.assertRefused(0x2074E8C, lambda w: NOP)

    def test_distance_factor_field_moved(self):  # ldr s2, [x0, #0x24] -> #0x28
        self.assertRefused(0x2074E6C, lambda w: w + (1 << 10))

    def test_pow_call_removed(self):
        self.assertRefused(0x2074E90, lambda w: NOP)

    def test_sfx_mute_byte_changed(self):  # ldrb w1, [x8, #1] -> [x8]
        self.assertRefused(0x2084C3C, lambda w: w & ~(0xFFF << 10))

    def test_ignore_distance_check_removed(self):  # ldrb w8, [x19, #0x20] em SyncVolumeToCameraPosition
        self.assertRefused(0x2074C68, lambda w: NOP)

    def test_constant_tracks_rodata(self):
        b = binary()
        off = b.elf.offset(0xB2FDC4, 4)
        old = bytes(b.elf.data[off:off + 4])
        try:
            struct.pack_into("<f", b.elf.data, off, 0.5)
            self.assertEqual(gsp.extract(b)["constants"]["falloff_scale"], 0.5)
        finally:
            b.elf.data[off:off + 4] = old


if __name__ == "__main__":
    unittest.main()
