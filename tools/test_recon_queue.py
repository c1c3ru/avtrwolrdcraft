"""Tests for the sharded recon_queue (schema v2, spec queue-sharding-spec.md).

Adapted from the single-file v1 tests: same intents, now operating on
`reports/recon/tasks/_index.json` + one shard per parent. Sharded-only
behavior lives in ShardedLayoutTests. Live-main fixture checks (smoke
§12.4, per-record equivalence vs rev 2288) run outside the repo, against
fresh downloads, and are logged in the coordinator's TEST_LOG.md.
"""
import copy
import io
import json
import multiprocessing
import shutil
from contextlib import redirect_stdout
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from recon_queue import (
    Queue, QueueError, atomic_write, canonical_bytes, count_tasks, digest,
    load_index, load_merged, load_shard, main, save_merged, validate,
    verify_index, write_shard,
)


def concurrent_claim(path, actor, start, results, task_id="A"):
    start.wait(5)
    try:
        Queue(path).claim(task_id, actor)
        results.put("claimed")
    except QueueError:
        results.put("denied")


def task(name, dependencies=(), resources=()):
    return {"id": name, "parent_id": None, "state": "pending", "dependencies": list(dependencies),
            "acceptance": "Reviewer compares recorded behavior and scoped results",
            "input_refs": [], "evidence_refs": [], "allowed_paths": ["out/" + name + "/**"],
            "resource_locks": list(resources), "attempts": [], "owner": None, "lease": None,
            "planning_seed": True}


class QueueTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "plan.md").write_text("acceptance and scope\n")
        (self.root / "input.txt").write_text("original bytes\n")
        (self.root / "result.json").write_text('{"observed":"scoped output"}\n')
        self.seed = self.root / "seed.json"
        self.tasks_dir = self.root / "live" / "tasks"
        self.path = self.tasks_dir / "_index.json"
        self.now = [1000.0]
        self.q = Queue(self.path, clock=lambda: self.now[0])
        self.create([task("A"), task("B", ["A"])])

    def create(self, tasks):
        data = {"schema_version": 1, "kind": "planning_seed_not_live_execution_state",
                "source_doc": "plan.md", "source_doc_sha256": digest(self.root / "plan.md"),
                "tasks": tasks}
        self.seed.write_text(json.dumps(data))
        self.q.init(self.seed, self.root)

    def snapshot(self):
        """Bytes of every queue file (index + shards); lock file excluded."""
        return {p.name: p.read_bytes() for p in sorted(self.tasks_dir.glob("*.json"))}

    def write_merged(self, data):
        """Hand-edit helper: persists a merged view (replaces v1 atomic_write)."""
        save_merged(self.path, data)

    def configured(self, name="A", resources=None):
        self.q.configure(name, "coordinator", ["input.txt"], resources=resources)

    def submit(self, name="A", owner="worker"):
        self.configured(name)
        claim = self.q.claim(name, owner)
        self.q.checkpoint(name, owner, claim["lease"]["id"], "evidence_ready",
                          "Compare output and documented acceptance", ["result.json"])

    def test_seed_does_not_promote_or_allow_unconfigured_claim(self):
        self.assertEqual(self.q.status()["counts"], {"pending": 2})
        self.assertEqual([t["id"] for t in self.q.status(ready=True)], ["A"])
        with self.assertRaisesRegex(QueueError, "configure"):
            self.q.claim("A", "worker")
        with self.assertRaisesRegex(QueueError, "overwrite"):
            self.q.init(self.seed, self.root)

    def relocation_fixture(self):
        self.submit()
        self.q.review("A", "reviewer", True, "Checked evidence")
        self.configured("B")
        target = self.root / "moved"
        target.mkdir()
        for name in ("plan.md", "input.txt", "result.json"):
            shutil.copy2(self.root / name, target / name)
        return target

    def test_relocation_preserves_acceptance_and_allows_dependent_claim(self):
        target = self.relocation_fixture()
        before = self.q.load()
        self.q.relocate(target, "coordinator", "Moved checkout")
        after = self.q.load()
        self.assertEqual(before["tasks"], after["tasks"])
        self.assertEqual(after["revision"], before["revision"] + 1)
        self.assertEqual(after["history"][-1]["previous_root"], str(self.root))
        self.assertEqual(self.q.claim("B", "worker-b")["state"], "leased")

    def test_relocation_rejects_changed_evidence_atomically(self):
        target = self.relocation_fixture()
        before = self.snapshot()
        (target / "result.json").write_text("modified")
        with self.assertRaisesRegex(QueueError, "stale reference"):
            self.q.relocate(target, "coordinator", "Moved checkout")
        self.assertEqual(self.snapshot(), before)

    def test_relocation_rejects_symlink_escape(self):
        target = self.relocation_fixture()
        before = self.snapshot()
        (target / "input.txt").unlink()
        (target / "input.txt").symlink_to(self.root / "input.txt")
        with self.assertRaisesRegex(QueueError, "within queue root"):
            self.q.relocate(target, "coordinator", "Moved checkout")
        self.assertEqual(self.snapshot(), before)

    def test_relocation_refuses_even_expired_unrecovered_lease(self):
        target = self.relocation_fixture()
        self.q.claim("B", "worker-b", ttl=10)
        self.now[0] += 20
        before = self.snapshot()
        with self.assertRaisesRegex(QueueError, "outstanding leases"):
            self.q.relocate(target, "coordinator", "Moved checkout")
        self.assertEqual(self.snapshot(), before)

    def test_dependencies_block_claim_until_independent_approval(self):
        self.configured("B")
        with self.assertRaisesRegex(QueueError, "dependencies"):
            self.q.claim("B", "worker-b")
        self.submit()
        self.assertEqual(self.q.status()["counts"].get("done", 0), 0)
        self.q.review("A", "independent-reviewer", True, "Checked scope and output against input")
        self.assertEqual(self.q.claim("B", "worker-b")["state"], "leased")

    def test_owner_and_lease_token_are_required(self):
        self.configured()
        lease = self.q.claim("A", "worker")["lease"]["id"]
        with self.assertRaisesRegex(QueueError, "mismatch"):
            self.q.heartbeat("A", "other", lease)
        with self.assertRaisesRegex(QueueError, "mismatch"):
            self.q.heartbeat("A", "worker", "wrong-token")
        self.q.heartbeat("A", "worker", lease, start=True)
        self.now[0] += 20
        self.assertEqual(self.q.heartbeat("A", "worker", lease)["lease"]["heartbeat_at"], 1020)

    def test_expiry_does_not_steal_work_or_resources(self):
        self.configured(resources=["device:serial"])
        lease = self.q.claim("A", "worker", ttl=10)["lease"]["id"]
        self.now[0] += 11
        self.assertEqual(self.q.status()["expired_leases"], ["A"])
        with self.assertRaisesRegex(QueueError, "expired leases"):
            self.q.claim("A", "replacement")
        with self.assertRaisesRegex(QueueError, "attestation"):
            self.q.recover("A", "coordinator", "Process checked idle")
        self.q.recover("A", "coordinator", "Checked process idle; outputs retained", True)
        self.assertTrue((self.root / "result.json").exists())
        new = self.q.claim("A", "worker")["lease"]["id"]
        self.assertNotEqual(new, lease)
        with self.assertRaisesRegex(QueueError, "mismatch"):
            self.q.heartbeat("A", "worker", lease)

    def test_shared_resource_exclusive_even_if_lease_expired(self):
        data = self.q.load()
        data["tasks"][1]["dependencies"] = []
        self.write_merged(data)
        self.configured("A", ["unity:project"])
        self.configured("B", ["unity:project"])
        self.q.claim("A", "one", ttl=5)
        self.now[0] += 6
        with self.assertRaisesRegex(QueueError, "resource held"):
            self.q.claim("B", "two")

    def test_author_cannot_review_and_reject_is_retryable(self):
        self.submit()
        with self.assertRaisesRegex(QueueError, "independent"):
            self.q.review("A", "worker", True, "Looks good")
        self.q.review("A", "reviewer", False, "Missing boundary cases")
        new = self.q.claim("A", "worker-two")
        self.assertEqual(len(new["attempts"]), 2)
        self.assertIsNone(new["review"])

    def test_changed_inputs_and_evidence_fail_closed(self):
        self.configured()
        (self.root / "input.txt").write_text("changed")
        with self.assertRaisesRegex(QueueError, "stale"):
            self.q.claim("A", "worker")
        self.submit()
        (self.root / "result.json").write_text("replaced after submit")
        with self.assertRaisesRegex(QueueError, "stale"):
            self.q.review("A", "reviewer", True, "Review must bind actual bytes")
        self.assertEqual(self.q.load()["tasks"][0]["state"], "review")

    def test_stale_evidence_can_be_rejected_but_not_approved(self):
        self.submit()
        (self.root / "result.json").write_text("changed after submission")
        with self.assertRaisesRegex(QueueError, "stale"):
            self.q.review("A", "reviewer", True, "Cannot accept changed output")
        rejected = self.q.review("A", "reviewer", False,
                                 "Output hash changed; reconfigure and resubmit exact result")
        self.assertEqual(rejected["state"], "rejected")
        self.assertEqual(rejected["review"]["verdict"], "reject")
        self.configured()
        self.assertEqual(self.q.claim("A", "worker-two")["state"], "leased")

    def test_invalid_transition_and_missing_evidence_do_not_persist(self):
        self.configured()
        claim = self.q.claim("A", "worker")
        before = self.snapshot()
        with self.assertRaisesRegex(QueueError, "invalid checkpoint"):
            self.q.checkpoint("A", "worker", claim["lease"]["id"], "done", "bypass", [])
        with self.assertRaisesRegex(QueueError, "requires output"):
            self.q.checkpoint("A", "worker", claim["lease"]["id"], "evidence_ready", "submit", [])
        self.assertEqual(self.snapshot(), before)

    def test_failed_and_blocked_checkpoint_release_lease_preserve_attempt(self):
        self.configured()
        claim = self.q.claim("A", "worker")
        self.q.checkpoint("A", "worker", claim["lease"]["id"], "blocked_external",
                          "Device unavailable; next step is bounded static analysis", ["result.json"])
        item = self.q.load()["tasks"][0]
        self.assertEqual(item["state"], "blocked_external")
        self.assertIsNone(item["lease"])
        self.assertEqual(item["attempts"][-1]["evidence_refs"], item["evidence_refs"])
        with self.assertRaisesRegex(QueueError, "not claimable"):
            self.q.claim("A", "other")
        self.configured()
        self.assertEqual(self.q.claim("A", "other")["state"], "leased")

    def test_ready_checkpoint_yields_partial_success_without_certification(self):
        self.configured(resources=["unity:project"])
        first = self.q.claim("A", "worker-one")
        yielded = self.q.checkpoint("A", "worker-one", first["lease"]["id"], "ready",
                                    "Bounded hash pass complete; next reconcile copies", ["result.json"])
        self.assertEqual(yielded["state"], "ready")
        self.assertIsNone(yielded["lease"])
        self.assertIsNone(yielded.get("review"))
        self.assertEqual(self.q.status()["counts"].get("done", 0), 0)
        self.assertEqual(self.q.status(ready=True)[0]["id"], "A")
        second = self.q.claim("A", "worker-two")
        self.assertEqual(second["input_refs"], first["input_refs"])
        self.assertEqual(second["resource_locks"], first["resource_locks"])
        self.assertNotEqual(second["lease"]["id"], first["lease"]["id"])
        self.assertEqual(second["attempts"][0]["state"], "ready")
        self.assertEqual(second["attempts"][0]["evidence_refs"], yielded["evidence_refs"])
        self.assertEqual(len(second["attempts"]), 2)

    def test_atomic_replace_failure_preserves_committed_queue(self):
        before = self.snapshot()
        with patch("recon_queue.os.replace", side_effect=OSError("simulated interruption")):
            with self.assertRaises(OSError):
                self.configured()
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(list(self.tasks_dir.glob(".*")), [])
        self.assertEqual(self.q.status()["revision"], 0)

    def test_concurrent_claim_only_one_wins(self):
        self.configured()
        # Real wall-clock expiry is needed for child processes.
        ctx = multiprocessing.get_context("fork")
        start, results = ctx.Event(), ctx.Queue()
        workers = [ctx.Process(target=concurrent_claim, args=(str(self.path), str(i), start, results))
                   for i in range(2)]
        for worker in workers:
            worker.start()
        start.set()
        outcomes = [results.get(timeout=10) for _ in workers]
        for worker in workers:
            worker.join(10)
            self.assertEqual(worker.exitcode, 0)
        self.assertEqual(sorted(outcomes), ["claimed", "denied"])
        self.assertEqual(len(self.q.load()["tasks"][0]["attempts"]), 1)

    def test_invalid_seed_and_symlink_escape_are_rejected(self):
        bad = copy.deepcopy(self.q.load())
        bad["tasks"][0]["dependencies"] = ["B"]
        with self.assertRaisesRegex(QueueError, "cycle"):
            validate(bad)
        with tempfile.TemporaryDirectory() as outside:
            target = Path(outside) / "secret.txt"
            target.write_text("outside")
            (self.root / "escape").symlink_to(target)
            with self.assertRaisesRegex(QueueError, "within queue root"):
                self.q.configure("A", "coordinator", ["escape"])

    def test_changed_dependency_evidence_prevents_descendant_claim(self):
        self.submit()
        self.q.review("A", "reviewer", True, "Independent scope review complete")
        self.configured("B")
        (self.root / "result.json").write_text("dependency output changed")
        with self.assertRaisesRegex(QueueError, "stale"):
            self.q.claim("B", "worker-b")

    def test_done_without_actual_review_is_invalid_schema(self):
        data = self.q.load()
        data["tasks"][0].update(state="done", owner="fake", evidence_refs=[{
            "path": "result.json", "sha256": digest(self.root / "result.json")}])
        with self.assertRaisesRegex(QueueError, "recorded acceptance"):
            validate(data)

    def test_parent_cannot_close_with_unfinished_discovered_child(self):
        # Discovered child added by hand-editing shard A directly, as an
        # external builder would (the v1 test reparented task B under A,
        # which violates D-1 in the sharded layout: B lives in shard B).
        child = self.child()
        shard_path = self.tasks_dir / "A.json"
        shard = json.loads(shard_path.read_text())
        shard["tasks"].append(child)
        shard["counts"] = count_tasks(shard["tasks"])
        atomic_write(shard_path, shard)
        index = json.loads(self.path.read_text())
        index["shards"]["A"]["sha256"] = digest(shard_path)
        index["shards"]["A"]["tasks"] = len(shard["tasks"])
        index["counts"] = {"done": 0, "ready": 0, "pending": 3,
                           "blocked_external": 0, "rejected": 0, "total": 3}
        atomic_write(self.path, index)
        self.submit()
        with self.assertRaisesRegex(QueueError, "children"):
            self.q.review("A", "reviewer", True, "Must inspect all child results")

    def child(self, name="A/SCENE/one", parent="A", dependencies=()):
        result = task(name, dependencies)
        result.update(parent_id=parent, role="artifact-agent", outputs=["out/child/result.json"],
                      input_refs=[{"path": "input.txt", "sha256": digest(self.root / "input.txt"),
                                   "selector": {"scene": "one"}}])
        return result

    def import_specs(self, children):
        path = self.root / "children.json"
        path.write_text(json.dumps({"schema_version": 1, "kind": "child_planning_specs", "tasks": children}))
        return self.q.import_children(path, "coordinator", "Bounded reviewed inventory expansion")

    def test_pause_blocks_new_claims_until_aware_deadline(self):
        self.configured()
        self.q.pause("1970-01-01T00:20:00+00:00", "User requested not-before time")
        self.assertTrue(self.q.status()["pause"]["active"])
        self.assertEqual(self.q.status(ready=True), [])
        with self.assertRaisesRegex(QueueError, "paused"):
            self.q.claim("A", "worker")
        self.now[0] = 1200
        self.assertFalse(self.q.status()["pause"]["active"])
        self.assertEqual(self.q.claim("A", "worker")["state"], "leased")

    def test_pause_rejects_naive_or_past_time_and_keeps_active_lease(self):
        self.configured()
        active = self.q.claim("A", "worker")
        before = self.snapshot()
        for timestamp in ("1970-01-01T00:20:00", "1970-01-01T00:00:00+00:00"):
            with self.assertRaises(QueueError):
                self.q.pause(timestamp, "Invalid pause")
        self.assertEqual(before, self.snapshot())
        self.q.pause("1970-01-01T00:20:00+00:00", "Stop new work, not current process")
        self.assertEqual(self.q.load()["tasks"][0]["lease"], active["lease"])
        self.q.checkpoint("A", "worker", active["lease"]["id"], "ready", "Current bounded work ended", [])

    def test_import_children_pending_with_exact_refs_and_no_parent_dependency(self):
        result = self.import_specs([self.child()])
        self.assertEqual(result["child_ids"], ["A/SCENE/one"])
        child = self.q.load()["tasks"][-1]
        self.assertEqual(child["state"], "pending")
        self.assertFalse(child["planning_seed"])
        self.assertEqual(child["input_refs"][0]["selector"], {"scene": "one"})
        self.assertEqual(self.q.claim(child["id"], "worker")["state"], "leased")
        self.assertEqual(self.q.load()["tasks"][0]["state"], "pending")

    def test_import_rejects_duplicate_ids_and_dependency_cycles_atomically(self):
        for specs in ([self.child(), self.child()],
                      [self.child("C", dependencies=["D"]), self.child("D", dependencies=["C"])],
                      [self.child("A")]):
            before = self.snapshot()
            with self.assertRaises(QueueError):
                self.import_specs(specs)
            self.assertEqual(before, self.snapshot())

    def test_import_rejects_missing_parent_parent_dependency_and_forged_execution(self):
        invalid = [self.child(parent="missing"), self.child(dependencies=["A"]),
                   self.child(dependencies=["missing-dependency"])]
        forged = self.child()
        forged["state"] = "done"
        invalid.append(forged)
        for child in invalid:
            before = self.snapshot()
            with self.assertRaises(QueueError):
                self.import_specs([child])
            self.assertEqual(before, self.snapshot())

    def test_import_rejects_stale_refs_and_busy_parent(self):
        child = self.child()
        (self.root / "input.txt").write_text("new bytes")
        with self.assertRaisesRegex(QueueError, "stale"):
            self.import_specs([child])
        self.configured()
        self.q.claim("A", "parent-worker")
        with self.assertRaisesRegex(QueueError, "idle"):
            self.import_specs([self.child()])

    def test_import_rejects_indirect_parent_completion_deadlock(self):
        # B already depends on A. A child waiting for B would prevent A closing.
        before = self.snapshot()
        with self.assertRaisesRegex(QueueError, "closure cycle"):
            self.import_specs([self.child(dependencies=["B"])])
        self.assertEqual(before, self.snapshot())

    def test_import_requires_explicit_scope_and_exact_input_hashes(self):
        for field in ("input_refs", "allowed_paths", "outputs"):
            child = self.child()
            child[field] = []
            before = self.snapshot()
            with self.assertRaisesRegex(QueueError, "requires nonempty"):
                self.import_specs([child])
            self.assertEqual(before, self.snapshot())

    def test_import_batch_limit_prevents_unbounded_expansion(self):
        before = self.snapshot()
        with self.assertRaisesRegex(QueueError, "bounded to 1000"):
            self.import_specs([self.child(str(i)) for i in range(1001)])
        self.assertEqual(before, self.snapshot())

    def test_import_hashes_repeated_resolved_input_only_once(self):
        # Two selectors and an in-root symlink share exact underlying bytes.
        # (Child ids must satisfy D-1: first segment == parent id.)
        (self.root / "input-alias.txt").symlink_to(self.root / "input.txt")
        children = [self.child("A/SCENE/C"), self.child("A/SCENE/D"), self.child("A/SCENE/E")]
        children[-1]["input_refs"][0]["path"] = "input-alias.txt"
        with patch("recon_queue.digest", wraps=digest) as observed:
            result = self.import_specs(children)
        self.assertEqual(observed.call_count, 1)
        self.assertEqual(result["unique_input_files_hashed"], 1)

    def test_import_conflicting_hashes_for_same_resolved_path_is_atomic(self):
        children = [self.child("C"), self.child("D")]
        children[1]["input_refs"][0]["sha256"] = "0" * 64
        before = self.snapshot()
        with self.assertRaisesRegex(QueueError, "conflicting expected SHA256"):
            self.import_specs(children)
        self.assertEqual(before, self.snapshot())

    def test_import_rejects_input_mutation_during_later_hash(self):
        child = self.child()
        child["input_refs"].append({"path": "result.json", "sha256": digest(self.root / "result.json")})
        before = self.snapshot()

        def hash_and_modify_earlier(path):
            actual = digest(path)
            if path.name == "result.json":
                (self.root / "input.txt").write_text("mutation after input hash, before import commit")
            return actual

        with patch("recon_queue.digest", side_effect=hash_and_modify_earlier):
            with self.assertRaisesRegex(QueueError, "input changed during import"):
                self.import_specs([child])
        self.assertEqual(before, self.snapshot())

    def test_imported_child_claim_is_exclusive_between_processes(self):
        name = "A/SCENE/one"
        self.import_specs([self.child(name)])
        ctx = multiprocessing.get_context("fork")
        start, results = ctx.Event(), ctx.Queue()
        workers = [ctx.Process(target=concurrent_claim,
                               args=(str(self.path), str(i), start, results, name)) for i in range(2)]
        for worker in workers:
            worker.start()
        start.set()
        outcomes = [results.get(timeout=10) for _ in workers]
        for worker in workers:
            worker.join(10)
            self.assertEqual(worker.exitcode, 0)
        self.assertEqual(sorted(outcomes), ["claimed", "denied"])
        self.assertEqual(len(self.q.load()["tasks"][-1]["attempts"]), 1)

    def submit_review_child(self, task_id, owner):
        child = self.q.claim(task_id, owner)
        report = child["outputs"][-1]
        path = self.root / report
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('{"observed":"contract evidence"}\n')
        self.q.checkpoint(task_id, owner, child["lease"]["id"], "evidence_ready",
                          "Bounded child contract ready for review", [report])
        return path

    def test_independent_child_review_required_before_parent_can_close(self):
        name = "A/SCENE/one"
        self.import_specs([self.child(name)])
        self.submit("A", "parent-worker")
        with self.assertRaisesRegex(QueueError, "children"):
            self.q.review("A", "parent-reviewer", True, "Parent must await every child")
        self.submit_review_child(name, "child-worker")
        with self.assertRaisesRegex(QueueError, "independent"):
            self.q.review(name, "child-worker", True, "Self-review prohibited")
        self.q.review(name, "child-reviewer", True, "Verified child contract against evidence")
        self.assertEqual(self.q.review("A", "parent-reviewer", True,
                                      "Reconciled all discovered child acceptance")["state"], "done")
        with self.assertRaisesRegex(QueueError, "idle"):
            self.import_specs([self.child("A/SCENE/new")])

    def test_parent_rechecks_approved_child_evidence_before_closing(self):
        name = "A/SCENE/one"
        self.import_specs([self.child(name)])
        self.submit("A", "parent-worker")
        report = self.submit_review_child(name, "child-worker")
        self.q.review(name, "child-reviewer", True, "Verified child contract")
        original = report.read_bytes()
        before = self.snapshot()
        report.write_text("Changed after review")
        with self.assertRaisesRegex(QueueError, r"stale reference: out/child/result.json"):
            self.q.review("A", "parent-reviewer", True, "Reconcile child evidence")
        self.assertEqual(before, self.snapshot())
        report.write_bytes(original)
        self.assertEqual(self.q.review("A", "parent-reviewer", True,
                                      "Reconciled child evidence")["state"], "done")

    def test_dependency_includes_evidence_of_discovered_descendants(self):
        child = "A/SCENE/one"
        grandchild = child + "/DETAIL/two"
        self.import_specs([self.child(child)])
        spec = self.child(grandchild, parent=child)
        spec["outputs"] = ["out/grandchild/result.json"]
        self.import_specs([spec])
        report = self.submit_review_child(grandchild, "detail-worker")
        self.q.review(grandchild, "detail-reviewer", True, "Verified detail contract")
        self.submit_review_child(child, "child-worker")
        self.q.review(child, "child-reviewer", True, "Verified child contract")
        self.submit("A", "parent-worker")
        self.q.review("A", "parent-reviewer", True, "Verified parent contract")
        self.configured("B")
        before = self.snapshot()
        report.write_text("Changed after all approvals")
        with self.assertRaisesRegex(QueueError, r"stale reference: out/grandchild/result.json"):
            self.q.claim("B", "dependent-worker")
        self.assertEqual(before, self.snapshot())


class ShardedLayoutTests(unittest.TestCase):
    """Behavior that only exists in the sharded layout (spec §5–§11, §14)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "plan.md").write_text("acceptance and scope\n")
        (self.root / "input.txt").write_text("original bytes\n")
        (self.root / "result.json").write_text('{"observed":"scoped output"}\n')
        self.seed = self.root / "seed.json"
        self.tasks_dir = self.root / "live" / "tasks"
        self.path = self.tasks_dir / "_index.json"
        self.now = [1000.0]
        self.q = Queue(self.path, clock=lambda: self.now[0])
        data = {"schema_version": 1, "kind": "planning_seed_not_live_execution_state",
                "source_doc": "plan.md", "source_doc_sha256": digest(self.root / "plan.md"),
                "tasks": [task("A"), task("B", ["A"])]}
        self.seed.write_text(json.dumps(data))
        self.q.init(self.seed, self.root)

    def snapshot(self):
        return {p.name: p.read_bytes() for p in sorted(self.tasks_dir.glob("*.json"))}

    def child(self, name="A/SCENE/one", parent="A", dependencies=()):
        result = task(name, dependencies)
        result.update(parent_id=parent, role="artifact-agent", outputs=["out/child/result.json"],
                      input_refs=[{"path": "input.txt", "sha256": digest(self.root / "input.txt"),
                                   "selector": {"scene": "one"}}])
        return result

    def import_specs(self, children):
        path = self.root / "children.json"
        path.write_text(json.dumps({"schema_version": 1, "kind": "child_planning_specs", "tasks": children}))
        return self.q.import_children(path, "coordinator", "Bounded reviewed inventory expansion")

    def test_init_creates_shards_and_index(self):
        self.assertEqual(sorted(p.name for p in self.tasks_dir.glob("*.json")),
                         ["A.json", "B.json", "_index.json"])
        index = load_index(self.path)
        self.assertEqual(index["schema_version"], 2)
        self.assertEqual(index["layout"], "sharded-v1")
        self.assertEqual(index["revision"], 0)
        self.assertEqual(index["counts"]["total"], 2)
        self.assertIsNone(index["supersedes"])
        self.assertEqual(set(index["shards"]), {"A", "B"})
        for shard_id in ("A", "B"):
            shard = load_shard(self.tasks_dir, shard_id)
            self.assertEqual(shard["parent_id"], shard_id)
            self.assertEqual(shard["shard_id"], shard_id)
            self.assertEqual(shard["revision_first"], 0)
            self.assertEqual(shard["tasks"][0]["id"], shard_id)
        self.assertEqual(verify_index(self.path), [])

    def test_load_merged_canonical_order(self):
        self.import_specs([self.child("A/SCENE/one"), self.child("A/SCENE/two"),
                           self.child("B/SCENE/one", parent="B")])
        merged = load_merged(self.path)
        self.assertEqual([t["id"] for t in merged["tasks"]],
                         ["A", "B", "A/SCENE/one", "A/SCENE/two", "B/SCENE/one"])
        self.assertEqual(merged["schema_version"], 2)
        self.assertEqual(merged["layout"], "sharded-v1")
        self.assertNotIn("shards", merged)
        self.assertNotIn("supersedes", merged)

    def test_mutate_writes_only_touched_shard_and_index(self):
        before = self.snapshot()
        self.q.configure("A", "coordinator", ["input.txt"])
        after = self.snapshot()
        changed = sorted(name for name in after if after[name] != before[name])
        self.assertEqual(changed, ["A.json", "_index.json"])
        self.assertEqual(load_shard(self.tasks_dir, "A")["revision_last"], 1)
        self.assertEqual(load_shard(self.tasks_dir, "B")["revision_last"], 0)
        self.assertEqual(load_index(self.path)["revision"], 1)

    def test_legacy_single_file_refuses_to_operate(self):
        (self.tasks_dir.parent / "tasks.json").write_text("{}")
        with self.assertRaisesRegex(QueueError, "legacy single-file queue"):
            self.q.load()
        with self.assertRaisesRegex(QueueError, "legacy single-file queue"):
            self.q.verify_index()
        (self.tasks_dir.parent / "tasks.json").unlink()
        self.assertEqual(self.q.load()["revision"], 0)

    def test_verify_index_passes_on_synthetic_queue(self):
        self.assertEqual(self.q.verify_index(), [])
        self.import_specs([self.child()])
        self.assertEqual(self.q.verify_index(), [])

    def test_verify_index_catches_tampered_shard(self):
        shard_path = self.tasks_dir / "A.json"
        shard = json.loads(shard_path.read_text())
        shard["tasks"][0]["next_action"] = "tampered"
        shard_path.write_text(json.dumps(shard, ensure_ascii=False, separators=(",", ":")))
        divergences = self.q.verify_index()
        self.assertTrue(any("sha256 mismatch" in d for d in divergences), divergences)

    def test_verify_index_catches_wrong_counts(self):
        index = json.loads(self.path.read_text())
        index["counts"]["pending"] = 99
        self.path.write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")))
        divergences = self.q.verify_index()
        self.assertTrue(any("counts" in d for d in divergences), divergences)

    def test_write_shard_returns_sha_of_written_bytes(self):
        shard = load_shard(self.tasks_dir, "A")
        sha = write_shard(self.tasks_dir, "A", shard)
        self.assertEqual(sha, digest(self.tasks_dir / "A.json"))
        self.assertEqual(sha, load_index(self.path)["shards"]["A"]["sha256"])

    def test_history_window_trimmed_to_200(self):
        for _ in range(205):
            self.q.configure("A", "coordinator", ["input.txt"])
        data = self.q.load()
        self.assertEqual(data["revision"], 205)
        self.assertEqual(len(data["history"]), 200)
        self.assertEqual(data["history"][0]["revision"], 6)
        self.assertEqual(data["history"][-1]["revision"], 205)

    def test_verify_cli_returns_zero_when_clean(self):
        out = io.StringIO()
        with redirect_stdout(out):
            code = main(["--queue", str(self.path), "verify"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out.getvalue()), {"divergences": []})

    def test_subdivided_shard_round_trip(self):
        self.import_specs([self.child("A/SCENE/one"), self.child("A/SCENE/two"),
                           self.child("A/SCENE/three")])
        revision = self.q.load()["revision"]
        # Split shard A into A-a (parent + 1 child) and A-b (2 children), §14.2.
        shard_a = load_shard(self.tasks_dir, "A")
        part_a = dict(shard_a, shard_id="A-a", revision_first=revision, revision_last=revision,
                      tasks=shard_a["tasks"][:2])
        part_b = dict(shard_a, shard_id="A-b", revision_first=revision, revision_last=revision,
                      tasks=shard_a["tasks"][2:])
        part_a["counts"] = count_tasks(part_a["tasks"])
        part_b["counts"] = count_tasks(part_b["tasks"])
        (self.tasks_dir / "A.json").unlink()
        sha_a = write_shard(self.tasks_dir, "A-a", part_a)
        sha_b = write_shard(self.tasks_dir, "A-b", part_b)
        index = load_index(self.path)
        del index["shards"]["A"]
        index["shards"]["A-a"] = {"path": "reports/recon/tasks/A-a.json", "sha256": sha_a,
                                  "tasks": 2, "revision_first": revision, "revision_last": revision,
                                  "parent": "A"}
        index["shards"]["A-b"] = {"path": "reports/recon/tasks/A-b.json", "sha256": sha_b,
                                  "tasks": 2, "revision_first": revision, "revision_last": revision,
                                  "parent": "A"}
        # write_index recalculates counts from the shards on disk.
        from recon_queue import write_index
        write_index(self.path, index)
        self.assertEqual(verify_index(self.path), [])
        merged = load_merged(self.path)
        self.assertEqual([t["id"] for t in merged["tasks"]],
                         ["A", "B", "A/SCENE/one", "A/SCENE/two", "A/SCENE/three"])
        # A mutation touching a child in part b writes only A-b + index.
        before = self.snapshot()
        self.q.configure("A/SCENE/three", "coordinator", ["input.txt"])
        after = self.snapshot()
        changed = sorted(name for name in after if after[name] != before[name])
        self.assertEqual(changed, ["A-b.json", "_index.json"])
        self.assertEqual(verify_index(self.path), [])

    def test_canonical_serialization_is_minified_without_trailing_newline(self):
        for name in ("_index.json", "A.json", "B.json"):
            raw = (self.tasks_dir / name).read_bytes()
            self.assertEqual(raw, canonical_bytes(json.loads(raw)))
            self.assertFalse(raw.endswith(b"\n"))

    def test_verify_index_catches_swapped_parent_id_even_with_updated_sha(self):
        # D-1: filho de A com parent_id trocado para "B", id intacto, e o
        # SHA do índice recalculado (caso real: lote construído via API).
        # Só a verificação estrutural pode acusar — o SHA não acusa mais.
        self.import_specs([self.child()])
        shard_path = self.tasks_dir / "A.json"
        shard = json.loads(shard_path.read_text())
        shard["tasks"][1]["parent_id"] = "B"
        atomic_write(shard_path, shard)
        index = json.loads(self.path.read_text())
        index["shards"]["A"]["sha256"] = digest(shard_path)
        atomic_write(self.path, index)
        divergences = self.q.verify_index()
        self.assertTrue(any("parent_id" in d and "another shard" in d for d in divergences),
                        divergences)

    def test_verify_index_accepts_grandchild_parent_id(self):
        # D-1 (formulação por fragmento): neto com parent_id "A/SCENE/one"
        # pertence ao fragmento A e passa na verificação.
        self.import_specs([self.child("A/SCENE/one")])
        self.import_specs([self.child("A/SCENE/one/DETAIL/two", parent="A/SCENE/one")])
        self.assertEqual(self.q.verify_index(), [])

    def test_init_orders_parent_first_and_validate_shard_enforces_it(self):
        # D-2: semente com o filho antes do pai.
        data = {"schema_version": 1, "kind": "planning_seed_not_live_execution_state",
                "source_doc": "plan.md", "source_doc_sha256": digest(self.root / "plan.md"),
                "tasks": [self.child(), task("A"), task("B", ["A"])]}
        seed2 = self.root / "seed2.json"
        seed2.write_text(json.dumps(data))
        path2 = self.root / "live2" / "tasks" / "_index.json"
        Queue(path2).init(seed2, self.root)
        shard = load_shard(self.root / "live2" / "tasks", "A")
        self.assertEqual([t["id"] for t in shard["tasks"]], ["A", "A/SCENE/one"])
        # Fragmento com o pai fora da primeira posição é inválido.
        shard["tasks"] = list(reversed(shard["tasks"]))
        atomic_write(self.root / "live2" / "tasks" / "A.json", shard)
        with self.assertRaisesRegex(QueueError, "must start with the parent record"):
            load_shard(self.root / "live2" / "tasks", "A")

    def test_write_functions_refuse_legacy_single_file(self):
        # D-3: write_shard/write_index também recusam com o legado presente.
        (self.tasks_dir.parent / "tasks.json").write_text("{}")
        with self.assertRaisesRegex(QueueError, "legacy single-file queue"):
            write_shard(self.tasks_dir, "A", load_shard(self.tasks_dir, "A"))
        with self.assertRaisesRegex(QueueError, "legacy single-file queue"):
            from recon_queue import write_index
            write_index(self.path, load_index(self.path))

    def test_verify_index_flags_orphan_shard(self):
        # D-4: arquivo em disco sem entrada no índice.
        shutil.copy2(self.tasks_dir / "A.json", self.tasks_dir / "Z.json")
        divergences = self.q.verify_index()
        self.assertTrue(any("orphan" in d and "Z.json" in d for d in divergences), divergences)

    def test_index_without_supersedes_key_rejected(self):
        # D-9: a chave `supersedes` é obrigatória (o valor pode ser null).
        index = json.loads(self.path.read_text())
        del index["supersedes"]
        atomic_write(self.path, index)
        with self.assertRaisesRegex(QueueError, "supersedes"):
            load_index(self.path)

    def test_verify_index_catches_duplicate_id_across_parts(self):
        # D-10: mesmo filho em duas partes do mesmo pai.
        self.import_specs([self.child("A/SCENE/one"), self.child("A/SCENE/two")])
        index = load_index(self.path)
        shard_a = load_shard(self.tasks_dir, "A")
        part_a = dict(shard_a, shard_id="A-a", tasks=shard_a["tasks"][:2])
        part_b = dict(shard_a, shard_id="A-b", tasks=shard_a["tasks"][1:])
        part_a["counts"] = count_tasks(part_a["tasks"])
        part_b["counts"] = count_tasks(part_b["tasks"])
        (self.tasks_dir / "A.json").unlink()
        from recon_queue import write_index
        sha_a = write_shard(self.tasks_dir, "A-a", part_a)
        sha_b = write_shard(self.tasks_dir, "A-b", part_b)
        index["shards"].pop("A")
        for part, sha in (("A-a", sha_a), ("A-b", sha_b)):
            index["shards"][part] = {"path": "reports/recon/tasks/" + part + ".json",
                                     "sha256": sha, "tasks": 2, "revision_first": 1,
                                     "revision_last": 1, "parent": "A"}
        write_index(self.path, index)
        divergences = self.q.verify_index()
        self.assertTrue(any("duplicate task id A/SCENE/one" in d for d in divergences),
                        divergences)

    def test_verify_index_catches_tampered_shard_counts(self):
        # D-10: `counts` do fragmento adulterado.
        shard_path = self.tasks_dir / "A.json"
        shard = json.loads(shard_path.read_text())
        shard["counts"]["pending"] = 99
        atomic_write(shard_path, shard)
        divergences = self.q.verify_index()
        self.assertTrue(any("counts" in d for d in divergences), divergences)

    def test_verify_index_catches_missing_shard(self):
        # D-10: fragmento ausente em disco.
        (self.tasks_dir / "B.json").unlink()
        divergences = self.q.verify_index()
        self.assertTrue(any("shard file missing: B" in d for d in divergences), divergences)

    def test_verify_index_flags_oversized_file(self):
        # D-10 (V-7): teto simulado com limite menor, sem reescrever a ferramenta.
        with patch("recon_queue.MAX_ESCAPED_BYTES", 100):
            divergences = self.q.verify_index()
        self.assertTrue(any("escaped size" in d for d in divergences), divergences)
        self.assertTrue(any(d.startswith("index escaped size") for d in divergences), divergences)

    def test_verify_cli_returns_two_with_divergences(self):
        # D-10: CLI `verify` com divergência retorna exit 2.
        (self.tasks_dir / "B.json").unlink()
        out = io.StringIO()
        with redirect_stdout(out):
            code = main(["--queue", str(self.path), "verify"])
        self.assertEqual(code, 2)
        self.assertIn("shard file missing: B", out.getvalue())

    def test_verify_index_catches_parent_id_pointing_at_sibling(self):
        # R-1: filho de A re-apontado para um irmão (mesmo fragmento).
        # Nem o cheque de fragmento nem `Queue.load()` veem isso.
        self.import_specs([self.child("A/SCENE/one"), self.child("A/SCENE/two")])
        shard_path = self.tasks_dir / "A.json"
        shard = json.loads(shard_path.read_text())
        shard["tasks"][1]["parent_id"] = "A/SCENE/two"
        atomic_write(shard_path, shard)
        index = json.loads(self.path.read_text())
        index["shards"]["A"]["sha256"] = digest(shard_path)
        atomic_write(self.path, index)
        with self.assertRaisesRegex(QueueError, "is not an ancestor"):
            load_shard(self.tasks_dir, "A")
        divergences = self.q.verify_index()
        self.assertTrue(any("is not an ancestor" in d for d in divergences), divergences)

    def test_verify_index_catches_parent_id_to_missing_ancestor(self):
        # P-1: `parent_id` é prefixo do id mas não existe como registro.
        # `validate_shard` é cego (vê um só fragmento); o portão pré-push
        # é `verify_index`, que vê a visão mesclada.
        self.import_specs([self.child("A/SCENE/one")])
        shard_path = self.tasks_dir / "A.json"
        shard = json.loads(shard_path.read_text())
        shard["tasks"].append(self.child("A/SCENE/one/DETAIL/two", parent="A/SCENE"))
        shard["counts"] = count_tasks(shard["tasks"])
        atomic_write(shard_path, shard)
        index = json.loads(self.path.read_text())
        index["shards"]["A"]["sha256"] = digest(shard_path)
        index["shards"]["A"]["tasks"] = len(shard["tasks"])
        index["counts"] = {"done": 0, "ready": 0, "pending": 4,
                           "blocked_external": 0, "rejected": 0, "total": 4}
        atomic_write(self.path, index)
        divergences = self.q.verify_index()
        self.assertTrue(any("parent_id A/SCENE does not exist" in d for d in divergences),
                        divergences)
        with self.assertRaisesRegex(QueueError, "unknown parent"):
            self.q.load()

    def test_verify_index_catches_missing_parent_home(self):
        # Q-1: parte `a` apagada do disco e removida do índice, com os
        # `counts` ajustados; os filhos da parte `b` apontam para um pai
        # inexistente. Antes do fix, `verify_index` devolvia [].
        self.import_specs([self.child("A/SCENE/one"), self.child("A/SCENE/two")])
        shard_a = load_shard(self.tasks_dir, "A")
        parent_rec, child_one, child_two = shard_a["tasks"]
        part_a = dict(shard_a, shard_id="A-a", tasks=[parent_rec, child_one])
        part_a["counts"] = count_tasks(part_a["tasks"])
        part_b = dict(shard_a, shard_id="A-b", tasks=[child_two])
        part_b["counts"] = count_tasks(part_b["tasks"])
        (self.tasks_dir / "A.json").unlink()
        atomic_write(self.tasks_dir / "A-a.json", part_a)
        atomic_write(self.tasks_dir / "A-b.json", part_b)
        (self.tasks_dir / "A-a.json").unlink()
        index = json.loads(self.path.read_text())
        index["shards"].pop("A")
        index["shards"]["A-b"] = {
            "path": "reports/recon/tasks/A-b.json",
            "sha256": digest(self.tasks_dir / "A-b.json"),
            "tasks": 1, "revision_first": 1, "revision_last": 1, "parent": "A"}
        index["counts"] = {"done": 0, "ready": 0, "pending": 2,
                           "blocked_external": 0, "rejected": 0, "total": 2}
        atomic_write(self.path, index)
        divergences = self.q.verify_index()
        self.assertTrue(any("parent_id A does not exist" in d for d in divergences),
                        divergences)

    def test_shard_without_parent_record_rejected(self):
        # R-2: fragmento sem nenhum registro-pai é inválido.
        self.import_specs([self.child()])
        shard_path = self.tasks_dir / "A.json"
        shard = json.loads(shard_path.read_text())
        shard["tasks"] = shard["tasks"][1:]
        shard["counts"] = count_tasks(shard["tasks"])
        atomic_write(shard_path, shard)
        with self.assertRaisesRegex(QueueError, "must start with the parent record"):
            load_shard(self.tasks_dir, "A")
        # P-2: o portão pré-push (`verify_index`) também acusa.
        index = json.loads(self.path.read_text())
        index["shards"]["A"]["sha256"] = digest(shard_path)
        index["shards"]["A"]["tasks"] = 1
        atomic_write(self.path, index)
        divergences = self.q.verify_index()
        self.assertTrue(any("must start with the parent record" in d for d in divergences),
                        divergences)

    def test_parent_record_in_non_a_part_rejected(self):
        # R-3: registro-pai numa parte não-`a`; e parte `a` sem o pai (R-2).
        self.import_specs([self.child("A/SCENE/one"), self.child("A/SCENE/two")])
        shard_a = load_shard(self.tasks_dir, "A")
        parent_rec, child_one, child_two = shard_a["tasks"]
        part_a = dict(shard_a, shard_id="A-a", tasks=[child_one])
        part_a["counts"] = count_tasks(part_a["tasks"])
        atomic_write(self.tasks_dir / "A-a.json", part_a)
        with self.assertRaisesRegex(QueueError, "must start with the parent record"):
            load_shard(self.tasks_dir, "A-a")
        part_b = dict(shard_a, shard_id="A-b", tasks=[parent_rec, child_two])
        part_b["counts"] = count_tasks(part_b["tasks"])
        atomic_write(self.tasks_dir / "A-b.json", part_b)
        with self.assertRaisesRegex(QueueError, "must be in part a"):
            load_shard(self.tasks_dir, "A-b")
        # P-2: o portão pré-push (`verify_index`) também acusa as duas partes.
        (self.tasks_dir / "A.json").unlink()
        index = json.loads(self.path.read_text())
        index["shards"].pop("A")
        for part in ("A-a", "A-b"):
            part_path = self.tasks_dir / (part + ".json")
            index["shards"][part] = {
                "path": "reports/recon/tasks/" + part + ".json",
                "sha256": digest(part_path),
                "tasks": len(json.loads(part_path.read_text())["tasks"]),
                "revision_first": 1, "revision_last": 1, "parent": "A"}
        atomic_write(self.path, index)
        divergences = self.q.verify_index()
        self.assertTrue(any("must start with the parent record" in d for d in divergences),
                        divergences)
        self.assertTrue(any("must be in part a" in d for d in divergences), divergences)

    def test_verify_index_missing_shard_has_no_misleading_counts_divergence(self):
        # O-2: fragmento ausente gera só a divergência dele; a comparação
        # de `counts` do índice seria enganosa (recontagem incompleta).
        (self.tasks_dir / "B.json").unlink()
        self.assertEqual(self.q.verify_index(), ["shard file missing: B"])

    def test_load_shard_refuses_legacy_single_file(self):
        # O-3: `load_shard` direto também recusa com o legado presente.
        (self.tasks_dir.parent / "tasks.json").write_text("{}")
        with self.assertRaisesRegex(QueueError, "legacy single-file queue"):
            load_shard(self.tasks_dir, "A")


if __name__ == "__main__":
    unittest.main()
