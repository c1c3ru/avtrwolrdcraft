import csv
import hashlib
import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import audit_t026_2087 as audit


class AuditTests(unittest.TestCase):
    def test_pinned_report(self):
        output = io.StringIO()
        with redirect_stdout(output):
            audit.main()
        expected = Path("reports/recon/audit_t026_2087.csv").read_text()
        self.assertEqual(output.getvalue(), expected)
        rows = list(csv.DictReader(io.StringIO(expected)))
        self.assertEqual(len(rows), 173)
        self.assertTrue(all(not r["owner"] and r["verdict"] == "accept" for r in rows))
        self.assertEqual(sum("reject" in r["history"] for r in rows), 49)
        self.assertEqual({r["task"].split("/")[-1] for r in rows if not r["claim_worker"]},
                         {"020017ff", "0200181c"})
        self.assertEqual(sum("different_identifiers" in r["flags"] for r in rows), 171)
        self.assertFalse(any("unverified" in r["flags"] or "mismatch" in r["flags"]
                             or "unconfirmed" in r["flags"] for r in rows))
        by_id = {r["task"]: r for r in rows}
        self.assertEqual(by_id[audit.PREFIX + "020010c1"]["history"].count("rereview_sub-batch-7="), 2)
        self.assertTrue(by_id[audit.PREFIX + "02000a00"]["history"].endswith("_round2=accept"))

    def test_conflicting_reviews_and_changed_claim(self):
        key = audit.PREFIX + "test"
        path = f"out/recon/tasks/{key}/claim.json"
        raw = json.dumps({"task": key, "worker": "user"}).encode()
        task = dict(id=key, owner=None, attempts=[dict(id="1", owner="user", state="done")],
                    evidence_refs=[dict(path=path, sha256=hashlib.sha256(raw).hexdigest())],
                    review=dict(reviewer="other", verdict="accept"))
        trail = {"test": [("round", "reject"), ("round", "accept")]}
        row = audit.reconcile(task, {path: b'{"task":"wrong","owner":"type"}'}, trail)
        self.assertEqual(set(row["flags"].split("|")), {
            "worker_missing", "claim_unverified", "claim_task_mismatch",
            "multiple_review_entries", "verdict_unconfirmed"})
        self.assertIsNone(task["owner"])
        self.assertIn("verdict_unconfirmed", audit.reconcile(task, {}, {})["flags"])
