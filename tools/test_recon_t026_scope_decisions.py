"""Tests for tools/recon_t026_scope_decisions.py (#187)."""
from pathlib import Path
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t026_scope_decisions as tool  # noqa: E402


def metadata(literals):
    """A minimal global-metadata.dat: header with the string-literal table
    at 0x40 and its data right after."""
    data = b"".join(s.encode() for s in literals)
    table, pos = b"", 0
    for s in literals:
        table += struct.pack("<II", len(s), pos)
        pos += len(s)
    lit_off = 0x40
    data_off = lit_off + len(table)
    head = struct.pack("<II", 0xFAB11BAF, 31) + struct.pack("<4I", lit_off, len(table), data_off, len(data))
    return head.ljust(lit_off, b"\0") + table + data


class LiteralTests(unittest.TestCase):
    def test_literal_index(self):
        meta = metadata(["Start", "FollowCoroutine", "Follow"])
        self.assertEqual(tool.literal_index(meta, "FollowCoroutine"), [1])
        self.assertEqual(tool.literal_index(meta, "Follow"), [2])
        self.assertEqual(tool.literal_index(meta, "Missing"), [])

    def test_usage_token_layout(self):
        self.assertEqual((tool.STRING_LITERAL_USAGE << 29) | (6399 << 1) | 1, 0xA00031FF)


class MarkdownTests(unittest.TestCase):
    def test_md_names_decision_and_answer(self):
        row = {"task": "T026/STATE_MACHINE/02000067", "machine": "<m>d__2", "owner": "LeanTester",
               "decision": "excluded", "why": "biblioteca de teste",
               "user_answer": {"answer": "Aceitar a proposta", "sent_at": "2026-12-22T00:12:00Z",
                               "message_id": "cmsg_x"},
               "owner_instances_in_assets": 0, "queue_state": "pending",
               "queue_disposition": "unresolved_scope_pending"}
        text = tool.md(row)
        self.assertIn("fica fora do escopo", text)
        self.assertIn("Aceitar a proposta", text)
        self.assertIn("`pending`", text)


if __name__ == "__main__":
    unittest.main()
