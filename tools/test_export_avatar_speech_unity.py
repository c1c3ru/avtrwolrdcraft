import json
import unittest
from pathlib import Path

from export_avatar_speech_unity import unity_catalog
from parse_avatar_speech import parse_speech_csv
from test_parse_avatar_speech import SAMPLE

ROOT = Path(__file__).resolve().parent.parent


class UnitySpeechExport(unittest.TestCase):
    def test_empty_runtime_groups_are_not_invented_and_indonesian_preserves_id(self):
        result = unity_catalog(parse_speech_csv(SAMPLE))
        self.assertEqual([(x["category"], x["subcategory"]) for x in result["groups"]],
                         [("Statement", "Greeting"), ("Navigation", "General")])
        phrase = result["groups"][0]["phrases"][0]
        self.assertEqual(phrase["id"], "Statement/Greeting/1")
        self.assertEqual(phrase["indonesian"], "Halo!")
        self.assertEqual(phrase["animationName"], "Track_A/Wave")

    def test_versioned_resource_matches_recovered_catalog(self):
        original = ROOT / "out/recon/avatar_speech/character.json"
        resource = ROOT / "client/AvatarWorldClient/Assets/Resources/AvatarSpeech/character.json"
        expected = unity_catalog(json.loads(original.read_text(encoding="utf-8")))
        actual = json.loads(resource.read_text(encoding="utf-8"))
        self.assertEqual(actual, expected)
        identities = [p["id"] for g in actual["groups"] for p in g["phrases"]]
        self.assertEqual(len(identities), 274)
        self.assertEqual(len(set(identities)), len(identities))
