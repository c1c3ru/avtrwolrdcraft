"""Pairing of `_ST` (second texture) pieces with the base piece of clothing-manifest items."""
import unittest

import avatar_second_textures as st

ROWS = [
    {"path": "sutsystem/skins/character/accessories/accessories_face/accessories_face_glasses/glasses_9_color/glasses_5", "path_id": 10},
    {"path": "sutsystem/skins/character/accessories/accessories_face/accessories_face_glasses/glasses_9_color/glasses_5_st", "path_id": 11},
    {"path": "sutsystem/skins/character/accessories/accessories_face/accessories_face_glasses/glasses_9_color/glasses_5_st", "path_id": 12},
    {"path": "sutsystem/skins/character/bottom/bottom_special/bottom_special_7_color/b_pelvis_st", "path_id": 20},
    {"path": "sutsystem/skins/character/bottom/bottom_special/bottom_special_8_color/b_pelvis_st", "path_id": 30},
    {"path": "sutsystem/skins/character/bottom/bottom_special/bottom_special_8_color/b_pelvis_st", "path_id": 31},
]
TEX = {"Glasses_5_ST_11.png", "B_Pelvis_ST_20.png", "B_Pelvis_ST_30.png", "B_Pelvis_ST_31.png"}
ITEMS = [
    {"id": "glasses_9_color", "pieces": [{"template": "Templates/Glasses_5", "file": "glasses_5__10.png"}]},
    {"id": "bottom_special_7_color", "pieces": [{"template": "Templates/Other", "file": "other__1.png"}]},
    {"id": "bottom_special_8_color", "pieces": [{"template": "Templates/B_Pelvis", "file": "b_pelvis__5.png"}]},
    {"id": "shirt_1", "pieces": [{"template": "Templates/T_Arm_L_1", "file": "t_arm_l_1__1.png"}]},
]


class SecondTexturePlanTests(unittest.TestCase):
    def test_pairs_st_with_base_piece_by_template(self):
        plan, skipped = st.plan(ROWS, TEX, ITEMS)
        self.assertEqual(plan, {("glasses_9_color", "Templates/Glasses_5"): ("Glasses_5_ST_11.png", "glasses_5_st__11.png")})
        reasons = {(s["item"], s["piece"]): s["reason"] for s in skipped}
        self.assertEqual(reasons[("bottom_special_7_color", "b_pelvis_st")], "base piece not in manifest item")
        self.assertEqual(reasons[("bottom_special_8_color", "b_pelvis_st")], "2 texture candidates")

    def test_apply_is_idempotent_and_only_touches_planned_pieces(self):
        plan, _ = st.plan(ROWS, TEX, ITEMS)
        items = [dict(it, pieces=[dict(p) for p in it["pieces"]]) for it in ITEMS]
        self.assertEqual(st.apply(items, plan), 1)
        self.assertEqual(items[0]["pieces"][0]["second"], "glasses_5_st__11.png")
        self.assertEqual(st.apply(items, plan), 0)
        self.assertNotIn("second", items[3]["pieces"][0])


if __name__ == "__main__":
    unittest.main()
