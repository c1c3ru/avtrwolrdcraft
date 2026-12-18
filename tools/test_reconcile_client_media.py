import unittest

import reconcile_client_media as t


def spine(folder, renderable=True, pages=1):
    return {"folder": folder, "renderable": renderable, "pages": pages}


class MediaAuditTests(unittest.TestCase):
    def run_audit(self, audio, rows, resources, other=()):
        return t.audit({"entries": [{"resourcePath": p} for p in audio]},
                       {"skeletons": rows},
                       [t.RESOURCES + p for p in resources] + list(other))

    def test_matched_assets_and_video_extension(self):
        report = self.run_audit(["Sound/music"], [spine("Hero")],
                                ["Sound/music.ogg", "Spine/Hero/Hero.skel.bytes",
                                 "Spine/Hero/Hero.atlas.txt", "Spine/Hero/Page.png"],
                                [t.ASSETS + "/intro.MP4", t.ASSETS + "/intro.MP4.meta"])
        self.assertEqual(report["findings"], {})
        self.assertEqual(report["video_paths_by_extension"], [t.ASSETS + "/intro.MP4"])

    def test_missing_and_ambiguous_assets_are_distinguished(self):
        report = self.run_audit(["Sound/missing", "Sound/two", "../bad"],
                                [spine("Hero"), spine("NoAtlas", False, 0)],
                                ["Sound/two.ogg", "Sound/two.wav",
                                 "Spine/NoAtlas/NoAtlas.skel.bytes",
                                 "Spine/Hero/nested/other.png"])
        self.assertEqual(report["findings"], {
            "audio_missing": ["Sound/missing"], "audio_ambiguous": ["Sound/two"],
            "invalid_path": [2], "spine_missing_skeleton": ["Hero"],
            "spine_missing_atlas": ["Hero"],
            "spine_png_count_differs": [{"folder": "Hero", "declared": 1, "tracked_png": 0}],
        })
        self.assertEqual(report["spine_renderable_rows"], 1)
