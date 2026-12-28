import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import classify_npc_look_coverage as cnlc


def interior(avatars, pets=None, scriptSpawns=None, backgroundCharacters=None):
    return {"avatars": avatars, "pets": pets or [], "scriptSpawns": scriptSpawns or [],
            "backgroundCharacters": backgroundCharacters or []}


class Classify(unittest.TestCase):
    def test_covered_ids_are_excluded_from_uncovered(self):
        data = {"a": interior([{"id": 1}, {"id": 2}])}
        report = cnlc.classify(data, covered_ids={"a": {1, 2}}, catalog_keys={"a"})
        self.assertEqual(report["uncovered"], [])
        self.assertEqual(report["covered"], 2)

    def test_pet_and_script_spawn_reasons_are_tagged(self):
        data = {"a": interior([{"id": 1}, {"id": 2}],
                               pets=[{"id": 1}], scriptSpawns=[{"avatarId": 2}])}
        report = cnlc.classify(data, covered_ids={"a": set()}, catalog_keys={"a"})
        by_id = {u["id"]: u["reasons"] for u in report["uncovered"]}
        self.assertEqual(by_id[1], ["pet"])
        self.assertEqual(by_id[2], ["scriptSpawn"])

    def test_untagged_id_is_unknown(self):
        data = {"a": interior([{"id": 9}])}
        report = cnlc.classify(data, covered_ids={"a": set()}, catalog_keys={"a"})
        self.assertEqual(report["uncovered"][0]["reasons"], ["unknown"])
        self.assertEqual(report["unresolved_unknown_reason"][0]["id"], 9)

    def test_pet_range_id_not_in_its_own_pets_list_is_flagged_inconsistent(self):
        data = {"a": interior([{"id": 900001}])}
        report = cnlc.classify(data, covered_ids={"a": set()}, catalog_keys={"a"})
        self.assertEqual(report["pet_id_range_but_not_tagged_as_pet"][0]["id"], 900001)
        # also counted as unknown, since no list actually explains it
        self.assertEqual(report["uncovered"][0]["reasons"], ["unknown"])

    def test_key_without_catalog_folder_is_listed_as_orphan_not_reconciled(self):
        data = {"a": interior([{"id": 1}]), "a_extra_variant": interior([{"id": 2}])}
        report = cnlc.classify(data, covered_ids={"a": {1, 2}}, catalog_keys={"a"})
        self.assertEqual(report["source_keys_outside_catalog"], ["a_extra_variant"])
        self.assertEqual(report["total_avatars"], 1)  # orphan's avatar id 2 never counted


    def test_same_id_in_other_scene_does_not_cover_missing_local_look(self):
        data = {"a": interior([{"id": 8}]), "b": interior([{"id": 8}])}
        report = cnlc.classify(data, covered_ids={"a": {8}, "b": set()}, catalog_keys={"a", "b"})
        self.assertEqual(report["covered"], 1)
        self.assertEqual(report["uncovered"], [{"key": "b", "id": 8, "reasons": ["unknown"]}])

    def test_catalog_scene_without_manifest_remains_in_denominator(self):
        data = {"a": interior([{"id": 1}]), "b": interior([{"id": 2}]),
                "not-in-catalog": interior([{"id": 3}])}
        report = cnlc.classify(data, covered_ids={"a": {1}}, catalog_keys={"a", "b", "c"})
        self.assertEqual(report["total_avatars"], 2)
        self.assertEqual(report["covered"], 1)
        self.assertEqual(report["uncovered"], [{"key": "b", "id": 2, "reasons": ["missingNpcManifest"]}])
        self.assertEqual(report["catalog_keys_without_npc_manifest"], ["b", "c"])
        self.assertEqual(report["catalog_keys_without_source_data"], ["c"])
        self.assertEqual(report["source_keys_outside_catalog"], ["not-in-catalog"])


class RealNpcData(unittest.TestCase):
    """Pins the reconciliation against the real committed interior_npcs.json and *_npcs.json."""

    def test_reconciles_all_58_catalog_scenes(self):
        all_interiors = json.loads(cnlc.INTERIOR_NPCS.read_text())
        covered_ids = cnlc.load_covered_ids()
        report = cnlc.classify(all_interiors, covered_ids)

        self.assertEqual(report["total_avatars"], 395)
        self.assertEqual(report["covered"], 382)
        self.assertEqual(len(report["uncovered"]), 13)
        self.assertEqual(report["source_keys_outside_catalog"], [])
        self.assertEqual(report["catalog_keys_without_npc_manifest"], ["office_build_t1s3_1"])
        self.assertEqual(report["catalog_keys_without_source_data"], [])
        self.assertEqual({u["id"] for u in report["uncovered"] if "missingNpcManifest" in u["reasons"]},
                         {100391, 100392, 100394, 100395, 100396, 100397})

        by_id = {u["id"]: u["reasons"] for u in report["uncovered"]}
        self.assertEqual(by_id[900005], ["pet"])
        self.assertEqual(by_id[900009], ["pet"])
        self.assertEqual(by_id[100762], ["scriptSpawn"])
        self.assertEqual(by_id[900017], ["unknown"])

        self.assertEqual({u["id"] for u in report["pet_id_range_but_not_tagged_as_pet"]}, {900017})
        unresolved_ids = {u["id"] for u in report["unresolved_unknown_reason"]}
        self.assertEqual(unresolved_ids, {900017, 101234, 101249, 101250})

    def test_output_file_matches_a_fresh_run(self):
        saved = json.loads((cnlc.ROOT / "out/recon/npc_look_coverage_gaps.json").read_text())
        all_interiors = json.loads(cnlc.INTERIOR_NPCS.read_text())
        fresh = cnlc.classify(all_interiors, cnlc.load_covered_ids())
        self.assertEqual(saved, fresh)


if __name__ == "__main__":
    unittest.main()
