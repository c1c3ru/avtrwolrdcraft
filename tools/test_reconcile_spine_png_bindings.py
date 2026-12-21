import struct
import unittest
import zlib

from reconcile_spine_png_bindings import (
    BASE, BLANK, atlas_file, catalog_candidates, declared, material_index, png_size, source_candidates,
)


def header(w,h):
    body=b"IHDR"+struct.pack(">IIBBBBB",w,h,8,6,0,0,0)
    return b"\x89PNG\r\n\x1a\n\0\0\0\r"+body+struct.pack(">I",zlib.crc32(body))


class PngBindingsTests(unittest.TestCase):
    def test_valid_ihdr_and_invalid_cases(self):
        self.assertEqual(png_size(header(10,30)),[10,30])
        for data in (b"",header(0,1),header(1,1)[:-1]+b"x",header(1,1)[:20],b"version https://git-lfs.github.com/spec/v1"):
            with self.subTest(data=data),self.assertRaises(ValueError):
                png_size(data)

    def test_atlas_pages_separate_from_region_names(self):
        a=b"p.png\nsize: 4,8\nr.png\nbounds:0,0,1,1\n\nq.png\n\tsize:3,2"
        self.assertEqual(list(declared(a)),[("p.png",[4,8]),("q.png",[3,2])])

    def test_catalog_uses_exact_names_and_distinguishes_same_blank(self):
        paths={BASE+"Clothing/a.png":"real",BASE+"Clothing/b.png":BLANK}
        data=[{"template":"Templates/one","file":"a.png"},{"template":"Templates/Two","file":"a.png"},
              {"template":"Templates/two","file":"b.png"},{"template":"Templates/two","file":"missing.png"}]
        found,bad,n=catalog_candidates({"body":data},{"one","two"},paths)
        self.assertEqual(set(found),{"one"});self.assertEqual(n,4)
        self.assertEqual([r["kind"] for r in bad],["outside_atlas","same_blank_blob","missing_resource"])

    def test_catalog_deduplicates_candidates_not_piece_count(self):
        data=[{"template":"Templates/one","file":"a.png"}]*2
        found,bad,n=catalog_candidates(data,{"one"},{BASE+"Clothing/a.png":"real"})
        self.assertEqual(len(found["one"]),1);self.assertEqual(n,2);self.assertEqual(bad,[])

    def test_rejects_incomplete_catalog_piece(self):
        with self.assertRaises(ValueError):
            catalog_candidates([{"template":"Templates/one"}],{"one"},{})

    def test_explicit_external_atlas_note(self):
        self.assertEqual(atlas_file({"sourceFile":"a","notes":["atlas resolved in external file b"]}),
                         ("b","explicit_external_atlas_note"))
        self.assertEqual(atlas_file({"sourceFile":"a","notes":["atlas unresolved"]}),
                         ("a","skeleton_source_file_candidate"))
        with self.assertRaises(ValueError):
            atlas_file({"sourceFile":"a","notes":["atlas resolved in external file b","atlas resolved in external file c"]})

    def test_original_material_candidates_are_file_local_exact_and_deduped(self):
        info={
            "a.assets|mat|1":{"mainTex":{"fileID":0,"name":"one","pathID":8}},
            "a.assets|mat|2":{"mainTex":{"fileID":0,"name":"one","pathID":8}},
            "a.assets|mat|3":{"mainTex":{"fileID":0,"name":"one","pathID":9}},
            "b.assets|mat|1":{"mainTex":{"fileID":0,"name":"one","pathID":10}},
            "a.assets|mat|4":{"mainTex":{"fileID":1,"name":"two","pathID":10}},
            "a.assets|text|1":{"name":"one"},
        }
        links=material_index({"info":info})
        self.assertEqual(source_candidates(links,"a.assets","one"),[8,9])
        self.assertEqual(source_candidates(links,"b.assets","one"),[10])
        self.assertEqual(source_candidates(links,"a.assets","One"),[])
        self.assertEqual(source_candidates(links,"a.assets","two"),[])


if __name__=="__main__":
    unittest.main()
