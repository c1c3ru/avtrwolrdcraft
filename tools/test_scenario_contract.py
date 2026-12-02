import copy, json, sys, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import scenario_contract as sc

MIN = {
    "version": 1,
    "scenario": "cabin",
    "source_level": 15,
    "avatars": [],
    "phone": {"apps": []},
    "speech": {"categories": []},
    "behavior": {"animations": []},
    "items": [],
    "music": {"itemSounds": []},
    "transitions": [],
}


def with_entry(section, **entry):
    c = copy.deepcopy(MIN)
    base = {"status": "unknown"}
    base.update(entry)
    if section == "avatars":
        c["avatars"] = [base]
    elif section == "items":
        c["items"] = [dict({"id": 1, "tipo": "prop", "handlers": [], "posicao": {"x": 0, "y": 0}}, **base)]
    elif section == "transitions":
        c["transitions"] = [base]
    elif section == "phone.apps":
        c["phone"]["apps"] = [dict({"name": "x"}, **base)]
    elif section == "speech.categories":
        c["speech"]["categories"] = [dict({"name": "x"}, **base)]
    elif section == "behavior.animations":
        c["behavior"]["animations"] = [dict({"name": "x"}, **base)]
    elif section == "music.itemSounds":
        c["music"]["itemSounds"] = [dict({"name": "x"}, **base)]
    return c


class Validate(unittest.TestCase):
    def test_minimal_contract_is_valid(self):
        self.assertEqual(sc.validate(MIN), [])

    def test_wrong_version_rejected(self):
        c = copy.deepcopy(MIN)
        c["version"] = 2
        self.assertTrue(any("version" in x for x in sc.validate(c)))

    def test_missing_scenario_rejected(self):
        c = copy.deepcopy(MIN)
        del c["scenario"]
        self.assertTrue(any("scenario" in x for x in sc.validate(c)))

    def test_unknown_top_level_key_rejected(self):
        c = copy.deepcopy(MIN)
        c["extra"] = 1
        self.assertTrue(any("extra" in x for x in sc.validate(c)))

    def test_entry_without_status_rejected(self):
        c = with_entry("items")
        del c["items"][0]["status"]
        self.assertTrue(any("status" in x for x in sc.validate(c)))

    def test_entry_with_bad_status_rejected(self):
        c = with_entry("items", status="confirmed")
        self.assertTrue(any("status" in x for x in sc.validate(c)))

    def test_item_missing_required_field_rejected(self):
        c = with_entry("items")
        del c["items"][0]["posicao"]
        self.assertTrue(any("posicao" in x for x in sc.validate(c)))

    def test_all_entry_kinds_accept_sourced_inferred_unknown(self):
        for section in ("avatars", "items", "transitions", "phone.apps", "speech.categories",
                        "behavior.animations", "music.itemSounds"):
            for status in ("sourced", "inferred", "unknown"):
                c = with_entry(section, status=status)
                self.assertEqual(sc.validate(c), [], f"{section}/{status}")


class DimensionReadiness(unittest.TestCase):
    def test_empty_dimension_is_unknown(self):
        r = sc.dimension_readiness(MIN)
        for dim in sc.DIMENSIONS:
            self.assertFalse(r[dim]["testable"])
            self.assertEqual(r[dim]["total"], 0)

    def test_all_unknown_entries_keep_dimension_untestable(self):
        c = with_entry("items", status="unknown")
        r = sc.dimension_readiness(c)
        self.assertFalse(r["D4"]["testable"])
        self.assertEqual(r["D4"]["total"], 1)
        self.assertEqual(r["D4"]["unknown"], 1)

    def test_one_sourced_entry_makes_dimension_testable(self):
        c = with_entry("items", status="sourced")
        r = sc.dimension_readiness(c)
        self.assertTrue(r["D4"]["testable"])

    def test_one_inferred_entry_makes_dimension_testable(self):
        c = with_entry("avatars", status="inferred")
        r = sc.dimension_readiness(c)
        self.assertTrue(r["D1"]["testable"])

    def test_phone_and_speech_share_dimension_with_behavior(self):
        c = with_entry("phone.apps", status="sourced")
        self.assertTrue(sc.dimension_readiness(c)["D2"]["testable"])
        c = with_entry("speech.categories", status="sourced")
        self.assertTrue(sc.dimension_readiness(c)["D3"]["testable"])
        c = with_entry("behavior.animations", status="sourced")
        self.assertTrue(sc.dimension_readiness(c)["D3"]["testable"])


if __name__ == "__main__":
    unittest.main()
