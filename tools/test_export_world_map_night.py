"""Exercise the world exporter with synthetic Unity reader objects, no asset files."""
import contextlib
import gzip
import importlib.util
import io
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch


EXPORTER = Path(__file__).with_name("export_world_map.py")


class NightRendererFilterTests(unittest.TestCase):
    def export(self, *, level="level26", gid=520, go="Night_Cream_L17",
               renderer_id=2135, sprite_id=122036, sprite_source="resources.assets",
               file="resources_122036_Night_Cream_L17.png", active=True, enabled=True):
        assets = SimpleNamespace(name=level, externals=[SimpleNamespace(path=sprite_source)])

        def obj(kind, pid, data):
            return SimpleNamespace(assets_file=assets, path_id=pid, type=SimpleNamespace(name=kind),
                                   read_typetree=lambda: data)

        objects = [
            obj("GameObject", gid, {"m_IsActive": active, "m_Name": go}),
            obj("Transform", gid + 10000, {
                "m_GameObject": {"m_PathID": gid}, "m_Father": {"m_PathID": 0},
                "m_LocalPosition": {"x": 1, "y": 2, "z": 0},
                "m_LocalScale": {"x": 1, "y": 1, "z": 1},
                "m_LocalRotation": {"x": 0, "y": 0, "z": 0, "w": 1},
            }),
            obj("SpriteRenderer", renderer_id, {
                "m_GameObject": {"m_PathID": gid}, "m_Sprite": {"m_PathID": sprite_id, "m_FileID": 1},
                "m_Enabled": enabled, "m_Color": {"r": 1, "g": 1, "b": 1, "a": 1},
                "m_SortingOrder": 0, "m_FlipX": False, "m_FlipY": False,
                "m_DrawMode": 0, "m_Size": {"x": 1, "y": 1},
            }),
        ]
        reader = SimpleNamespace(load=lambda _: SimpleNamespace(objects=objects))
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("Spine.Unity.SkeletonDataAsset", "PWC.ColorByTimeOfDay"):
                with gzip.open(root / (name + ".jsonl.gz"), "wt"):
                    pass
            report = root / "report.json"
            report.write_text(json.dumps({"exported_sprites": [{
                "file": file, "size": [100, 100],
                "source": {"file": sprite_source, "path_id": sprite_id},
            }]}), encoding="utf-8")
            output = root / "output.json"
            with patch.dict("sys.modules", {"UnityPy": reader}), contextlib.redirect_stdout(io.StringIO()):
                spec = importlib.util.spec_from_file_location("night_world_fixture", EXPORTER)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                module.main(["--level", level, "--scene-dir", str(root), "--mb", str(root),
                             "--report", str(report), "--output", str(output), "--externals"])
            return json.loads(output.read_text(encoding="utf-8"))

    def test_documented_pharmacy_renderer_is_kept(self):
        report = self.export()
        self.assertEqual([row["go_id"] for row in report["renderers"]], [520])
        self.assertEqual(report["renderers"][0]["sprite"], "resources_122036_Night_Cream_L17.png")
        self.assertNotIn("night variant (name heuristic)", report["skipped"])

    def test_identity_must_match_in_every_field(self):
        for changes in (
            {"level": "level27"}, {"gid": 521}, {"go": "Night_Cream_L17_other"},
            {"renderer_id": 2136}, {"sprite_id": 122037}, {"sprite_source": "sharedassets26.assets"},
            {"file": "resources_122036_Night_Cream_L17_NightVariant.png"},
        ):
            with self.subTest(changes=changes):
                report = self.export(**changes)
                self.assertEqual(report["renderers"], [])
                self.assertEqual(report["skipped"].get("night variant (name heuristic)"), 1)

    def test_genuine_night_variants_still_filtered_by_either_name(self):
        for changes in (
            {"go": "Shop_Night", "file": "day.png"},
            {"go": "Shop", "file": "Shop_Night.png"},
        ):
            with self.subTest(changes=changes):
                report = self.export(**changes)
                self.assertEqual(report["renderers"], [])
                self.assertEqual(report["skipped"].get("night variant (name heuristic)"), 1)

    def test_disabled_or_inactive_pharmacy_renderer_stays_excluded(self):
        for changes, reason in (({"enabled": False}, "renderer disabled"),
                                ({"active": False}, "inactive hierarchy")):
            with self.subTest(changes=changes):
                report = self.export(**changes)
                self.assertEqual(report["renderers"], [])
                self.assertEqual(report["skipped"].get(reason), 1)

    def test_unrelated_day_renderer_stays_included(self):
        report = self.export(go="Shop", file="day.png")
        self.assertEqual([row["go_id"] for row in report["renderers"]], [520])


if __name__ == "__main__":
    unittest.main()
