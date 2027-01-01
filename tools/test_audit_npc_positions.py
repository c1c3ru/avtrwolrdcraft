import json
import unittest

from audit_npc_positions import compare_positions, load_manifests
from classify_npc_look_coverage import INTERIOR_NPCS, INTERIORS_DIR


def row(id, x, y):
    return {"id": id, "x": x, "y": y}


class PositionAuditTests(unittest.TestCase):
    def test_preserves_repeated_ids_with_different_positions(self):
        source = {"a": {"avatars": [row(7, 1, 2), row(7, 0, 0)]}}
        client = {"a": [row(7, 1, 2), row(7, 0, 0)]}
        report = compare_positions(source, client)
        self.assertEqual(report["matched_records"], 2)
        self.assertEqual(report["source_only"], [])
        self.assertEqual(report["client_only"], [])
        self.assertEqual(report["source_repeated_ids"], [{"scene": "a", "id": 7, "count": 2}])
        self.assertEqual(report["client_repeated_ids"], report["source_repeated_ids"])
        self.assertEqual(report["source_origin_records"], 1)
        self.assertEqual(report["client_origin_records"], 1)

    def test_reports_lost_duplicate_and_wrong_position_even_if_id_present(self):
        source = {"a": {"avatars": [row(7, 1, 2), row(7, 1, 2), row(8, 4, 5)]}}
        client = {"a": [row(7, 1, 2), row(8, 4, 6)]}
        report = compare_positions(source, client)
        self.assertEqual(report["matched_records"], 1)
        self.assertEqual(report["source_only"], [
            {"scene": "a", "id": 7, "x": 1, "y": 2, "count": 1},
            {"scene": "a", "id": 8, "x": 4, "y": 5, "count": 1},
        ])
        self.assertEqual(report["client_only"], [{"scene": "a", "id": 8, "x": 4, "y": 6, "count": 1}])

    def test_scene_identity_and_missing_manifest(self):
        source = {"a": {"avatars": [row(7, 0, 0)]}, "b": {"avatars": [row(7, 0, 0)]}}
        client = {"b": [row(7, 0, 0)], "c": [row(7, 0, 0)]}
        report = compare_positions(source, client)
        self.assertEqual(report["matched_records"], 1)
        self.assertEqual(report["source_only"], [{"scene": "a", "id": 7, "x": 0, "y": 0, "count": 1}])
        self.assertEqual(report["client_only"], [{"scene": "c", "id": 7, "x": 0, "y": 0, "count": 1}])
        self.assertEqual(report["scenes_without_manifest"], ["a"])
        self.assertEqual(report["manifest_scenes_without_source"], ["c"])

    def test_committed_position_snapshot(self):
        source = json.loads(INTERIOR_NPCS.read_text())
        report = compare_positions(source, load_manifests(INTERIORS_DIR))
        self.assertEqual(report["source_records"], 395)
        self.assertEqual(report["client_records"], 382)
        self.assertEqual(report["matched_records"], 382)
        self.assertEqual(sum(r["count"] for r in report["source_only"]), 13)
        self.assertEqual(report["client_only"], [])
        self.assertEqual(report["source_repeated_ids"], [{"scene": "pizza_shop_t1s4", "id": 100085, "count": 2}])
        self.assertEqual(report["client_repeated_ids"], report["source_repeated_ids"])
        self.assertEqual(report["source_origin_records"], 48)
        self.assertEqual(report["client_origin_records"], 44)
        self.assertEqual(report["scenes_without_manifest"], ["office_build_t1s3_1"])
        self.assertEqual(report["manifest_scenes_without_source"], [])


if __name__ == "__main__":
    unittest.main()
