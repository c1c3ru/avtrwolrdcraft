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
        report = cnlc.classify(data, covered_ids={1, 2}, catalog_keys={"a"})
        self.assertEqual(report["uncovered"], [])
        self.assertEqual(report["covered"], 2)

    def test_pet_and_script_spawn_reasons_are_tagged(self):
        data = {"a": interior([{"id": 1}, {"id": 2}],
                               pets=[{"id": 1}], scriptSpawns=[{"avatarId": 2}])}
        report = cnlc.classify(data, covered_ids=set(), catalog_keys={"a"})
        by_id = {u["id"]: u["reasons"] for u in report["uncovered"]}
        self.assertEqual(by_id[1], ["pet"])
        self.assertEqual(by_id[2], ["scriptSpawn"])

    def test_untagged_id_is_unknown(self):
        data = {"a": interior([{"id": 9}])}
        report = cnlc.classify(data, covered_ids=set(), catalog_keys={"a"})
        self.assertEqual(report["uncovered"][0]["reasons"], ["unknown"])
        self.assertEqual(report["unresolved_unknown_reason"][0]["id"], 9)

    def test_pet_range_id_not_in_its_own_pets_list_is_flagged_inconsistent(self):
        data = {"a": interior([{"id": 900001}])}
        report = cnlc.classify(data, covered_ids=set(), catalog_keys={"a"})
        self.assertEqual(report["pet_id_range_but_not_tagged_as_pet"][0]["id"], 900001)
        # also counted as unknown, since no list actually explains it
        self.assertEqual(report["uncovered"][0]["reasons"], ["unknown"])

    def test_key_without_catalog_folder_is_listed_as_orphan_not_reconciled(self):
        data = {"a": interior([{"id": 1}]), "a_extra_variant": interior([{"id": 2}])}
        report = cnlc.classify(data, covered_ids={1, 2}, catalog_keys={"a"})
        self.assertEqual(report["orphan_interior_npc_keys_without_catalog_folder"], ["a_extra_variant"])
        self.assertEqual(report["total_avatars"], 1)  # orphan's avatar id 2 never counted


class RealNpcData(unittest.TestCase):
    """Pins the reconciliation against the real committed interior_npcs.json and *_npcs.json."""

    def test_matches_the_7_of_389_gap_found_by_static_analysis(self):
        all_interiors = json.loads(cnlc.INTERIOR_NPCS.read_text())
        covered_ids = cnlc.load_covered_ids()
        report = cnlc.classify(all_interiors, covered_ids)

        self.assertEqual(report["total_avatars"], 389)
        self.assertEqual(report["covered"], 382)
        self.assertEqual(len(report["uncovered"]), 7)
        self.assertEqual(report["orphan_interior_npc_keys_without_catalog_folder"],
                          ["office_build_t1s3_1"])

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
