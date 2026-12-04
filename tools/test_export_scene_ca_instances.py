import json, sys, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import export_scene_ca_instances as eca

LINKS = {
    "assets": [
        {
            "kind": "data",
            "name": "LevelCAHatItemHandler",
            "spine_type": 1,
            "users": [
                {"class": "Game.Level.ContextualAnimation.LevelCAClothingItemHandlerWithData",
                 "file": "level15", "path_id": 4886, "field": "Data"},
                {"class": "Game.Level.ContextualAnimation.LevelCAClothingItemHandlerWithData",
                 "file": "level15", "path_id": 4887, "field": "Data"},
                {"class": "Game.Level.ContextualAnimation.LevelCAClothingItemHandlerWithData",
                 "file": "level33", "path_id": 999, "field": "Data"},
            ],
        },
        {
            "kind": "reaction",  # reacoes nao sao instancias de handler de item; nunca entram aqui
            "name": "SomeReaction",
            "users": [{"class": "X", "file": "level15", "path_id": 1}],
        },
    ]
}


class ResolvedInstancesForLevel(unittest.TestCase):
    def test_collects_unique_catalog_names_for_the_given_level(self):
        names = eca.resolved_names_for_level(LINKS, "level15")
        self.assertEqual(names, [{"catalogName": "LevelCAHatItemHandler", "spineType": 1, "count": 2}])

    def test_level_with_no_matches_returns_empty(self):
        self.assertEqual(eca.resolved_names_for_level(LINKS, "level999"), [])

    def test_reaction_assets_are_never_included(self):
        names = eca.resolved_names_for_level(LINKS, "level15")
        self.assertTrue(all(n["catalogName"] != "SomeReaction" for n in names))

    def test_other_level_only_sees_its_own_instance(self):
        names = eca.resolved_names_for_level(LINKS, "level33")
        self.assertEqual(names, [{"catalogName": "LevelCAHatItemHandler", "spineType": 1, "count": 1}])


ANIMATIONS = ["CA/Cashier/Greet_Customer", "CA/Cashier/Typing_Expert", "CA/Drinking_Fountain/Drink"]


class InferredFoldersForLevel(unittest.TestCase):
    def test_matches_a_class_to_its_real_folder_with_real_animations(self):
        folder_index = eca.cfm.build_folder_index(ANIMATIONS)
        counts = {"Game.Level.ContextualAnimation.LevelCACashierDropAreaHandler": 2}
        out = eca.inferred_folders_for_level(counts, folder_index, ANIMATIONS)
        self.assertEqual(out, [{
            "className": "Game.Level.ContextualAnimation.LevelCACashierDropAreaHandler",
            "folderName": "Cashier",
            "animations": ["Greet_Customer", "Typing_Expert"],
            "count": 2,
        }])

    def test_unmatched_class_is_skipped_not_guessed(self):
        folder_index = eca.cfm.build_folder_index(ANIMATIONS)
        counts = {"Game.Level.ContextualAnimation.LevelCATotallyUnknownDropAreaHandler": 1}
        self.assertEqual(eca.inferred_folders_for_level(counts, folder_index, ANIMATIONS), [])

    def test_empty_counts_returns_empty(self):
        folder_index = eca.cfm.build_folder_index(ANIMATIONS)
        self.assertEqual(eca.inferred_folders_for_level({}, folder_index, ANIMATIONS), [])


CAT_ANIMS = ["Shower/Playing_In_Puddle", "Food_Bowl/Bowl_Drinking", "Pool/Chilling"]
ADULT_ANIMS = ["CA/Cashier/Point_Up_Talking", "CA/Cashier/Greet_Customer", "CA/Pool/Chilling"]
SKELETONS = {1: ADULT_ANIMS, 3: CAT_ANIMS}
CAT_PUDDLE = {
    "class": "LevelCACatPuddleDropAreaHandler",
    "folder": {"vaddr": "0x1f3a8a0", "literal": "Pool", "gotSlot": "0x41c1038"},
    "spineType": {"vaddr": "0x1f3aa04", "value": 3},
    "configs": {"vaddr": "0x1f3aa0c", "items": [
        {"name": "Playing_In_Puddle", "folderNameOverride": "Shower", "isNameFullAnimationName": False},
        {"name": "Bowl_Drinking", "folderNameOverride": "Food_Bowl", "isNameFullAnimationName": False}]},
}
POINT_UP = {
    "class": "LevelCAPointUpTalkingDropAreaHandler",
    "folder": {"vaddr": "0x1f59f6c", "literal": "Cashier", "gotSlot": "0x0"},
    "spineType": {"vaddr": "0x1f59fac", "value": 1},
    "configs": {"vaddr": "0x1f59fb4", "items": [{"name": "Point_Up_Talking", "isNameFullAnimationName": False}]},
}
FQ = "Game.Level.ContextualAnimation."


class SourcedFoldersFromBytes(unittest.TestCase):
    def test_promotes_class_whose_byte_configs_all_exist_in_its_spine_skeleton(self):
        out = eca.sourced_folders_for_level({FQ + "LevelCACatPuddleDropAreaHandler": 4},
                                            {"LevelCACatPuddleDropAreaHandler": CAT_PUDDLE}, SKELETONS)
        self.assertEqual(out, [{
            "className": FQ + "LevelCACatPuddleDropAreaHandler", "folderName": "Pool", "spineType": 3,
            "configs": [{"name": "Playing_In_Puddle", "folder": "Shower", "animation": "Shower/Playing_In_Puddle"},
                        {"name": "Bowl_Drinking", "folder": "Food_Bowl", "animation": "Food_Bowl/Bowl_Drinking"}],
            "count": 4, "status": "sourced",
            "evidence": {"getFolderName": "0x1f3a8a0", "getSpineType": "0x1f3aa04", "ctor": "0x1f3aa0c"},
        }])

    def test_alternate_idle_is_kept_when_it_exists_in_the_skeleton(self):
        rec = json.loads(json.dumps(CAT_PUDDLE))
        rec["configs"]["items"][0]["alternateIdleAnimation"] = "Pool/Chilling"
        out = eca.sourced_folders_for_level({FQ + "LevelCACatPuddleDropAreaHandler": 1},
                                            {"LevelCACatPuddleDropAreaHandler": rec}, SKELETONS)
        self.assertEqual(out[0]["configs"][0]["alternateIdleAnimation"], "Pool/Chilling")

    def test_adult_skeleton_uses_ca_prefix(self):
        out = eca.sourced_folders_for_level({FQ + "LevelCAPointUpTalkingDropAreaHandler": 1},
                                            {"LevelCAPointUpTalkingDropAreaHandler": POINT_UP}, SKELETONS)
        self.assertEqual(out[0]["configs"][0]["animation"], "CA/Cashier/Point_Up_Talking")

    def test_wrong_spine_skeleton_is_not_promoted(self):
        rec = json.loads(json.dumps(CAT_PUDDLE))
        rec["spineType"]["value"] = 1  # adulto não tem CA/Shower/Playing_In_Puddle
        out = eca.sourced_folders_for_level({FQ + "LevelCACatPuddleDropAreaHandler": 1},
                                            {"LevelCACatPuddleDropAreaHandler": rec}, SKELETONS)
        self.assertEqual(out, [])

    def test_refused_or_incomplete_record_is_not_promoted(self):
        for mutate in (lambda r: r.update(refused=["GetSpineType: x"]), lambda r: r.pop("spineType"),
                       lambda r: r["configs"]["items"][0].update(opaque=True),
                       lambda r: r["configs"]["items"][0].update(untracked=["preAnimation"]),
                       lambda r: r["configs"]["items"][0].update(alternateIdleAnimation="Shower/Nao_Existe"),
                       lambda r: r["configs"].update(items=[])):
            rec = json.loads(json.dumps(CAT_PUDDLE))
            mutate(rec)
            self.assertEqual(eca.sourced_folders_for_level({FQ + "LevelCACatPuddleDropAreaHandler": 1},
                                                           {"LevelCACatPuddleDropAreaHandler": rec}, SKELETONS), [])

    def test_sourced_class_is_dropped_from_inferred(self):
        counts = {FQ + "LevelCACashierDropAreaHandler": 1, FQ + "LevelCAPointUpTalkingDropAreaHandler": 1}
        rest = eca.without_sourced(counts, [{"className": FQ + "LevelCAPointUpTalkingDropAreaHandler"}])
        self.assertEqual(rest, {FQ + "LevelCACashierDropAreaHandler": 1})


TWENTY_EIGHT = [f"LevelCA{n}DropAreaHandler" for n in (
    "BabyStorller Barre BrouchureStand BusStation CEOOffice CashierWithoutAMachine CatPuddle "
    "CatScratchTower CatTower CypherCircle DJTable DogPuddle Fountain FreeStyleCrowd HandSanitizer "
    "HipHopBarre KawaiiBear KawaiiShopBrandPhotoBooth PlayFountain PlayFountainToddler Podium "
    "PointUpTalking ProjectorScreen SandBoxToddler SchoolEntrance ShoeShopBrandPhotoBooth "
    "ToddlerKidsRider YogaBouncingChair").split()]


class RealEvidenceAndSkeletons(unittest.TestCase):
    """Dado real (evidência comitada + esqueletos reais). Ausente = falha, não skip."""

    @classmethod
    def setUpClass(cls):
        cls.evidence = eca.load_bytes_evidence()
        cls.skeletons = eca.load_skeletons_by_spine_type()

    def test_all_28_without_name_match_are_sourced_and_pet_in_a_box_is_not(self):
        self.assertEqual(len(TWENTY_EIGHT), 28)
        counts = {FQ + c: 1 for c in TWENTY_EIGHT + ["LevelCAPetInABoxDropAreaHandler", "LevelCADogInABoxDropAreaHandler"]}
        out = eca.sourced_folders_for_level(counts, self.evidence, self.skeletons)
        self.assertEqual(sorted(o["className"][len(FQ):] for o in out), sorted(TWENTY_EIGHT))

    def test_cat_puddle_real_resolution(self):
        out = eca.sourced_folders_for_level({FQ + "LevelCACatPuddleDropAreaHandler": 1}, self.evidence, self.skeletons)
        self.assertEqual([c["animation"] for c in out[0]["configs"]],
                         ["Shower/Playing_In_Puddle", "Food_Bowl/Bowl_Drinking"])

    def test_exported_interior_carries_sourced_folders(self):
        path = eca.ROOT / "client/AvatarWorldClient/Assets/Resources/Interiors/jellybean_street/jellybean_street_ca.json"
        data = json.loads(path.read_text())
        names = {e["className"][len(FQ):]: e for e in data["sourcedFolders"]}
        cat = names["LevelCACatPuddleDropAreaHandler"]
        self.assertEqual((cat["folderName"], cat["spineType"], cat["count"], cat["status"]), ("Pool", 3, 18, "sourced"))
        self.assertNotIn("LevelCACatPuddleDropAreaHandler",
                         {e["className"][len(FQ):] for e in data["inferredFolders"]})

    def test_byte_evidence_overrides_a_wrong_name_guess(self):
        out = eca.sourced_folders_for_level({FQ + "LevelCAYogaMatDropAreaHandler": 1}, self.evidence, self.skeletons)
        self.assertEqual((out[0]["folderName"], out[0]["spineType"]), ("Yoga_Exercises", 1))
        self.assertEqual(eca.without_sourced({FQ + "LevelCAYogaMatDropAreaHandler": 1}, out), {})


if __name__ == "__main__":
    unittest.main()
