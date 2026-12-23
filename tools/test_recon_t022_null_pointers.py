"""Tests for tools/recon_t022_null_pointers.py (#187)."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t022_null_pointers as tool  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PINNED = all((ROOT / p).is_file() for p in base.PINNED) and (ROOT / tool.METHODS).is_file()
NONE = -1


def m(flags=0, iflags=0, container=NONE):
    return {"flags": flags, "iflags": iflags, "generic_container_index": container}


def t(flags=0, container=NONE):
    return {"flags": flags, "generic_container_index": container}


class ClassifyTests(unittest.TestCase):
    def test_order_and_classes(self):
        self.assertEqual(tool.classify(m(flags=0x0400), t(flags=0x20)), ("abstract", "interface"))
        self.assertEqual(tool.classify(m(flags=0x0400), t()), ("abstract", "abstract_class_member"))
        self.assertEqual(tool.classify(m(container=3), t(container=7))[0], "generic_method_definition")
        self.assertEqual(tool.classify(m(), t(container=7))[0], "generic_type_member")
        self.assertEqual(tool.classify(m(flags=0x2000), t())[0], "pinvoke")
        self.assertEqual(tool.classify(m(iflags=0x1000), t())[0], "internal_call")
        self.assertEqual(tool.classify(m(iflags=0x0003), t())[0], "runtime_implemented")

    def test_unknown_carries_a_reason(self):
        cls, why = tool.classify(m(flags=0x0046), t(flags=0xA0))
        self.assertEqual(cls, "unknown")
        self.assertIn("interface", why)
        cls, why = tool.classify(m(), t())
        self.assertEqual(cls, "unknown")
        self.assertTrue(why)

    def test_unsigned_no_container(self):
        self.assertEqual(tool.classify(m(container=0xFFFFFFFF), t(container=0xFFFFFFFF))[0], "unknown")


@unittest.skipUnless(PINNED, "pinned IL2CPP inputs not bootstrapped")
class PinnedTests(unittest.TestCase):
    def test_reconciled_and_counts(self):
        rows, total, images, with_pointer = tool.build(ROOT)
        counts, by_class, by_game, checks = tool.summarize(rows, total, images)
        self.assertTrue(checks["counts_all_equal"], checks["counts_equal_proposal"])
        self.assertTrue(checks["reconciled"])
        self.assertEqual(sum(by_game.values()), 590)
        for cls in ("abstract", "generic_method_definition", "generic_type_member"):
            self.assertNotIn(cls, with_pointer)

    def test_outputs_up_to_date(self):
        self.assertEqual(tool.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
