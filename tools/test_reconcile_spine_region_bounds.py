import unittest

from reconcile_spine_region_bounds import ROOT, audit, fits, parse


def atlas(region):
    return ("page.png\nsize:10,20\nfilter:Linear,Linear\nregion\n" + region).encode()


class RegionBoundsTests(unittest.TestCase):
    def test_inclusive_edge_of_half_open_rectangle(self):
        self.assertTrue(fits(1, 2, 9, 18, 10, 20))
        self.assertFalse(fits(1, 2, 10, 18, 10, 20))
        self.assertFalse(fits(-1, 0, 1, 1, 10, 20))
        self.assertFalse(fits(0, 0, 0, 1, 10, 20))

    def test_modern_bounds(self):
        row, = parse(atlas("bounds:1,2,8,17"))
        self.assertEqual(row["layout"], "bounds")
        self.assertTrue(row["direct_fits"])

    def test_legacy_xy_and_size(self):
        row, = parse(atlas("  xy:1,2\n  size:8,17\n  rotate:false\n  offset:0,0"))
        self.assertEqual(row["rect"], [1, 2, 8, 17])
        self.assertTrue(row["direct_fits"])

    def test_rotation_swap_recovers_fit(self):
        for props in ("bounds:0,0,18,8\nrotate:90", "xy:0,0\nsize:18,8\nrotate:true"):
            with self.subTest(props=props):
                row, = parse(atlas(props))
                self.assertFalse(row["direct_fits"])
                self.assertTrue(row["swapped_fits"])

    def test_malformed_region_is_not_silently_skipped(self):
        for props in ("offset:0,0", "bounds:0,0,1,1\nbounds:0,0,2,2",
                      "bounds:0,0,1,1\nxy:0,0\nsize:1,1",
                      "bounds:0,0,1,1\nrotate:45", "bounds:1,2,3"):
            with self.subTest(props=props), self.assertRaises(ValueError):
                list(parse(atlas(props)))

    def test_multiple_page_sizes_remain_independent(self):
        raw = atlas("bounds:1,2,8,17") + b"\n\npage2.png\nsize:2,2\nregion\nbounds:0,0,8,17"
        first, second = parse(raw)
        self.assertTrue(first["direct_fits"])
        self.assertFalse(second["direct_fits"])

    def test_audit_distinguishes_rotated_unknown_and_outside(self):
        folder = ROOT + "Test/Test.atlas.txt"
        index = {"skeletons": [{"folder": "Test", "renderable": True},
                               {"folder": "Unknown", "renderable": True},
                               {"folder": "Excluded", "renderable": False}]}
        raw = atlas("bounds:0,0,20,20\nother\nbounds:0,0,18,8\nrotate:90")
        result = audit(index, {folder: raw})
        self.assertEqual(result["counts"]["regions"], 2)
        self.assertEqual(result["counts"]["rotated_swapped_inside"], 1)
        self.assertEqual(result["counts"]["rotated_direct_inside"], 0)
        self.assertEqual(len(result["outside_both_or_unrotated_outside"]), 1)
        self.assertEqual(len(result["unparsed"]), 1)


if __name__ == "__main__":
    unittest.main()
