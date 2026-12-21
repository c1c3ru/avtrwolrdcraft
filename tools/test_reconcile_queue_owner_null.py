"""Tests for tools/reconcile_queue_owner_null.py (#187). Fixture queue only."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reconcile_queue_owner_null as tool  # noqa: E402


def sha(data):
    return hashlib.sha256(data).hexdigest()


class Fixture:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.tasks = []

    def write(self, rel, data):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        raw = data if isinstance(data, bytes) else json.dumps(data).encode()
        path.write_bytes(raw)
        return {"path": rel, "sha256": sha(raw)}

    def task(self, tid, *, owner=None, attempt="batch1-t026", reviewer="independent-review",
             refs=(), state="done", outputs=()):
        self.tasks.append({"id": tid, "parent_id": tid.split("/")[0], "state": state, "owner": owner,
                           "attempts": [{"owner": attempt}], "evidence_refs": list(refs),
                           "outputs": list(outputs),
                           "review": {"reviewer": reviewer, "verdict": "accept", "note": "ok"}})

    def claim(self, tid, worker="sub-batch-1", task=None):
        data = {"task": task or tid, "worker": worker, "queue_modified": False}
        if worker is None:
            del data["worker"]
        return self.write(f"out/recon/tasks/{tid}/claim.json", data)

    def save(self):
        shard = {"tasks": self.tasks}
        self.write("reports/recon/tasks/T026.json", shard)
        self.write(tool.INDEX, {"revision": 7, "shards": {"T026": {"path": "reports/recon/tasks/T026.json"}}})
        return tool.build(self.root)


def row(report, tid):
    return next(r for r in report["records"] if r["id"] == tid)


class ReconcileTests(unittest.TestCase):
    def setUp(self):
        self.f = Fixture()
        self.addCleanup(self.f.tmp.cleanup)

    def test_never_assigns_owner_and_records_worker(self):
        tid = "T026/STATE_MACHINE/01"
        self.f.task(tid, refs=[self.f.claim(tid), self.f.write(f"out/recon/tasks/{tid}/result.json", {"a": 1})])
        report = self.f.save()
        self.assertFalse(report["assigns_owner"])
        self.assertFalse(report["writes_queue"])
        r = row(report, tid)
        self.assertEqual(r["claim"]["worker"], "sub-batch-1")
        self.assertEqual(r["attempt_owners"], ["batch1-t026"])
        self.assertEqual(r["divergences"], ["claim worker differs from attempt owner"])
        self.assertTrue(r["reviewer_independent"])
        self.assertNotIn("owner", r)

    def test_ignores_records_with_owner(self):
        self.f.task("T026/STATE_MACHINE/02", owner="w", refs=[self.f.claim("T026/STATE_MACHINE/02")])
        self.assertEqual(self.f.save()["summary"]["done_owner_null"], 0)

    def test_claim_for_another_task(self):
        tid = "T026/STATE_MACHINE/03"
        self.f.task(tid, refs=[self.f.claim(tid, task="T026/STATE_MACHINE/99")])
        self.assertIn("claim task differs from record id", row(self.f.save(), tid)["divergences"])

    def test_claim_without_worker(self):
        tid = "T026/STATE_MACHINE/04"
        self.f.task(tid, refs=[self.f.claim(tid, worker=None)])
        self.assertIn("claim has no worker", row(self.f.save(), tid)["divergences"])

    def test_no_claim(self):
        tid = "T026/STATE_MACHINE/05"
        self.f.task(tid, refs=[self.f.write(f"out/recon/tasks/{tid}/result.json", {})])
        self.assertIn("no claim.json in evidence_refs", row(self.f.save(), tid)["divergences"])

    def test_hash_mismatch_and_missing_file(self):
        tid = "T026/STATE_MACHINE/06"
        claim = self.f.claim(tid)
        (self.f.root / claim["path"]).write_text("{}")
        self.f.task(tid, refs=[claim, {"path": f"out/recon/tasks/{tid}/gone.json", "sha256": "0" * 64}])
        r = row(self.f.save(), tid)
        self.assertEqual(r["claim"]["status"], "hash_mismatch")
        self.assertEqual(len(r["evidence_bad"]), 2)
        self.assertIn("evidence file missing or hash mismatch", r["divergences"])

    def test_reviewer_equal_to_worker_is_flagged(self):
        tid = "T026/STATE_MACHINE/07"
        self.f.task(tid, reviewer="sub-batch-1", refs=[self.f.claim(tid)])
        r = row(self.f.save(), tid)
        self.assertFalse(r["reviewer_independent"])
        self.assertIn("reviewer not distinct from author", r["divergences"])

    def test_done_without_evidence_reports_hashes_and_review_quotes(self):
        tid = "T024/VTABLE/census"
        result = self.f.write(f"out/recon/tasks/{tid}/result.json", {"x": 1})
        self.f.write(f"out/recon/tasks/{tid}/review.json", {"checked": result["sha256"]})
        self.f.task(tid, outputs=[result["path"], f"out/recon/tasks/{tid}/absent.jsonl"])
        report = self.f.save()
        self.assertEqual(report["summary"]["records_without_evidence"], 1)
        entry = report["records_without_evidence"][0]
        self.assertEqual(entry["declared_outputs_missing"], [f"out/recon/tasks/{tid}/absent.jsonl"])
        by_path = {f["path"]: f for f in entry["files"]}
        self.assertTrue(by_path[result["path"]]["hash_quoted_by_review_file"])
        self.assertEqual(by_path[result["path"]]["sha256"], result["sha256"])
        self.assertIn("no evidence_refs (see records_without_evidence)", row(report, tid)["divergences"])

    def test_check_detects_stale_report(self):
        tid = "T026/STATE_MACHINE/08"
        self.f.task(tid, refs=[self.f.claim(tid)])
        self.f.save()
        out = "report.json"
        self.assertEqual(tool.main(["--root", str(self.f.root), "--output", out]), 0)
        self.assertEqual(tool.main(["--root", str(self.f.root), "--output", out, "--check"]), 0)
        (self.f.root / out).write_text("{}\n")
        self.assertEqual(tool.main(["--root", str(self.f.root), "--output", out, "--check"]), 1)


class CommittedReportTests(unittest.TestCase):
    def test_committed_report_is_current(self):
        self.assertEqual(tool.main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
