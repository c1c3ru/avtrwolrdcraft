import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import close_t015_scene as cts


def _obj(path_id, parent_transform=1, components=None, category="gameplay_logic"):
    return {
        "game_object_path_id": path_id,
        "transform": {"parent_transform_path_id": parent_transform},
        "components": components or [{"unity_type": "Transform"}],
        "classification": {"category": category},
    }


class ComputeObjectStats(unittest.TestCase):
    def test_counts_roots_by_null_transform_parent(self):
        objects = [_obj(1, parent_transform=None), _obj(2, parent_transform=5)]
        stats = cts.compute_object_stats(objects)
        self.assertEqual(stats["game_object_count"], 2)
        self.assertEqual(stats["root_game_object_count"], 1)

    def test_counts_component_instances_and_types(self):
        objects = [_obj(1, components=[{"unity_type": "Transform"}, {"unity_type": "Transform"}])]
        stats = cts.compute_object_stats(objects)
        self.assertEqual(stats["component_instance_count"], 2)
        self.assertEqual(stats["unity_component_type_counts"], {"Transform": 2})

    def test_counts_distinct_script_qualified_types(self):
        objects = [_obj(1, components=[
            {"unity_type": "MonoBehaviour", "qualified_type": "Game.Level.Foo"},
            {"unity_type": "MonoBehaviour", "qualified_type": "Game.Level.Foo"},
            {"unity_type": "MonoBehaviour", "qualified_type": "Game.Level.Bar"},
        ])]
        stats = cts.compute_object_stats(objects)
        self.assertEqual(stats["script_type_count"], 2)

    def test_classification_breakdown_and_missing_detection(self):
        objects = [_obj(1, category="gameplay_logic"), _obj(2, category="auxiliary_data")]
        objects[1]["classification"] = {}
        stats = cts.compute_object_stats(objects)
        self.assertEqual(stats["classification_breakdown"], {"gameplay_logic": 1})
        self.assertEqual(stats["missing_classification"], [2])


class Crosschecks(unittest.TestCase):
    def test_base_contract_match_returns_no_mismatches(self):
        stats = {"game_object_count": 5, "root_game_object_count": 2,
                  "unity_component_type_counts": {"Transform": 5}}
        base = dict(stats)
        self.assertEqual(cts.crosscheck_against_base_contract(stats, base), [])

    def test_base_contract_mismatch_is_reported(self):
        stats = {"game_object_count": 5, "root_game_object_count": 2,
                  "unity_component_type_counts": {"Transform": 5}}
        base = {"game_object_count": 6, "root_game_object_count": 2,
                "unity_component_type_counts": {"Transform": 5}}
        mismatches = cts.crosscheck_against_base_contract(stats, base)
        self.assertEqual(len(mismatches), 1)
        self.assertIn("game_object_count", mismatches[0])

    def test_result_json_mismatch_is_reported(self):
        stats = {"game_object_count": 5, "root_game_object_count": 2,
                 "component_instance_count": 10, "script_type_count": 3,
                 "classification_breakdown": {"gameplay_logic": 5}}
        result = {"counts": {"game_object_count": 5, "root_game_object_count": 2,
                              "component_instance_count": 10, "script_type_count": 4},
                  "classification_breakdown": {"gameplay_logic": 5}}
        mismatches = cts.crosscheck_against_result_json(stats, result)
        self.assertEqual(len(mismatches), 1)
        self.assertIn("script_type_count", mismatches[0])


class FindTaskByBuildIndex(unittest.TestCase):
    def test_finds_unique_match(self):
        tasks = [{"id": "a", "scope": {"build_index": 1}}, {"id": "b", "scope": {"build_index": 2}}]
        self.assertEqual(cts.find_task_by_build_index(tasks, 2)["id"], "b")

    def test_raises_when_not_found(self):
        with self.assertRaises(LookupError):
            cts.find_task_by_build_index([{"id": "a", "scope": {"build_index": 1}}], 9)

    def test_raises_when_duplicated(self):
        tasks = [{"id": "a", "scope": {"build_index": 1}}, {"id": "b", "scope": {"build_index": 1}}]
        with self.assertRaises(LookupError):
            cts.find_task_by_build_index(tasks, 1)


class CloseSceneTask(unittest.TestCase):
    def test_transitions_state_and_appends_attempt_fields(self):
        task = {"id": "T015/SCENE/1", "state": "running", "owner": "x",
                 "attempts": [{"id": "attempt1", "owner": "x", "started_at": 1.0,
                               "lease_id": "lease1"}],
                 "lease": {"id": "lease1"}, "review": None}
        cts.close_scene_task(task, owner="x", note="ok", result_sha256="deadbeef",
                              result_path="out/result.json", now=2.0)
        self.assertEqual(task["state"], "ready")
        self.assertIsNone(task["lease"])
        self.assertEqual(task["attempts"][-1]["state"], "ready")
        self.assertEqual(task["attempts"][-1]["note"], "ok")
        self.assertEqual(task["attempts"][-1]["lease_id"], "lease1")
        self.assertEqual(task["attempts"][-1]["evidence_refs"],
                          [{"path": "out/result.json", "sha256": "deadbeef"}])

    def test_appends_new_attempt_when_owner_differs(self):
        task = {"id": "T015/SCENE/1", "state": "leased", "owner": "codex-batch",
                 "attempts": [{"id": "attempt1", "owner": "codex-batch", "started_at": 1.0,
                               "lease_id": "lease1"}],
                 "lease": {"id": "lease1"}, "review": None}
        cts.close_scene_task(task, owner="claude-new-owner", note="ok",
                              result_sha256="deadbeef", result_path="out/result.json", now=2.0)
        self.assertEqual(len(task["attempts"]), 2)
        self.assertEqual(task["attempts"][0], {"id": "attempt1", "owner": "codex-batch",
                                                "started_at": 1.0, "lease_id": "lease1"})
        self.assertEqual(task["attempts"][1]["owner"], "claude-new-owner")
        self.assertEqual(task["attempts"][1]["state"], "ready")
        self.assertIsNone(task["attempts"][1]["lease_id"])
        self.assertEqual(task["owner"], "claude-new-owner")

    def test_raises_if_already_ready_without_force(self):
        task = {"id": "T015/SCENE/1", "state": "ready", "attempts": []}
        with self.assertRaises(ValueError):
            cts.close_scene_task(task, owner="x", note="ok", result_sha256="deadbeef",
                                  result_path="out/result.json", now=2.0)

    def test_force_allows_reopening_ready_task(self):
        task = {"id": "T015/SCENE/1", "state": "ready", "attempts": []}
        cts.close_scene_task(task, owner="x", note="ok", result_sha256="deadbeef",
                              result_path="out/result.json", now=2.0, force=True)
        self.assertEqual(task["state"], "ready")


class CloseSceneIntegration(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.scene_dir = self.root / "out/recon/tasks/T015/SCENE/999-abc"
        self.scene_dir.mkdir(parents=True)
        self.t042_dir = self.root / "out/recon/tasks/T042/scene-contracts/level999"
        self.t042_dir.mkdir(parents=True)
        self.addCleanup(self.tmp.cleanup)

        objects = [_obj(1, parent_transform=None, category="gameplay_logic")]
        (self.scene_dir / "objects.jsonl").write_text(json.dumps(objects[0]) + "\n")

        self.base_contract = {
            "game_object_count": 1, "root_game_object_count": 1,
            "unity_component_type_counts": {"Transform": 1},
        }
        (self.t042_dir / "scene-contract.json").write_text(json.dumps(self.base_contract))

        self.result = {
            "counts": {"game_object_count": 1, "root_game_object_count": 1,
                       "component_instance_count": 1, "script_type_count": 0},
            "classification_breakdown": {"gameplay_logic": 1},
        }
        (self.scene_dir / "result.json").write_text(json.dumps(self.result))
        (self.scene_dir / "unknowns.jsonl").write_text("")

        self.tasks_json = self.root / "reports/recon/tasks.json"
        self.tasks_json.parent.mkdir(parents=True)
        self.tasks_data = {"tasks": [
            {"id": "T015/SCENE/999-abc", "state": "running", "owner": "claude-t015-scene-999",
             "attempts": [{"id": "a1", "owner": "claude-t015-scene-999", "started_at": 1.0,
                           "lease_id": "lease1"}],
             "lease": {"id": "lease1"}, "review": None,
             "scope": {"build_index": 999}}
        ]}
        self.tasks_json.write_text(json.dumps(self.tasks_data))

        self._orig_root = cts.ROOT
        cts.ROOT = self.root
        self.addCleanup(self._restore_root)

    def _restore_root(self):
        cts.ROOT = self._orig_root

    def test_closes_scene_and_writes_contract_and_tasks_json(self):
        outcome = cts.close_scene(scene_dir=self.scene_dir, build_index=999,
                                   owner="claude-t015-scene-999", note="ok",
                                   tasks_json_path=self.tasks_json)
        self.assertEqual(outcome["task_id"], "T015/SCENE/999-abc")
        self.assertTrue((self.scene_dir / "scene-contract.json").exists())

        updated = json.loads(self.tasks_json.read_text())
        task = updated["tasks"][0]
        self.assertEqual(task["state"], "ready")
        self.assertIsNone(task["lease"])
        self.assertEqual(task["attempts"][-1]["note"], "ok")

    def test_raises_when_result_json_missing(self):
        (self.scene_dir / "result.json").unlink()
        with self.assertRaises(FileNotFoundError):
            cts.close_scene(scene_dir=self.scene_dir, build_index=999,
                             owner="claude-t015-scene-999", note="ok",
                             tasks_json_path=self.tasks_json)

    def test_raises_when_result_json_counts_disagree_with_objects(self):
        bad_result = dict(self.result)
        bad_result["counts"] = dict(self.result["counts"])
        bad_result["counts"]["game_object_count"] = 999
        (self.scene_dir / "result.json").write_text(json.dumps(bad_result))
        with self.assertRaises(ValueError):
            cts.close_scene(scene_dir=self.scene_dir, build_index=999,
                             owner="claude-t015-scene-999", note="ok",
                             tasks_json_path=self.tasks_json)

    def test_raises_when_objects_jsonl_has_unclassified_object(self):
        unclassified = _obj(2, parent_transform=None)
        unclassified["classification"] = {}
        (self.scene_dir / "objects.jsonl").write_text(
            json.dumps(_obj(1, parent_transform=None)) + "\n" + json.dumps(unclassified) + "\n"
        )
        with self.assertRaises(ValueError):
            cts.close_scene(scene_dir=self.scene_dir, build_index=999,
                             owner="claude-t015-scene-999", note="ok",
                             tasks_json_path=self.tasks_json)


if __name__ == "__main__":
    unittest.main()
