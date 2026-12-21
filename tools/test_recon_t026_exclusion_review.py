"""Tests for tools/recon_t026_exclusion_review.py (#187)."""
from pathlib import Path
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t026_exclusion_review as tool  # noqa: E402

BASE = 0x1000
NOP, RET = 0xD503201F, 0xD65F03C0


def bl(site, target):
    return 0x94000000 | (((target - site) // 4) & 0x3FFFFFF)


def b(site, target):
    return 0x14000000 | (((target - site) // 4) & 0x3FFFFFF)


class FakeBinary:
    def __init__(self, words):
        self.data = struct.pack(f"<{len(words)}I", *words)

    def read(self, va, n):
        off = va - BASE
        if off < 0 or off + n > len(self.data):
            raise ValueError("unmapped")
        return self.data[off:off + n]


class SweepTests(unittest.TestCase):
    def test_branch_target_backwards(self):
        self.assertEqual(tool.branch_target(0x2000, bl(0x2000, 0x1000)), 0x1000)

    def test_sweep_finds_calls_tail_calls_and_br(self):
        words = [bl(BASE, 0x9000), b(BASE + 4, BASE + 12), b(BASE + 8, 0x8000), 0xD63F0100, 0xD61F0100, RET]
        calls, br = tool.sweep(FakeBinary(words), BASE, BASE + 4 * len(words))
        self.assertEqual([(c["kind"], c["target"]) for c in calls],
                         [("BL", "0x9000"), ("B", "0x8000"), ("BLR", None)])
        self.assertEqual(br, [hex(BASE + 16)])

    def test_branch_inside_window_is_not_a_call(self):
        words = [b(BASE, BASE + 8), NOP, RET]
        calls, _ = tool.sweep(FakeBinary(words), BASE, BASE + 12)
        self.assertEqual(calls, [])


class ProbeTests(unittest.TestCase):
    def test_ret_before_blr(self):
        self.assertFalse(tool.has_indirect_call(FakeBinary([NOP, RET, 0xD63F0100]), BASE, limit=3))

    def test_blr_in_body(self):
        self.assertTrue(tool.has_indirect_call(FakeBinary([NOP, 0xD63F0100, RET]), BASE, limit=3))

    def test_bounded_by_next_method(self):
        words = [NOP, RET, NOP, 0xD63F0100]
        self.assertTrue(tool.has_indirect_call(FakeBinary(words), BASE, stop=BASE + 16))
        self.assertFalse(tool.has_indirect_call(FakeBinary(words), BASE, stop=BASE + 12))

    def test_unbounded(self):
        self.assertIsNone(tool.has_indirect_call(FakeBinary([NOP] * 4), BASE, limit=4))


class CommittedOutputTests(unittest.TestCase):
    def test_outputs_are_current(self):
        if not (tool.ROOT / tool.SO).is_file():
            self.skipTest("libil2cpp.so not bootstrapped (tools/recon_il2cpp.py)")
        self.assertEqual(tool.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
