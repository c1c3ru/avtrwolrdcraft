import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import export_scene_music as esm


class LoadMusicNames(unittest.TestCase):
    def test_returns_only_music_category_names(self):
        names = esm.load_music_names()
        self.assertIn("Garage_Loop", names)
        self.assertNotIn("Library_ButtonClick", names)  # categoria "Sound", nao "Music"

    def test_has_no_duplicate_free_real_count(self):
        names = esm.load_music_names()
        self.assertGreater(len(names), 100)  # catalogo real tem 174


if __name__ == "__main__":
    unittest.main()
