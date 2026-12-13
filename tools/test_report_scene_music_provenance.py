import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import report_scene_music_provenance as rsmp


class Build(unittest.TestCase):
    def test_counts_sources_and_flags_without_provenance(self):
        results = {
            "a": {"source": "level_speaker", "level": "level1", "speakers": ["x"]},
            "b": {"source": None, "level": "level2", "reason": "sem caixa", "speakers": []},
        }
        report = rsmp.build(results)
        self.assertEqual(report["total_interiors"], 2)
        self.assertEqual(report["by_source"], {"level_speaker": 1, "None": 1})
        self.assertEqual(report["without_provenance"],
                          [{"key": "b", "level": "level2", "reason": "sem caixa",
                            "corroborated_no_audio_component": True}])

    def test_speakers_present_without_source_is_flagged_as_uncorroborated(self):
        results = {"c": {"source": None, "level": "level3", "reason": "sem caixa",
                          "speakers": [{"component": "LevelPlaySound"}]}}
        report = rsmp.build(results)
        self.assertEqual(report["without_provenance"][0]["corroborated_no_audio_component"], False)

    def test_entries_with_a_source_are_excluded_from_without_provenance(self):
        results = {"a": {"source": "building_name", "level": "level9", "speakers": []}}
        report = rsmp.build(results)
        self.assertEqual(report["without_provenance"], [])


class RealInteriorsData(unittest.TestCase):
    """Pins the provenance report against the 58 real committed *_music.json files."""

    def test_matches_the_44_13_1_split_found_by_static_analysis(self):
        results = rsmp.load_all()
        self.assertEqual(len(results), 58)
        report = rsmp.build(results)
        self.assertEqual(report["total_interiors"], 58)
        self.assertEqual(report["by_source"], {"level_speaker": 44, "None": 13, "level_speaker_cycle": 1})
        self.assertEqual(len(report["without_provenance"]), 13)
        self.assertTrue(all(r["corroborated_no_audio_component"] for r in report["without_provenance"]))
        keys = {r["key"] for r in report["without_provenance"]}
        self.assertIn("cabin", keys)
        self.assertIn("family_house_t1s1", keys)

    def test_output_file_matches_a_fresh_run(self):
        saved = json.loads((rsmp.ROOT / "out/recon/scene_music_provenance.json").read_text())
        fresh = rsmp.build(rsmp.load_all())
        self.assertEqual(saved, fresh)


if __name__ == "__main__":
    unittest.main()
