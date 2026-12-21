"""Tests for tools/recon_eh_tables.py and tools/recon_t026_exception_paths.py (#187).

They use small hand-built byte strings and AArch64 words, so they need
capstone but not the pinned libil2cpp.so."""
from pathlib import Path
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_eh_tables as eh  # noqa: E402
import recon_t026_exception_paths as tool  # noqa: E402
import recon_t026_movenext_paths as mp  # noqa: E402

BASE = 0x1000


class FakeBinary:
    def __init__(self, data, sections=None):
        self.data, self.sections = data, sections or {}

    def read(self, addr, size):
        off = addr - BASE
        if off < 0 or off + size > len(self.data):
            raise ValueError("outside")
        return self.data[off:off + size]

    @staticmethod
    def section_of(_):
        return "il2cpp"


class FakeIndex:
    @staticmethod
    def names(_):
        return []


class PrimitiveTests(unittest.TestCase):
    def test_leb128(self):
        r = eh.EhReader(FakeBinary(bytes([0xE5, 0x8E, 0x26, 0x7F])))
        self.assertEqual(r.uleb(BASE), (624485, BASE + 3))
        self.assertEqual(r.sleb(BASE + 3), (-1, BASE + 4))

    def test_pcrel_sdata4_and_null(self):
        r = eh.EhReader(FakeBinary(struct.pack("<ii", -16, 0)))
        self.assertEqual(r.encoded(0x1B, BASE), (BASE - 16, BASE + 4))
        self.assertEqual(r.encoded(0x1B, BASE + 4)[0], 0)  # a null entry stays null
        self.assertEqual(r.encoded(0xFF, BASE), (None, BASE))

    def test_managed_selector(self):
        wrapper = [{"kind": "catch", "filter": 1, "type": "22Il2CppExceptionWrapper"},
                   {"kind": "cleanup", "filter": 0}]
        self.assertEqual(eh.managed_selector(wrapper), 1)
        self.assertEqual(eh.managed_selector([{"kind": "catch", "filter": 2, "type": "..."}]), 2)
        self.assertEqual(eh.managed_selector([{"kind": "cleanup", "filter": 0}]), 0)


# 0x1000 bl +0x10 (call inside the protected range); 0x1004 mov w0,#0; 0x1008 ret
# 0x100c (landing pad) b 0x1014; 0x1010 nop
# 0x1014 cmp w1,#1; b.ne 0x1028; mov w9,#-2; str w9,[x19]; ret
# 0x1028 bl (resume; the next address leaves the window)
WORDS = [0x94000004, 0x52800000, 0xD65F03C0, 0x14000002, 0xD503201F,
         0x7100043F, 0x54000081, 0x12800029, 0xB9000269, 0xD65F03C0, 0x94000100]


def machine(sites):
    data = struct.pack(f"<{len(WORDS)}I", *WORDS)
    return mp.Machine(FakeBinary(data), FakeIndex(), BASE, BASE + len(data), 0, None, sites, 64)


class WalkTests(unittest.TestCase):
    SITE = {"start": BASE, "end": BASE + 4, "landing_pad": BASE + 0xC, "selector": 1, "actions": []}

    def test_exception_edge_reaches_the_handler_with_the_selector(self):
        paths, truncated = machine([dict(self.SITE)]).run(0)
        self.assertFalse(truncated)
        via = [p for p in paths if p["exceptions"]]
        self.assertEqual(len(via), 1)
        self.assertEqual(via[0]["exceptions"], [[hex(BASE), hex(BASE + 0xC)]])
        normal = [p for p in paths if not p["exceptions"]]
        self.assertEqual([p["end"] for p in normal], ["ret"])

    def test_selector_other_than_one_goes_to_resume(self):
        site = dict(self.SITE, selector=0)
        paths, _ = machine([site]).run(0)
        via = [p for p in paths if p["exceptions"]]
        self.assertEqual(via[0]["end"], "noreturn_call")

    def test_no_table_no_edge(self):
        paths, _ = machine([]).run(0)
        self.assertTrue(all(not p["exceptions"] for p in paths))

    def test_handler_of_follows_the_stub(self):
        m = machine([dict(self.SITE)])
        self.assertEqual(tool.handler_of(m, BASE + 0xC), BASE + 0x14)
        self.assertEqual(tool.handler_of(m, BASE + 0x14), BASE + 0x14)


def path(exceptions, end="ret", state_after=-2, calls=()):
    return {"exceptions": exceptions, "end": end, "state_after": state_after, "returns": None,
            "calls": list(calls)}


class ClassifyTests(unittest.TestCase):
    def test_classes(self):
        set_exc = "System.Runtime.CompilerServices.AsyncTaskMethodBuilder.SetException"
        self.assertEqual(tool.classify(path([["0x1", "0x2"]], calls=[set_exc])), "fault")
        self.assertEqual(tool.classify(path([["0x1", "0x2"]], end="noreturn_call", state_after="unchanged")),
                         "propagate")
        self.assertEqual(tool.classify(path([], state_after=0)), "suspend")

    def test_by_landing_pad(self):
        rows = tool.by_landing_pad([path([["0x10", "0x20"]], calls=["X.SetException"]),
                                    path([["0x14", "0x20"], ["0x30", "0x40"]], end="noreturn_call"),
                                    path([])])
        self.assertEqual(rows, {"0x20": {"kinds": {"fault": 1, "propagate": 1}, "from_calls": ["0x10", "0x14"]}})


if __name__ == "__main__":
    unittest.main()
