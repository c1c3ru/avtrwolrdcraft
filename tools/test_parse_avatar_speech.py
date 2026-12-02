import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import parse_avatar_speech as pas

SAMPLE = (
    ",#Texts-Start,en-English,id-Indonesian,pt-Portuguese,es-Spanish,#Texts-End,Animations\n"
    "-Statement,,,,,,,\n"
    "Greeting,,Hello!,Halo!,Olá!,¡Hola!,,Track_A/Wave\n"
    ",,Yo!,Yo!,Yo!,¡Yo!,,Track_A/Wave\n"
    "-Navigation,,,,,,,\n"
    "General,,Let's go&#44 ok?,Ayo&#44 ok?,Vamos&#44 ok?,Vamos&#44 ¿ok?,,Track_B/General\n"
    "-Meta,,,,,,,\n"
    "Recent,,,,,,,\n"
)


class ParseSpeechCsv(unittest.TestCase):
    def test_counts_categories_and_languages(self):
        data = pas.parse_speech_csv(SAMPLE)
        self.assertEqual(set(data["categories"]), {"Statement", "Navigation", "Meta"})
        self.assertEqual(data["availableLanguages"], ["en", "id", "pt", "es"])

    def test_groups_continuation_rows_under_same_subcategory(self):
        data = pas.parse_speech_csv(SAMPLE)
        greeting = data["categories"]["Statement"]["Greeting"]
        self.assertEqual(len(greeting), 2)
        self.assertEqual(greeting[0]["texts"]["en"], "Hello!")
        self.assertEqual(greeting[1]["texts"]["en"], "Yo!")

    def test_decodes_html_entities(self):
        data = pas.parse_speech_csv(SAMPLE)
        item = data["categories"]["Navigation"]["General"][0]
        self.assertEqual(item["texts"]["en"], "Let's go, ok?")
        self.assertEqual(item["texts"]["es"], "Vamos, ¿ok?")

    def test_assigns_ids_scoped_per_subcategory(self):
        data = pas.parse_speech_csv(SAMPLE)
        greeting = data["categories"]["Statement"]["Greeting"]
        self.assertEqual(greeting[0]["id"], "Statement/Greeting/1")
        self.assertEqual(greeting[1]["id"], "Statement/Greeting/2")

    def test_captures_animation_name(self):
        data = pas.parse_speech_csv(SAMPLE)
        self.assertEqual(data["categories"]["Statement"]["Greeting"][0]["animationName"], "Track_A/Wave")

    def test_empty_subcategory_with_no_rows_stays_empty(self):
        data = pas.parse_speech_csv(SAMPLE)
        self.assertEqual(data["categories"]["Meta"]["Recent"], [])


if __name__ == "__main__":
    unittest.main()
