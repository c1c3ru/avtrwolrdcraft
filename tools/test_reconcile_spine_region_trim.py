import unittest

from reconcile_spine_region_bounds import parse
from reconcile_spine_region_trim import ROOT, audit, check_trim


def atlas(properties):
    return ("page.png\nsize:10,20\nfilter:Linear,Linear\nregion\n" + properties).encode()


class TrimTests(unittest.TestCase):
    def check(self, properties):
        region, = parse(atlas(properties), include_trim=True)
        return check_trim(region)

    def test_modern_explicit_offsets(self):
        self.assertEqual(self.check("bounds:0,0,8,17\noffsets:2,3,10,20"),
                         ("inside", {"offset": [2, 3], "original_size": [10, 20]}))

    def test_legacy_original_dimensions(self):
        self.assertEqual(self.check("xy:0,0\nsize:8,17\noffset:2,3\norig:10,20")[0], "inside")

    def test_unstated_trim_not_counted_as_valid(self):
        self.assertEqual(self.check("bounds:0,0,8,17"), ("not_explicit", None))

    def test_rotation_uses_declared_logical_rectangle_for_trim(self):
        self.assertEqual(self.check("bounds:0,0,18,8\nrotate:90\noffsets:1,1,19,9")[0], "inside")

    def test_oversize_and_negative_offset(self):
        for props in ("bounds:0,0,8,17\noffsets:3,3,10,20",
                      "bounds:0,0,8,17\noffsets:-1,0,10,20",
                      "bounds:0,0,8,17\noffsets:0,0,0,20"):
            with self.subTest(props=props):
                self.assertEqual(self.check(props)[0], "outside")

    def test_missing_legacy_or_conflicting_metadata_is_unknown(self):
        for props in ("xy:0,0\nsize:8,17\norig:10,20",
                      "bounds:0,0,8,17\norig:10,20",
                      "bounds:0,0,8,17\noffsets:1,2,3"):
            with self.subTest(props=props), self.assertRaises(ValueError):
                self.check(props)

    def test_audit_keeps_all_outcomes_in_denominator(self):
        raw = atlas("bounds:0,0,8,17\noffsets:3,3,10,20\nother\nbounds:0,0,8,17\n"
                    "third\nbounds:0,0,8,17\noffsets:0,0,10,20\n"
                    "fourth\nxy:0,0\nsize:8,17")
        result = audit({"skeletons": [{"folder": "Test", "renderable": True}]},
                       {ROOT + "Test/Test.atlas.txt": raw})
        self.assertEqual(result["counts"]["regions"], 4)
        self.assertEqual(result["counts"]["explicit_trim"], 2)
        for key in ("inside", "outside", "not_explicit", "invalid_trim"):
            self.assertEqual(result["counts"][key], 1)
        self.assertEqual(len(result["outside"]), 1)
        self.assertEqual(len(result["unknown"]), 1)


if __name__ == "__main__":
    unittest.main()
