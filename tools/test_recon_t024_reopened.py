"""Tests for the T024 rebuilds of the reopened records (#187):
recon_t024_il2cpp_tables, recon_t024_vtable_census,
recon_t024_generics_identity, recon_t024_invoker_map and
recon_t024_reopened_report."""
from pathlib import Path
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t024_generics_identity as gi  # noqa: E402
import recon_t024_il2cpp_tables as tt  # noqa: E402
import recon_t024_invoker_map as im  # noqa: E402
import recon_t024_reopened_report as rr  # noqa: E402
import recon_t024_vtable_census as vc  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


class FakeBinary:
    """One data segment at 0x1000 plus a relocation dict, enough for the
    readers that only need read() and segs."""

    def __init__(self, data, base_addr=0x1000):
        self.data = data
        self.base = base_addr
        self.segs = [(base_addr, 0, len(data), False)]

    def read(self, va, n):
        return self.data[va - self.base:va - self.base + n]


def il2cpp_type(data_word, code, byref=False):
    return struct.pack("<QHBB4x", data_word, 0, code, 0x20 if byref else 0)


class UsageTests(unittest.TestCase):
    def test_decode_usage(self):
        self.assertEqual(tt.decode_usage((3 << 29) | (1234 << 1) | 1), (3, 1234))
        self.assertEqual(tt.decode_usage((6 << 29) | (7 << 1)), (6, 7))
        self.assertEqual(tt.decode_usage(0x1), (0, 0))


class SharingKeyTests(unittest.TestCase):
    def setUp(self):
        # 0x1000 int32, 0x1010 string, 0x1020 VAR, 0x1030 valuetype #7,
        # 0x1040 byref class, 0x1050 class #9[] (szarray -> 0x1060), 0x1060 class #9
        blob = b"".join([
            il2cpp_type(0, 0x08), il2cpp_type(0, gi.STRING), il2cpp_type(3, gi.VAR),
            il2cpp_type(7, gi.VALUETYPE), il2cpp_type(9, gi.CLASS, byref=True), il2cpp_type(0, gi.SZARRAY),
            il2cpp_type(9, gi.CLASS)])
        b = FakeBinary(blob)
        rel = {0x1050: 0x1060}
        self.t = gi.Types(b, rel, [f"T{k}" for k in range(10)], [])

    def test_keys(self):
        self.assertEqual(self.t.key(0x1000), ("prim", 0x08))
        self.assertEqual(self.t.key(0x1010), ("ref",))
        self.assertIsNone(self.t.key(0x1020))
        self.assertEqual(self.t.key(0x1030), ("val", 7))
        self.assertIsNone(self.t.key(0x1040))
        self.assertEqual(self.t.key(0x1050), ("ref",))

    def test_names(self):
        self.assertEqual(self.t.name(0x1000), "int")
        self.assertEqual(self.t.name(0x1030), "T7")
        self.assertEqual(self.t.name(0x1040), "T9&")
        self.assertEqual(self.t.name(0x1050), "T9[]")


class CodeRegistrationTests(unittest.TestCase):
    def test_found_by_counts(self):
        words = [5, gi.CODE_REGISTRATION["genericMethodPointersCount"], 0, 0,
                 gi.CODE_REGISTRATION["invokerPointersCount"], 0]
        b = FakeBinary(struct.pack("<6Q", *words))
        rel = {0x1010: 0x2000, 0x1018: 0x3000, 0x1028: 0x4000}
        got = gi.find_code_registration(b, rel)
        self.assertEqual(got["genericMethodPointersCount_at"], 0x1008)
        self.assertEqual((got["genericMethodPointers"], got["invokerPointers"]), (0x2000, 0x4000))

    def test_not_unique_raises(self):
        b = FakeBinary(struct.pack("<2Q", 0, 0))
        with self.assertRaises(ValueError):
            gi.find_code_registration(b, {})


@unittest.skipUnless(all((ROOT / p).is_file() for p in base.PINNED), "pinned IL2CPP inputs not bootstrapped")
class PinnedInputTests(unittest.TestCase):
    """The deliverables in the repository are what the tools produce."""

    def test_vtable_census_up_to_date(self):
        self.assertEqual(vc.main(["--check"]), 0)

    def test_generics_identity_up_to_date(self):
        self.assertEqual(gi.main(["--check"]), 0)

    def test_invoker_map_up_to_date(self):
        self.assertEqual(im.main(["--check"]), 0)

    def test_report_up_to_date(self):
        self.assertEqual(rr.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
