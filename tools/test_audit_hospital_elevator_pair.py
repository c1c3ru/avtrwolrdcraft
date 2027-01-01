import copy
from pathlib import Path
import unittest

import audit_hospital_elevator_pair as audit

ROOT = Path(__file__).resolve().parents[1]


class HospitalElevatorEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit.load_inputs(ROOT)

    def test_serialized_pair_keeps_unlisted_button_and_maps_candidates(self):
        result = audit.reconcile(self.data)
        self.assertEqual(result["scope"], "static_candidate_only")
        self.assertFalse(result["runtime_verified"])
        self.assertEqual(result["world"]["default_level"], 147)
        self.assertEqual(result["world"]["more_valid_levels"], [149, 148])
        f1, f2 = result["floors"]
        self.assertEqual([f1["build_index"], f2["build_index"]], [139, 140])
        self.assertEqual(f1["elevator_path_id"], 3526)
        self.assertEqual(f2["elevator_path_id"], 2959)
        self.assertEqual(f1["cross_drop_levels"], [147, 148, 149])
        self.assertEqual(f2["cross_drop_levels"], [147, 148, 149])
        self.assertEqual([(b["path_id"], b["registered"], b["candidate_level_type"]) for b in f1["buttons"]],
                         [(3332, True, 147), (4050, True, 148), (3898, False, None)])
        self.assertEqual([(b["path_id"], b["registered"], b["candidate_level_type"]) for b in f2["buttons"]],
                         [(3381, True, 147), (3520, True, 149)])

    def test_cross_file_button_pointer_rejected(self):
        data = copy.deepcopy(self.data)
        elevator = next(x for x in data["elevators"] if x["_file"] == "level139")
        elevator["_buttons"][0]["m_FileID"] = 1
        with self.assertRaisesRegex(ValueError, "local"):
            audit.reconcile(data)

    def test_duplicate_identity_rejected(self):
        data = copy.deepcopy(self.data)
        data["buttons"].append(copy.deepcopy(next(x for x in data["buttons"] if x["_file"] == "level139")))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            audit.reconcile(data)

    def test_wrong_component_object_join_rejected(self):
        data = copy.deepcopy(self.data)
        button = next(x for x in data["buttons"] if x["_file"] == "level139" and x["_path_id"] == 4050)
        button["m_GameObject"]["m_PathID"] = 11
        with self.assertRaisesRegex(ValueError, "object"):
            audit.reconcile(data)

    def test_invalid_registered_floor_index_rejected(self):
        data = copy.deepcopy(self.data)
        button = next(x for x in data["buttons"] if x["_file"] == "level139" and x["_path_id"] == 4050)
        button["_floorIndex"] = 12
        with self.assertRaisesRegex(ValueError, "floor index"):
            audit.reconcile(data)

    def test_backref_must_match_exact_elevator(self):
        data = copy.deepcopy(self.data)
        button = next(x for x in data["buttons"] if x["_file"] == "level140" and x["_path_id"] == 3381)
        button["_elevator"]["m_PathID"] = 3526
        with self.assertRaisesRegex(ValueError, "backref"):
            audit.reconcile(data)


if __name__ == "__main__":
    unittest.main()
