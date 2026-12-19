import unittest
from types import SimpleNamespace as NS

from UnityPy.enums import ClassIDType

from probe_afc_discount_layout import measure, render_samples, width_from_serialized_anchors


class FakeFont:
    def getlength(self, value):
        return float(len(value) * 2)


class AfcDiscountLayoutTests(unittest.TestCase):
    def test_number_replacement_preserves_two_lines(self):
        self.assertEqual(render_samples("###%\nDESC.")["100"], ["100%", "DESC."])

    def test_reject_missing_duplicated_or_displaced_marker(self):
        for form in ["%\nOFF", "###%\n###%", "OFF\n###%", "###%\nA\nB"]:
            with self.subTest(form=form), self.assertRaises(ValueError):
                render_samples(form)

    def test_width_uses_largest_line_and_counts_repeated_rectangles(self):
        result = measure("###%\nOFF", "###%\nDE DESCONTO", "###%\nDESC.",
                         FakeFont(), {7.0: 2, 9.0: 5, 20.0: 3})
        self.assertEqual(result["original"]["serialized_rects_exceeded"], 2)
        self.assertEqual(result["proposed"]["serialized_rects_exceeded"], 10)
        self.assertEqual(result["compact"]["serialized_rects_exceeded"], 7)


    def test_resolves_stretch_using_a_fixed_serialized_parent(self):
        def rect(delta, max_anchor, parent=None):
            d = NS(m_SizeDelta=NS(x=delta), m_AnchorMin=NS(x=0), m_AnchorMax=NS(x=max_anchor),
                   m_Father=NS(m_FileID=0, m_PathID=parent) if parent is not None else None)
            return NS(type=ClassIDType.RectTransform, read=lambda: d)
        objects = {1: rect(150, 0), 2: rect(-10, 1, 1), 3: rect(0, 1),
                   4: rect(-10, 1, 4)}
        self.assertEqual(width_from_serialized_anchors(objects, 2), 140)
        self.assertIsNone(width_from_serialized_anchors(objects, 3))
        with self.assertRaisesRegex(ValueError, "cycle"):
            width_from_serialized_anchors(objects, 4)
