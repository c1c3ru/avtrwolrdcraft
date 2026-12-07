import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import classify_t015_objects as classify


def _mb(qualified_type):
    return {"unity_type": "MonoBehaviour", "qualified_type": qualified_type}


class ClassifyObject(unittest.TestCase):
    def setUp(self):
        self.rules = {
            "Game.Level.Foo": "gameplay_logic",
            "PWC.Level.Maker.SomeButton": "gameplay_ui",
            "UnityEngine.UI.Image": "ui_infrastructure",
            "PWC.LightSystem.LitSpriteRenderer": "auxiliary_data",
        }

    def test_no_monobehaviour_is_auxiliary_data(self):
        obj = {"components": [{"unity_type": "Transform"}]}
        result = classify.classify_object(obj, self.rules)
        self.assertEqual(result["category"], "auxiliary_data")

    def test_single_known_script_uses_its_category(self):
        obj = {"components": [_mb("UnityEngine.UI.Image")]}
        result = classify.classify_object(obj, self.rules)
        self.assertEqual(result["category"], "ui_infrastructure")

    def test_feature_logic_wins_over_incidental_lit_marker(self):
        obj = {"components": [_mb("Game.Level.Foo"), _mb("PWC.LightSystem.LitSpriteRenderer")]}
        result = classify.classify_object(obj, self.rules)
        self.assertEqual(result["category"], "gameplay_logic")
        self.assertIn("Game.Level.Foo", result["rationale"])

    def test_feature_ui_wins_over_generic_ui_infrastructure(self):
        obj = {"components": [_mb("PWC.Level.Maker.SomeButton"), _mb("UnityEngine.UI.Image")]}
        result = classify.classify_object(obj, self.rules)
        self.assertEqual(result["category"], "gameplay_ui")

    def test_unknown_script_returns_none(self):
        obj = {"components": [_mb("Some.Brand.New.FeatureClass")]}
        self.assertIsNone(classify.classify_object(obj, self.rules))

    def test_unknown_script_returns_none_even_alongside_known_script(self):
        obj = {"components": [_mb("Game.Level.Foo"), _mb("Some.Brand.New.FeatureClass")]}
        self.assertIsNone(classify.classify_object(obj, self.rules))


class ClassifyScene(unittest.TestCase):
    def test_splits_resolved_objects_from_unresolved_script_types(self):
        rules = {"UnityEngine.UI.Image": "ui_infrastructure"}
        objects = [
            {"id": 1, "components": [_mb("UnityEngine.UI.Image")]},
            {"id": 2, "components": [_mb("New.Unseen.Script")]},
        ]
        classified, unresolved = classify.classify_scene(objects, rules)
        self.assertEqual(classified[0]["classification"]["category"], "ui_infrastructure")
        self.assertNotIn("classification", classified[1])
        self.assertEqual(unresolved, {"New.Unseen.Script"})


class BuildRules(unittest.TestCase):
    def test_object_category_reads_dict_and_string_forms(self):
        import build_t015_classification_rules as builder
        self.assertEqual(builder.object_category({"classification": {"category": "gameplay_logic"}}),
                          "gameplay_logic")
        self.assertEqual(builder.object_category({"classification": "auxiliary_data"}), "auxiliary_data")
        self.assertIsNone(builder.object_category({"classification": {}}))

    def test_build_rules_picks_majority_category(self):
        import build_t015_classification_rules as builder
        objects = [
            {"classification": "gameplay_ui", "components": [_mb("Foo.Bar")]},
            {"classification": "gameplay_ui", "components": [_mb("Foo.Bar")]},
            {"classification": "gameplay_logic", "components": [_mb("Foo.Bar")]},
        ]
        rules = builder.build_rules(objects)
        self.assertEqual(rules["Foo.Bar"]["category"], "gameplay_ui")
        self.assertEqual(rules["Foo.Bar"]["total_seen"], 3)
        self.assertAlmostEqual(rules["Foo.Bar"]["purity"], 2 / 3, places=2)


if __name__ == "__main__":
    unittest.main()
