"""Batch 27 exclusion outputs must coexist with lifecycle reports."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import recon_t026_exclusion_review as tool


class OutputIsolationTests(unittest.TestCase):
    def test_write_and_check_do_not_touch_lifecycle_evidence(self):
        row = {"task": "T026/STATE_MACHINE/02001388", "batch": tool.BATCH}
        summary = {"children": 1, "recommendations": {}, "blocking_checks": {}, "game_code_range": []}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / "out/recon/tasks" / row["task"]
            folder.mkdir(parents=True)
            generic = {folder / "result.json": b"lifecycle result\n", folder / "notes.md": b"lifecycle notes\n"}
            for path, data in generic.items():
                path.write_bytes(data)
            with patch.object(tool, "build", return_value=([row], summary)), \
                    patch.object(tool, "notes", return_value="exclusion notes\n"), \
                    contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(tool.main(["--root", str(root)]), 0)
                for path, data in generic.items():
                    self.assertEqual(path.read_bytes(), data)
                result = folder / "exclusion_review_batch27.json"
                notes = folder / "exclusion_review_batch27.md"
                self.assertEqual(json.loads(result.read_text()), row)
                self.assertEqual(notes.read_text(), "exclusion notes\n")
                self.assertEqual(tool.main(["--root", str(root), "--check"]), 0)
                result.unlink()
                self.assertEqual(tool.main(["--root", str(root), "--check"]), 1)
                for path, data in generic.items():
                    self.assertEqual(path.read_bytes(), data)

    def test_check_rejects_generic_only_even_when_contents_match(self):
        row = {"task": "T026/STATE_MACHINE/02001388", "batch": tool.BATCH}
        summary = {"children": 1, "recommendations": {}, "blocking_checks": {}, "game_code_range": []}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / "out/recon/tasks" / row["task"]
            folder.mkdir(parents=True)
            (folder / "result.json").write_text(json.dumps(row, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
            (folder / "notes.md").write_text("exclusion notes\n")
            path = root / tool.SUMMARY
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps(summary, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
            with patch.object(tool, "build", return_value=([row], summary)), \
                    patch.object(tool, "notes", return_value="exclusion notes\n"), \
                    contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(tool.main(["--root", str(root), "--check"]), 1)

    def test_committed_batch_matches_summary_and_regenerated_notes(self):
        summary = json.loads((tool.ROOT / tool.SUMMARY).read_text(encoding="utf-8"))
        self.assertEqual(summary["children"], 45)
        self.assertEqual(summary["recommendations"], {"accept_exclusion_record": 33, "partial": 12})
        for row in summary["rows"]:
            with self.subTest(task=row["task"]):
                folder = tool.ROOT / "out/recon/tasks" / row["task"]
                result = folder / "exclusion_review_batch27.json"
                notes = folder / "exclusion_review_batch27.md"
                data = json.loads(result.read_text(encoding="utf-8"))
                self.assertEqual(data["batch"], tool.BATCH)
                self.assertEqual(data["task"], row["task"])
                self.assertEqual(data["verdict"]["recommendation"], row["recommendation"])
                self.assertEqual(data["verdict"]["blocking_checks"], row["blocking"])
                self.assertEqual(sum(data["calls_by_class"].values()), row["calls"])
                self.assertFalse(data["queue_modified"])
                self.assertFalse(data["semantic_completion"])
                # JSON is archived sorted, while the original Markdown embeds insertion-order details.
                # Normalize only embedded JSON key ordering, preserving every other line.
                self.assertEqual(result.read_text(encoding="utf-8"),
                                 json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
                self.assertEqual(self.normalize_notes(notes.read_text(encoding="utf-8")),
                                 self.normalize_notes(tool.notes(data)))

    @staticmethod
    def normalize_notes(text):
        lines = []
        for line in text.splitlines():
            if line.startswith(("- P", "- directionality_")) and " — " in line:
                prefix, detail = line.split(" — ", 1)
                line = prefix + " — " + json.dumps(json.loads(detail), ensure_ascii=False, sort_keys=True)
            lines.append(line)
        return lines
