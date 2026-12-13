import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import classify_contextual_animation_catalog as ccac


def handler(name, spineType=1, boneName="", configs=None):
    return {"name": name, "spineType": spineType, "folderName": "", "boneName": boneName,
            "lockedAnimation": "", "isSingleCA": False, "dontApplyForceToSit": False,
            "configs": configs or []}


def config(name, preAnimation="", alternateIdleAnimation="", keepCurrentAnimation=False,
           isDisableOtherAnimations=False):
    return {"name": name, "folderNameOverride": "", "isNameFullAnimationName": False,
            "repetitions": 1, "trackIndex": 0, "alternateIdleAnimation": alternateIdleAnimation,
            "preAnimation": preAnimation, "keepCurrentAnimation": keepCurrentAnimation,
            "isDisableOtherAnimations": isDisableOtherAnimations, "ensureRequiredTextures": False}


class Classify(unittest.TestCase):
    def test_counts_object_binding_by_non_blank_bone_name(self):
        handlers = [handler("A", boneName="Hold_Point_L"), handler("B", boneName=" "), handler("C")]
        report = ccac.classify(handlers)
        self.assertEqual(report["object_interaction"]["handlers_with_bone_binding"], 1)
        self.assertEqual(report["object_interaction"]["bone_names"], ["Hold_Point_L"])

    def test_splits_eligibility_into_known_unextracted_and_placeholder(self):
        handlers = [handler("A", spineType=1), handler("B", spineType=4), handler("C", spineType=5),
                    handler("D", spineType=0)]
        report = ccac.classify(handlers)["eligibility"]
        self.assertEqual(report["known_skeleton"], {"Character": 1, "Dog": 1})
        self.assertEqual(report["unextracted_skeleton"], {"5": 1})
        self.assertEqual(report["empty_placeholder"], 1)

    def test_variants_are_handlers_with_more_than_one_config(self):
        handlers = [handler("A", configs=[config("x"), config("y")]), handler("B", configs=[config("z")])]
        report = ccac.classify(handlers)
        self.assertEqual(report["variants"]["handlers_with_multiple_configs"], 1)
        self.assertEqual(report["total_configs"], 3)

    def test_transitions_are_listed_by_handler_slash_config_label(self):
        handlers = [handler("Hall_Monitor", configs=[
            config("Hand_Whistle", preAnimation="Pre_X", alternateIdleAnimation="Idle_Y"),
            config("Zip_It", keepCurrentAnimation=True, isDisableOtherAnimations=True),
        ])]
        report = ccac.classify(handlers)["transitions"]
        self.assertEqual(report["preAnimation"], [("Hall_Monitor/Hand_Whistle", "Pre_X")])
        self.assertEqual(report["alternateIdleAnimation"], [("Hall_Monitor/Hand_Whistle", "Idle_Y")])
        self.assertEqual(report["keepCurrentAnimation"], ["Hall_Monitor/Zip_It"])
        self.assertEqual(report["isDisableOtherAnimations"], ["Hall_Monitor/Zip_It"])


class RealCatalogData(unittest.TestCase):
    """Pins the four-axis classification against the real committed ca-catalog.json."""

    def test_matches_the_counts_found_by_static_analysis(self):
        handlers = json.loads(ccac.CATALOG.read_text())["handlers"]
        self.assertEqual(len(handlers), 974)
        report = ccac.classify(handlers)

        self.assertEqual(report["total_configs"], 3150)
        self.assertEqual(report["object_interaction"]["handlers_with_bone_binding"], 487)
        self.assertIn("Hold_Point_L", report["object_interaction"]["bone_names"])
        self.assertIn("Cart", report["object_interaction"]["bone_names"])

        self.assertEqual(report["eligibility"]["known_skeleton"],
                          {"Character": 828, "Baby": 4, "Cat": 3, "Dog": 23, "Toddler": 86, "Horse": 3})
        self.assertEqual(report["eligibility"]["unextracted_skeleton"],
                          {"5": 8, "8": 7, "11": 7, "15": 2, "16": 1})
        self.assertEqual(report["eligibility"]["empty_placeholder"], 2)

        self.assertEqual(report["variants"]["handlers_with_multiple_configs"], 819)

        self.assertEqual(len(report["transitions"]["preAnimation"]), 1)
        self.assertEqual(len(report["transitions"]["alternateIdleAnimation"]), 21)
        self.assertEqual(len(report["transitions"]["keepCurrentAnimation"]), 6)
        self.assertEqual(len(report["transitions"]["isDisableOtherAnimations"]), 13)

    def test_output_file_matches_a_fresh_run(self):
        saved = json.loads((ccac.ROOT / "out/recon/contextual_animation_catalog_axes.json").read_text())
        handlers = json.loads(ccac.CATALOG.read_text())["handlers"]
        fresh = ccac.classify(handlers)
        # JSON round-trips tuples as 2-item lists; normalize before comparing.
        fresh["transitions"]["preAnimation"] = [list(x) for x in fresh["transitions"]["preAnimation"]]
        fresh["transitions"]["alternateIdleAnimation"] = [list(x) for x in fresh["transitions"]["alternateIdleAnimation"]]
        self.assertEqual(saved, fresh)


if __name__ == "__main__":
    unittest.main()
