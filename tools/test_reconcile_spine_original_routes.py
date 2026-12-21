import unittest

from reconcile_spine_original_routes import page_routes, skeleton_names, target_file


class RouteTests(unittest.TestCase):
    def test_exporter_duplicate_naming_by_use_then_file(self):
        rows=[{"m_Name":"Thing_SkeletonData","_file":"a.assets","_path_id":1},
              {"m_Name":"Thing_SkeletonData","_file":"b.assets","_path_id":2}]
        names=skeleton_names(rows,[{"skeletonDataAsset":{"m_PathID":2}}])
        self.assertEqual(names["Thing"][0]["_path_id"],2)
        self.assertEqual(names["Thing__a.assets_1"][0]["_path_id"],1)

    def test_external_file_is_one_based_and_local_zero(self):
        info={"a|externals|0":["b","c"]}
        self.assertEqual(target_file("a",{"m_FileID":0},info),"a")
        self.assertEqual(target_file("a",{"m_FileID":2},info),"c")
        with self.assertRaises(ValueError):
            target_file("a",{"m_FileID":3},info)

    def make(self):
        skel={"_file":"a","atlasAssets":[{"m_FileID":1,"m_PathID":4}]}
        atlas={("b",4):{"materials":[{"m_FileID":0,"m_PathID":5}]}}
        info={"a|externals|0":["b"],"b|mat|5":{"mainTex":{"name":"page","fileID":0,"pathID":7}}}
        return skel,atlas,info

    def test_external_atlas_followed_to_exact_texture(self):
        s,a,i=self.make()
        status,rows,unknown=page_routes(s,"page",a,i)
        self.assertEqual(status,"unique")
        self.assertEqual(rows[0]["texture_file"],"b")
        self.assertEqual(rows[0]["texture_pathid"],7)
        self.assertEqual(unknown,[])

    def test_missing_material_is_not_accepted_despite_known_match(self):
        s,a,i=self.make()
        a[("b",4)]["materials"].append({"m_FileID":0,"m_PathID":9})
        status,rows,unknown=page_routes(s,"page",a,i)
        self.assertEqual(status,"incomplete");self.assertEqual(len(rows),1)
        self.assertEqual(len(unknown),1)

    def test_multiple_materials_same_texture_deduplicate_identity(self):
        s,a,i=self.make()
        a[("b",4)]["materials"].append({"m_FileID":0,"m_PathID":6})
        i["b|mat|6"]={"mainTex":{"name":"page","fileID":0,"pathID":7}}
        self.assertEqual(page_routes(s,"page",a,i)[0],"unique")
        i["b|mat|6"]["mainTex"]["pathID"]=8
        self.assertEqual(page_routes(s,"page",a,i)[0],"ambiguous")

    def test_name_must_be_exact(self):
        s,a,i=self.make()
        self.assertEqual(page_routes(s,"Page",a,i)[0],"missing")


if __name__=="__main__":
    unittest.main()
