"""T019 must reject internally consistent-looking but false denominators."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest

import reconcile_data_inventory as subject

ROOT = Path(__file__).resolve().parents[1]
SPEECH = Path("out/recon/avatar_speech/character.json")


class EvidenceConsistencyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        paths = [subject.BASELINE, SPEECH, *(
            Path("reports/recon") / (name + ".json")
            for name, _, _ in subject.CONTRACTS.values()),
            *(subject.LOCALE / name for name in (
                "core_text_en.json", "country_supported_languages.json",
                "speech_vs_framework_languages.json"))]
        for path in paths:
            target = self.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, target)

    def change(self, path, edit):
        path = self.root / path
        data = json.loads(path.read_text(encoding="utf-8"))
        edit(data)
        path.write_text(json.dumps(data), encoding="utf-8")

    def test_remote_fields_cannot_be_overcounted(self):
        self.change("reports/recon/remote_config_contract.json",
                    lambda data: data["counts"].update(fields=46))
        with self.assertRaisesRegex(ValueError, "remote_config.*fields"):
            subject.inventory(self.root)

    def test_world_maker_prefix_count_must_match(self):
        self.change("reports/recon/world_maker_data_contract.json",
                    lambda data: data["save_keys"].pop())
        with self.assertRaisesRegex(ValueError, "world_maker.*save_keys"):
            subject.inventory(self.root)

    def test_payload_fields_cannot_be_overcounted(self):
        self.change("reports/recon/persistent_data_schema.json",
                    lambda data: data["counts"].update(payload_fields=221))
        with self.assertRaisesRegex(ValueError, "persistent_data.*payload_fields"):
            subject.inventory(self.root)

    def test_converter_fields_cannot_be_overcounted(self):
        self.change("reports/recon/json_converter_contract.json",
                    lambda data: data["counts"].update(fields=11))
        with self.assertRaisesRegex(ValueError, "json_converters.*fields"):
            subject.inventory(self.root)

    def test_comparison_cannot_invert_supported_language(self):
        self.change(subject.LOCALE / "speech_vs_framework_languages.json",
                    lambda data: data.update(covered_by_framework=["en", "pt", "id"],
                                             uncovered_by_framework=["es"]))
        with self.assertRaisesRegex(ValueError, "localization"):
            subject.inventory(self.root)

    def test_comparison_cannot_omit_a_speech_language(self):
        self.change(subject.LOCALE / "speech_vs_framework_languages.json",
                    lambda data: data.update(speech_languages=["en", "pt", "es"],
                                             uncovered_by_framework=[]))
        with self.assertRaisesRegex(ValueError, "localization"):
            subject.inventory(self.root)

    def test_report_pins_speech_language_source(self):
        loc = subject.inventory(self.root)["domains"]["localization"]
        self.assertIn(SPEECH.as_posix(), [row["path"] for row in loc["sources"]])


if __name__ == "__main__":
    unittest.main()
