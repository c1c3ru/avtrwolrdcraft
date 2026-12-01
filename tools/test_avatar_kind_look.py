import sys, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import avatar_kind_look as akl

MANIFEST = {
    "items": [
        {"id": "__body", "pieces": [{"skin": "Body_Whites/Body_Whites"}]},
        {"id": "tdl_hair_front_26_color", "pieces": [{"skin": "Hair_Front/Hair_Front_26_Color"}]},
        {"id": "tdl_mouth_18", "pieces": [{"skin": "Mouth/Mouth_18"}]},
        {"id": "tdl_eyebrows_19_color", "pieces": [{"skin": "Eyebrows/Eyebrows_19_Color"}]},
        # roupa: sem campo "skin" no manifesto real (vem de outra fonte, T034), nunca deve casar por nome.
        {"id": "tdl_shirt_1", "pieces": [{"template": "Templates/T_Torso_1"}]},
    ]
}

PREMADE_SKINS = [
    {"CategoryType": 7, "SkinName": "Hair_Front/Hair_Front_26_Color"},
    {"CategoryType": 11, "SkinName": "Mouth/Mouth_18"},
    {"CategoryType": 3, "SkinName": "Eyebrows/Eyebrows_19_Color"},
    {"CategoryType": 13, "SkinName": "Shirt/Shirt_12"},  # nao resolvivel por nome; deve ficar de fora
    {"CategoryType": 14, "SkinName": "Body_Whites/Body_Whites"},  # __body nunca entra no look por campo
]


class SkinIndex(unittest.TestCase):
    def test_indexes_each_non_body_piece_skin_to_its_item_id(self):
        idx = akl.index_manifest_skins(MANIFEST)
        self.assertEqual(idx["Hair_Front/Hair_Front_26_Color"], "tdl_hair_front_26_color")
        self.assertEqual(idx["Mouth/Mouth_18"], "tdl_mouth_18")
        self.assertEqual(idx["Eyebrows/Eyebrows_19_Color"], "tdl_eyebrows_19_color")

    def test_body_piece_is_never_indexed(self):
        idx = akl.index_manifest_skins(MANIFEST)
        self.assertNotIn("Body_Whites/Body_Whites", idx)

    def test_item_without_skin_field_is_never_indexed(self):
        idx = akl.index_manifest_skins(MANIFEST)
        self.assertNotIn("tdl_shirt_1", idx.values())


class ResolveFaceLook(unittest.TestCase):
    def test_resolves_hair_mouth_eyebrows_by_exact_skin_name(self):
        idx = akl.index_manifest_skins(MANIFEST)
        look = akl.resolve_face_look(PREMADE_SKINS, idx)
        self.assertEqual(look["Hair"], "tdl_hair_front_26_color")
        self.assertEqual(look["Mouth"], "tdl_mouth_18")
        self.assertEqual(look["Eyebrows"], "tdl_eyebrows_19_color")

    def test_unresolved_categories_stay_none_not_invented(self):
        idx = akl.index_manifest_skins(MANIFEST)
        look = akl.resolve_face_look(PREMADE_SKINS, idx)
        for field in ("HairBack", "Shirt", "Bottom", "Shoes", "Accessory", "Hat", "Jacket"):
            self.assertEqual(look[field], "none", field)

    def test_no_matching_skins_at_all_returns_all_none(self):
        idx = akl.index_manifest_skins(MANIFEST)
        look = akl.resolve_face_look([{"CategoryType": 99, "SkinName": "Unknown/Thing"}], idx)
        self.assertTrue(all(v == "none" for v in look.values()))


if __name__ == "__main__":
    unittest.main()
