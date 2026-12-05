import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import export_scene_music as esm
import scene_speaker_music as ssm

ROOT = Path(__file__).resolve().parent.parent
MB = ROOT / "out/mb"
CATALOG = ROOT / "client/AvatarWorldClient/Assets/Scripts/Core/World/InteriorCatalog.cs"
MUSIC = {"Bank_Loop", "Daycare_Loop", "Daycare_Loop_2", "Doctor_Office_Loop_1", "Doctor_Office_Loop_2", "Garage_Loop"}


def spk(sound="", names=(), on=False, starts=True, comp="LevelToggleableAudio"):
    return {"component": comp, "soundName": sound, "soundNames": list(names), "isOn": on,
            "selfStarts": starts, "path_id": 1}


class ResolveUnit(unittest.TestCase):
    def test_speaker_track_wins_over_building_name(self):
        r = ssm.resolve("L1", "Garage", {"L1": [spk("Bank_Loop", on=True)]}, MUSIC,
                        name_match=lambda b: "Garage_Loop")
        self.assertEqual((r["track"], r["source"], r["autoplay"]), ("Bank_Loop", "level_speaker", True))

    def test_speaker_off_by_default_does_not_autoplay(self):
        r = ssm.resolve("L1", "X", {"L1": [spk("Bank_Loop", on=False)]}, MUSIC)
        self.assertEqual(r["track"], "Bank_Loop")
        self.assertFalse(r["autoplay"])

    def test_stationary_item_never_autoplays_even_if_on(self):
        r = ssm.resolve("L1", "X", {"L1": [spk("Bank_Loop", on=True, starts=False)]}, MUSIC)
        self.assertFalse(r["autoplay"])

    def test_two_different_speaker_tracks_is_null_not_a_pick(self):
        r = ssm.resolve("L1", "X", {"L1": [spk("Bank_Loop"), spk("Garage_Loop")]}, MUSIC)
        self.assertIsNone(r["track"])
        self.assertIsNone(r["source"])
        self.assertEqual(r["candidates"], ["Bank_Loop", "Garage_Loop"])

    def test_non_music_speaker_sound_is_ignored(self):
        # TV / efeito (categoria SFX) nao e trilha de musica
        r = ssm.resolve("L1", "X", {"L1": [spk("Girls_Room_Dance_Carpet_Loop", on=True)]}, MUSIC)
        self.assertIsNone(r["track"])
        self.assertIsNone(r["source"])

    def test_building_name_only_used_without_speaker_music(self):
        r = ssm.resolve("L1", "Garage", {}, MUSIC, name_match=lambda b: "Garage_Loop")
        self.assertEqual((r["track"], r["source"]), ("Garage_Loop", "building_name"))

    def test_cycling_speaker_has_no_single_track(self):
        r = ssm.resolve("L1", "X", {"L1": [spk("", names=["Doctor_Office_Loop_1", "Doctor_Office_Loop_2"], on=True)]}, MUSIC)
        self.assertIsNone(r["track"])
        self.assertEqual(r["source"], "level_speaker_cycle")
        self.assertEqual(r["tracks"], ["Doctor_Office_Loop_1", "Doctor_Office_Loop_2"])
        self.assertFalse(r["autoplay"])


class ParseCatalog(unittest.TestCase):
    def test_parses_generated_line(self):
        line = '            { 14, "barbershop_t1s2" }, // Barbershop_T1S2 -> level10\n'
        self.assertEqual(ssm.parse_catalog(line), [("barbershop_t1s2", "Barbershop_T1S2", "level10")])

    def test_real_catalog_has_the_58_interiors(self):
        rows = ssm.parse_catalog(CATALOG.read_text())
        self.assertEqual(len(rows), 58)
        self.assertEqual(len({k for k, _, _ in rows}), 58)


class RealData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.speakers = ssm.load_speakers(MB)
        cls.music = set(esm.load_music_names())
        cls.results = esm.build_all(CATALOG.read_text(), MB)

    def test_missing_dump_dir_is_an_error_not_empty(self):
        with self.assertRaises(FileNotFoundError):
            ssm.load_speakers(MB / "nao_existe")

    def test_barbershop_variant_resolved_by_its_speaker(self):
        # nome do predio era ambiguo (Barbershop_Loop / Barbershop_Loop_2); a caixa da cena diz qual
        self.assertEqual(self.results["barbershop_t1s2"]["track"], "Barbershop_Loop")
        self.assertEqual(self.results["daycare_t1z2"]["track"], "Daycare_Loop")

    def test_previously_unmatched_resolved_by_speaker(self):
        r = self.results["hospital_t1s4"]
        self.assertEqual((r["track"], r["source"], r["level"]), ("Doctor_Office_Loop_1", "level_speaker", "level139"))
        self.assertEqual(self.results["fancyrestaurant_t1z3"]["track"], "Italian_Restaurant_Loop")

    def test_autoplay_flag_follows_serialized_isOn(self):
        self.assertTrue(self.results["ballet"]["autoplay"])  # _isOn=1
        self.assertFalse(self.results["garage"]["autoplay"])  # _isOn=0

    def test_weather_snow_theme_is_not_scene_music(self):
        # level5 so tem LevelPlaySound("Main_Theme_Snow_Loop") (clima) e item de clique: sem trilha
        r = self.results["family_house_t1s1"]
        self.assertIsNone(r["track"])
        self.assertIsNone(r["source"])

    def test_sfx_speaker_is_not_scene_music(self):
        # yoga: LevelToggleableAudioItemHandler("Yoga_Studio_Loop") e Sound/SFX/
        self.assertNotIn("Yoga_Studio_Loop", self.music)
        self.assertIsNone(self.results["yoga_build_t1s3"]["track"])

    def test_pharmacy_cycles_two_tracks(self):
        r = self.results["pharmacy_t1s2"]
        self.assertEqual(r["source"], "level_speaker_cycle")
        self.assertEqual(r["tracks"], ["Doctor_Office_Loop_1", "Doctor_Office_Loop_2"])

    def test_speaker_never_contradicts_old_building_name_match(self):
        import scene_music_match as smm
        idx = smm.build_music_index(sorted(self.music))
        for key, building, level in ssm.parse_catalog(CATALOG.read_text()):
            old = smm.match_music(building, idx)
            r = self.results[key]
            if old and r["source"] == "level_speaker":
                self.assertEqual(r["track"], old, key)

    def test_every_track_is_a_real_music_clip(self):
        for key, r in self.results.items():
            if r["track"]:
                self.assertIn(r["track"], self.music, key)


if __name__ == "__main__":
    unittest.main()
