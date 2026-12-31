"""Tests for tools/recon_t026_qa_indirect_calls.py (#187)."""
import json
from pathlib import Path
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t026_exclusion_review as ex  # noqa: E402
import recon_t026_qa_indirect_calls as tool  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PINNED = all((ROOT / p).is_file() for p in ex.PINNED) and (ROOT / tool.METHODS).is_file()


class FakeBinary:
    def __init__(self, base, words):
        self.base, self.data = base, struct.pack(f"<{len(words)}I", *words)

    def read(self, va, n):
        return self.data[va - self.base:va - self.base + n]


MOV_X19_X0 = 0xAA0003F3       # mov x19, x0
LDR_X8_X19_30 = 0xF9401A68    # ldr x8, [x19, #0x30]
LDR_X9_X8_18 = 0xF9400D09     # ldr x9, [x8, #0x18]
LDR_X0_X8_40 = 0xF9402100     # ldr x0, [x8, #0x40]
BLR_X9 = 0xD63F0120           # blr x9


class SliceTests(unittest.TestCase):
    def window(self):
        words = [MOV_X19_X0, LDR_X8_X19_30, LDR_X9_X8_18, LDR_X0_X8_40, BLR_X9]
        return tool.Window(FakeBinary(0x1000, words), 0x1000, 0x1000 + 4 * len(words))

    def test_this_register_and_field_origin(self):
        w = self.window()
        self.assertEqual(tool.this_register(w), "x19")
        origin = tool.slice_origin(w, 2, "x8", "x19")
        self.assertEqual(origin, {"kind": "machine_field", "offset": 0x30})

    def test_call_clobbers_only_caller_saved(self):
        w = self.window()
        self.assertIn("x0", w.writes(w.insns[4]))
        self.assertNotIn("x19", w.writes(w.insns[4]))


class NameTests(unittest.TestCase):
    class Res:
        names = ["System.Func`1", "A.B+<>c__DisplayClass1_0", "A.C+<>c__DisplayClass1_0", "System.Action`1"]
        type_index = {n: k for k, n in enumerate(names)}

    def test_generic_arity_and_nesting(self):
        self.assertEqual(tool.full_name(self.Res, "Func<Boolean>", "A.B+X"), "System.Func`1")
        self.assertEqual(tool.full_name(self.Res, "Action<Dictionary<A, B>>", "A.B+X"), "System.Action`1")
        self.assertEqual(tool.full_name(self.Res, "<>c__DisplayClass1_0", "A.B+X"), "A.B+<>c__DisplayClass1_0")


@unittest.skipUnless(PINNED, "pinned IL2CPP inputs not bootstrapped")
class PinnedTests(unittest.TestCase):
    def test_known_targets_and_outputs(self):
        self.assertEqual(tool.main(["--check"]), 0)
        report = json.loads((ROOT / tool.REPORT).read_text(encoding="utf-8"))
        by_token = {m["task"].rsplit("/", 1)[1]: m for m in report["machines"]}
        self.assertEqual(report["summary"]["blr"], 33)
        self.assertEqual(by_token["020013d2"]["blr"][0]["method"],
                         "UnityEngine.EventSystems.IPointerClickHandler.OnPointerClick")
        self.assertEqual(by_token["020013cd"]["blr"][0]["delegate"], "campo `condition` da máquina")
        self.assertFalse(report["queue_modified"])


if __name__ == "__main__":
    unittest.main()
