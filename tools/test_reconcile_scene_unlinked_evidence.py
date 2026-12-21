import json
from pathlib import Path
import tempfile
import unittest

import reconcile_scene_unlinked_evidence as ev


def enum(name, members):
    body = "\n".join(f"\t{k} = {v}," for k, v in members.items())
    return f"namespace X;\n\npublic enum {name}\n{{\n{body}\n}}\n"


class ParserTests(unittest.TestCase):
    def test_enum_members(self):
        self.assertEqual(ev.parse_enum(enum("LevelType", {"A_L1": 1, "B_L2": 2}), "LevelType"),
                         {"A_L1": 1, "B_L2": 2})

    def test_enum_rejects_duplicates_and_absence(self):
        with self.assertRaises(ValueError):
            ev.parse_enum("public enum LevelType\n{\n\tA = 1,\n\tA = 2,\n}", "LevelType")
        with self.assertRaises(ValueError):
            ev.parse_enum(enum("Other", {"A": 1}), "LevelType")

    def test_string_constants_of_one_class_only(self):
        text = ('internal static class ScenesNames\n\t{\n\t\tpublic const string Home = "Home";\n'
                '\t}\n\tinternal static class WindowsNames\n\t{\n'
                '\t\tpublic const string SignIn = "SignIn";\n\t}\n')
        self.assertEqual(ev.parse_string_constants(text, "ScenesNames"), {"Home": "Home"})

    def test_map_building_base_strips_only_observed_decoration(self):
        self.assertEqual(ev.map_building_base("UGC_Convenience_Store_UC_T1"), "conveniencestore")
        self.assertEqual(ev.map_building_base("Car_Wash_UC_T1"), "carwash")
        self.assertIsNone(ev.map_building_base("Cabin_Z2B5"))

    def test_one_edit_apart(self):
        self.assertTrue(ev.one_edit_apart("GalxeHMLuniRoom_F2_L182", "GalxeHMLumiRoom_F2_L182"))
        self.assertFalse(ev.one_edit_apart("Dock_L134", "BeachDock_L94"))
        self.assertFalse(ev.one_edit_apart("Same", "Same"))


class EvidenceTests(unittest.TestCase):
    def row(self, name, level, base):
        return {"level_name": name, "level": level, "base": base}

    def test_readings(self):
        stems = {"Apt_F0_L1", "Apt_F2_L3", "LumiRoom_F2_L9", "BeachDock_L94"}
        levels = {"Apt_F1_L2": 2, "Burger_L5": 5, "LuniRoom_F2_L9": 9, "Dock_L134": 134}
        links = [{"link": "dock", "levelTypeName": "Dock_L134"}]
        cases = {
            ("Apt_F1_L2", "Apt"): "sibling_scenes_exist_this_name_absent",
            ("Burger_L5", "Burger"): "map_building_under_construction_without_scene",
            ("LuniRoom_F2_L9", "LuniRoom"): "one_letter_from_scene_with_same_level_suffix",
            ("Dock_L134", "Dock"): "no_scene_or_map_building_evidence",
        }
        for (name, base), reading in cases.items():
            with self.subTest(name=name):
                out = ev.name_evidence(self.row(name, levels[name], base), levels,
                                       {"Burger_L5": 7}, links, ["Burger_UC_T1"], stems)
                self.assertEqual(out["reading"], reading)
        dock = ev.name_evidence(self.row("Dock_L134", 134, "Dock"), levels, {}, links, [], stems)
        self.assertEqual(dock["deeplinks"], ["dock"])

    def test_level_type_value_must_agree(self):
        with self.assertRaises(ValueError):
            ev.name_evidence(self.row("A_L1", 2, "A"), {"A_L1": 1}, {}, [], [], set())

    def test_index_named_in_code_or_path_only(self):
        scene = {"build_index": 3, "path": "Assets/S/Home.unity", "path_category": "home_shell"}
        out = ev.index_evidence(scene, {"Home": 0}, {"Home": "Home"}, {})
        self.assertEqual(out["code_names_with_same_stem"],
                         ["PWC.SceneType", "PazuCore.Constants.ScenesNames"])
        scene = {"build_index": 0, "path": "Assets/S/PreStart.unity", "path_category": "x"}
        self.assertEqual(ev.index_evidence(scene, {}, {}, {})["reading"], "build_settings_path_only")


class RepositoryReportTests(unittest.TestCase):
    def test_versioned_report_is_reproducible(self):
        report = ev.ROOT / ev.OUTPUT
        self.assertEqual(ev.main(["--check", "--output", str(report)]), 0)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(data["summary"]["unlinked_level_type_names"], 7)
        self.assertEqual(data["summary"]["unlinked_build_indices"], 32)

    def test_stale_report_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            stale = Path(tmp) / "stale.json"
            stale.write_text("{}\n", encoding="utf-8")
            self.assertEqual(ev.main(["--check", "--output", str(stale)]), 1)


if __name__ == "__main__":
    unittest.main()
