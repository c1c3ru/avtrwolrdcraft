import unittest

from reconcile_afc_pt_comparison import comparison, markers


class AfcPtComparisonTest(unittest.TestCase):
    def test_counts_named_and_indexed_tokens_without_order(self):
        a = markers("{0} {name} {0} %2$s %1$d")
        b = markers("%1$d {0} %2$s {0} {name}")
        self.assertEqual(a, b)
        self.assertEqual(a["named_or_indexed"]["{0}"], 2)

    def test_implicit_printf_order_is_retained(self):
        self.assertNotEqual(markers("%d %s"), markers("%s %d"))

    def test_escapes_and_percentages_arent_markers(self):
        self.assertEqual(markers("{{name}} %% 20% off")["named_or_indexed"], {})
        self.assertEqual(markers("{{name}} %% 20% off")["implicit_printf_order"], [])

    def test_comparison_keeps_identical_missing_blank_and_mismatch_separate(self):
        en = {"brand": "Same", "blank": "Text", "missing": "Other", "pair": "Price {0}"}
        pt = {"brand": "Same", "blank": " ", "pair": "Preço"}
        result = comparison(en, pt, set(en))
        self.assertEqual(result["compared_nonblank_keys"], 2)
        self.assertEqual(result["identical_text_keys"], ["brand"])
        self.assertEqual(result["blank_pt_keys"], ["blank"])
        self.assertEqual(result["missing_pt_keys"], ["missing"])
        self.assertEqual(list(result["marker_differences"]), ["pair"])

    def test_rich_tags_keep_structure_and_attributes(self):
        en = {"same": "<u>one</u>", "different": "<color=#FFFFFF>hi</color>"}
        pt = {"same": "<u>um</u>", "different": "<color=#000000>oi</color>"}
        row = comparison(en, pt, set(en))
        self.assertEqual(row["rich_tag_keys"], ["different", "same"])
        self.assertEqual(list(row["rich_tag_differences"]), ["different"])
