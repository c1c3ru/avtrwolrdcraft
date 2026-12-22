"""Tests for the `required_remaining` set of recon_t026_conditional_paths
(#187): bounded switches, zero facts after CBZ/CBNZ and vtable calls named
from the T024 census. They read the pinned libil2cpp.so, so they skip when
the inputs are not bootstrapped."""
from pathlib import Path
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t024_generics_identity as gi  # noqa: E402
import recon_t024_il2cpp_tables as tt  # noqa: E402
import recon_t026_conditional_paths as cp  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402
import recon_t026_movenext_paths as mp  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PINNED = all((ROOT / p).is_file() for p in base.PINNED)

# <OnWeatherChangeCoroutine>d__13.MoveNext and <Slide>d__69.MoveNext
WEATHER = (0x1DB485C, 0x1DB49FC)
SLIDE = (0x2254114, 0x2254918)


@unittest.skipUnless(PINNED, "pinned IL2CPP inputs not bootstrapped")
class SwitchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.binary = base.Binary(ROOT / base.SO)

    def test_weather_tables(self):
        m = mp.Machine(self.binary, None, *WEATHER, 0x10, 0x18, switches=True)
        reg, entries, table = m.switch_table(0x1DB48D0)
        self.assertEqual(table, 0xB5596E)
        self.assertEqual([t for _, t in entries][:2], [0x1DB4984, 0x1DB4994])
        self.assertEqual({t for k, t in entries if 2 <= k <= 5}, {0x1DB48E8})
        _, entries, table = m.switch_table(0x1DB4970)
        self.assertEqual(table, 0xB55965)
        self.assertEqual(entries[8][1], 0x1DB49D4)

    def test_no_switch_without_pattern(self):
        m = mp.Machine(self.binary, None, *WEATHER, 0x10, 0x18, switches=True)
        self.assertIsNone(m.switch_table(0x1DB48D4))  # a CBZ, not a BR

    def test_halfword_state_table(self):
        m = mp.Machine(self.binary, None, *SLIDE, 0x10, 0x18, switches=True)
        _, entries, table = m.switch_table(0x22541B0)
        self.assertEqual((table, len(entries)), (0xB5670E, 8))

    def test_state1_index_is_weather_manager_static(self):
        """The state-1 switch reads the static block of the class whose
        metadata usage sits at 0x41ad410: Game.World.WeatherManager."""
        reader = cp.eh.EhReader(self.binary)
        rel = reader.relative()
        raw = struct.unpack("<Q", self.binary.read(rel[0x41AD410], 8))[0]
        tag, idx = tt.decode_usage(raw)
        self.assertEqual(tag, 1)
        md = tt.Metadata(ROOT / gi.METADATA)
        reg = tt.Registration(self.binary, gi.REGISTRATION_COUNTS)
        types = gi.Types(self.binary, reg.rel, md.type_names(), [])
        self.assertEqual(types.name(reg.pointer_array("types")[idx]), "Game.World.WeatherManager")


@unittest.skipUnless(PINNED, "pinned IL2CPP inputs not bootstrapped")
class VirtualCallTests(unittest.TestCase):
    def test_slide_blrs_named(self):
        binary = base.Binary(ROOT / base.SO)
        index = base.Index(ROOT)
        rows = cp.virtual_calls(ROOT, binary, index, {"window": [hex(SLIDE[0]), hex(SLIDE[1])]},
                                "PWC.Level.LevelSkateboardItemHandlerBase", 0x20)
        self.assertEqual(len(rows), 7)
        self.assertTrue(all(r.get("method") for r in rows))
        by_pc = {r["blr"]: r for r in rows}
        self.assertEqual((by_pc["0x2254298"]["receiver"], by_pc["0x2254298"]["slot"],
                          by_pc["0x2254298"]["method"]), ("<>4__this", 14, "JumpOnLandArea"))
        self.assertEqual(by_pc["0x22541d8"]["method"], "PlaySuitableIdle")


@unittest.skipUnless(PINNED, "pinned IL2CPP inputs not bootstrapped")
class OutputTests(unittest.TestCase):
    def test_outputs_up_to_date(self):
        self.assertEqual(cp.main(["--set", "required_remaining", "--check"]), 0)

    def test_weather_has_no_cut(self):
        results, _ = cp.build(ROOT, "required_remaining")
        r = next(x for x in results if x["task"].endswith("02000698"))
        self.assertNotIn("unresolved_br", r["movenext_ends"])
        self.assertNotIn("U7", [u["id"] for u in r["unknowns"]])


if __name__ == "__main__":
    unittest.main()
