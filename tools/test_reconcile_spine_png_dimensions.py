import struct
import unittest
import zlib

from reconcile_spine_png_dimensions import ROOT, audit, classify, ihdr, page_sizes


def png(width, height, *, depth=8, colour=6, crc_delta=0, kind=b"IHDR", length=13):
    data = struct.pack(">IIBBBBB", width, height, depth, colour, 0, 0, 0)
    crc = (zlib.crc32(kind + data) + crc_delta) & 0xFFFFFFFF
    return b"\x89PNG\r\n\x1a\n" + struct.pack(">I4s", length, kind) + data + struct.pack(">I", crc)


def atlas(*pages):
    return "\n\n".join(f"{name}\nsize:{w},{h}\nfilter:Linear,Linear\nr\nbounds:0,0,1,1"
                       for name, w, h in pages).encode()


class IhdrTests(unittest.TestCase):
    def test_reads_dimensions_and_format(self):
        self.assertEqual(ihdr(png(300, 20)), (300, 20, 8, 6))

    def test_rejects_non_png_lfs_and_corrupt_headers(self):
        cases = {
            "signature": b"GIF89a" + png(1, 1)[6:],
            "lfs": b"version https://git-lfs.github.com/spec/v1\noid sha256:00\n",
            "truncated": png(4, 4)[:30],
            "crc": png(4, 4, crc_delta=1),
            "chunk": png(4, 4, kind=b"IDAT"),
            "length": png(4, 4, length=12),
            "zero": png(0, 4),
        }
        for name, raw in cases.items():
            with self.subTest(name=name), self.assertRaises(ValueError):
                ihdr(raw)


class ClassifyTests(unittest.TestCase):
    def test_classes(self):
        self.assertEqual(classify((942, 235), (942, 235)), "exact")
        self.assertEqual(classify((16, 18), (1, 1)), "one_by_one")
        self.assertEqual(classify((942, 235), (1024, 256)), "power_of_two_bracket")
        self.assertEqual(classify((2011, 653), (2048, 512)), "power_of_two_bracket")
        self.assertEqual(classify((1092, 768), (1024, 1024)), "power_of_two_bracket")
        self.assertEqual(classify((311, 311), (32, 32)), "power_of_two_other")
        self.assertEqual(classify((2841, 1235), (2048, 890)), "other")

    def test_declared_one_by_one_is_exact_not_placeholder(self):
        self.assertEqual(classify((1, 1), (1, 1)), "exact")


class AuditTests(unittest.TestCase):
    def test_page_sizes_follow_atlas_order(self):
        self.assertEqual(page_sizes(atlas(("a.png", 3, 4), ("b.png", 5, 6))),
                         [("a.png", 3, 4), ("b.png", 5, 6)])

    def test_every_declaration_stays_in_denominator(self):
        folder = ROOT + "T/"
        result = audit(
            {"skeletons": [{"folder": "T", "renderable": True},
                           {"folder": "Hidden", "renderable": False}]},
            {folder + "T.atlas.txt": atlas(("a.png", 8, 8), ("b.png", 9, 9), ("c.png", 3, 5),
                                           ("d.png", 7, 7), ("e.png", 6, 6))},
            {folder + "a.png": png(8, 8), folder + "b.png": png(16, 16),
             folder + "c.png": png(1, 1), folder + "d.png": png(7, 7, crc_delta=1)})
        self.assertEqual(result["counts"]["page_declarations"], 5)
        self.assertEqual(result["counts"]["dimension_match"], 1)
        self.assertEqual(result["counts"]["dimension_mismatch"], 2)
        self.assertEqual(result["counts"]["unreadable_png"], 1)
        self.assertEqual(result["counts"]["missing_png"], 1)
        self.assertEqual(result["classes"]["power_of_two_bracket"], 1)
        self.assertEqual(result["one_by_one_pages_by_folder"], {"T": 1})
        self.assertEqual([m["page"] for m in result["mismatches"]], ["b.png"])

    def test_unknown_header_is_reported_not_guessed(self):
        result = audit({"skeletons": [{"folder": "T", "renderable": True}]},
                       {ROOT + "T/T.atlas.txt": b"a.png\nformat:RGBA8888\n"}, {})
        self.assertEqual(result["counts"]["parsed_atlas_rows"], 0)
        self.assertEqual(len(result["unparsed"]), 1)


if __name__ == "__main__":
    unittest.main()
