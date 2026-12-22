"""Tests for tools/recon_t026_movenext_paths.py and
tools/recon_t026_conditional_paths.py (#187).

The walker tests run on hand-encoded AArch64 words, so they need capstone but
not the pinned libil2cpp.so."""
from pathlib import Path
import struct
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t026_conditional_paths as tool  # noqa: E402
import recon_t026_movenext_paths as mp  # noqa: E402

BASE = 0x1000
RET = 0xD65F03C0


class FakeBinary:
    def __init__(self, words):
        self.code = struct.pack(f"<{len(words)}I", *words)

    def read(self, addr, size):
        off = addr - BASE
        if off < 0 or off + size > len(self.code):
            raise ValueError("outside")
        return self.code[off:off + size]

    @staticmethod
    def section_of(_):
        return "il2cpp"


class FakeIndex:
    @staticmethod
    def names(_):
        return []


def run(words, state_off=0x10, current_off=0x18, **kw):
    binary = FakeBinary(words)
    return mp.analyze(binary, FakeIndex(), BASE, BASE + 4 * len(words), state_off, current_off, **kw)


# ldr w8,[x0,#0x10]; cbz w8,+12; mov w0,#0; ret
# L0: mov w9,#1; str w9,[x0,#0x10]; str xzr,[x0,#0x18]; mov w0,#1; ret
ENUMERATOR = [0xB9401008, 0x34000068, 0x52800000, RET,
              0x52800029, 0xB9001009, 0xF9000C1F, 0x52800020, RET]

# str x0,[sp,#8]; ldr x8,[sp,#8]; movn w9,#2 (= -3); str w9,[x8,#0x10]; mov w0,#0; ret
SPILL = [0xF90007E0, 0xF94007E8, 0x12800049, 0xB9001109, 0x52800000, RET]


class WalkerTests(unittest.TestCase):
    def test_states_and_outcomes_of_a_one_yield_enumerator(self):
        states, lexical, seen = run(ENUMERATOR, classify=tool.classify_enumerator)
        self.assertEqual(list(states), ["-2", "-1", "0", "1", "2"])
        self.assertEqual(states["2"].get("probe"), "other")
        yield_ = states["0"]["outcomes"]
        self.assertEqual(len(yield_), 1)
        self.assertEqual((yield_[0]["kind"], yield_[0]["state_after"], yield_[0]["returns"]), ("yield", 1, 1))
        self.assertEqual(yield_[0]["current_writes"], ["null"])
        for s in ("-2", "-1", "1", "2"):
            o = states[s]["outcomes"]
            self.assertEqual([(x["kind"], x["state_after"]) for x in o], [("finish", "unchanged")])
        self.assertEqual(lexical, [])
        self.assertEqual(len(seen), len(ENUMERATOR))

    def test_state_stored_through_a_stack_spill_of_this(self):
        states, _, _ = run(SPILL)
        self.assertEqual(states["0"]["outcomes"][0]["state_after"], -3)
        self.assertIn("-3", states)

    def test_seeds_choose_the_starting_states(self):
        states, _, _ = run(ENUMERATOR, seeds=(5,))
        self.assertEqual(list(states), ["5", "6"])


def path(end="ret", state_after="unchanged", returns=None, calls=()):
    return {"end": end, "state_after": state_after, "returns": returns, "calls": list(calls)}


class ClassifyTests(unittest.TestCase):
    def test_enumerator(self):
        self.assertEqual(tool.classify_enumerator(path(returns=1)), "yield")
        self.assertEqual(tool.classify_enumerator(path(returns=0)), "finish")
        self.assertEqual(tool.classify_enumerator(path("noreturn_call")), "throw")
        self.assertEqual(tool.classify_enumerator(path("loop_bound")), "cut")
        self.assertEqual(tool.classify_enumerator(path(returns="unknown")), "open")

    def test_async(self):
        b = "System.Runtime.CompilerServices.AsyncTaskMethodBuilder."
        self.assertEqual(tool.classify_async(path(state_after=-2, calls=[b + "SetException"])), "fault")
        self.assertEqual(tool.classify_async(path(state_after=-2, calls=[b + "SetResult"])), "complete")
        self.assertEqual(tool.classify_async(path(state_after=1)), "suspend")
        self.assertEqual(tool.classify_async(path(state_after=-2, calls=["managed:0x10"])), "end_unnamed")
        self.assertEqual(tool.classify_async(path("noreturn_call", -1)), "throw")
        self.assertEqual(tool.classify_async(path("unresolved_br", 1)), "cut")
        self.assertEqual(tool.classify_async(path(state_after=-1)), "open")


class TextTests(unittest.TestCase):
    def test_short_name(self):
        self.assertEqual(tool.short_name("System.Object..ctor"), "Object..ctor")
        self.assertEqual(tool.short_name("UnityEngine.Time.get_deltaTime"), "Time.get_deltaTime")
        self.assertEqual(tool.short_name("Run"), "Run")

    def test_method_label(self):
        self.assertEqual(tool.method_label("System.IDisposable.Dispose"), "IDisposable.Dispose")
        self.assertEqual(tool.method_label("System.Collections.Generic.IEnumerator<System.Object>.get_Current"),
                         "IEnumerator<System.Object>.get_Current")
        self.assertEqual(tool.method_label("MoveNext"), "MoveNext")

    def test_prior_topic(self):
        self.assertEqual(tool.prior_topic("U1: the jump table at 0xb5 is unreadable"), "jump_table")
        self.assertEqual(tool.prior_topic("U5: which landing-pad stub"), "exception_regions")
        self.assertEqual(tool.prior_topic("something else"), "other")
        self.assertIsNone(tool.prior_topic(None))

    def test_diffable_fields(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            f = root / "out/cpp2il/DiffableCs/Assembly-CSharp/NS/Owner.cs"
            f.parent.mkdir(parents=True)
            f.write_text("public class Owner\n{\n\tprivate struct <Run>d__3 : IAsyncStateMachine\n\t{\n"
                         "\t\tpublic int <>1__state; //Field offset: 0x0\n"
                         "\t\tpublic Owner <>4__this; //Field offset: 0x20\n\t}\n"
                         "\tprivate int other; //Field offset: 0x10\n}\n", encoding="utf-8")
            path_, fields = tool.diffable_fields(root, "NS.Owner", "<Run>d__3")
            self.assertTrue(path_.endswith("NS/Owner.cs"))
            self.assertEqual(fields, {"<>1__state": "0x0", "<>4__this": "0x20"})
            self.assertEqual(tool.diffable_fields(root, "NS.Missing", "<Run>d__3"), (None, None))


if __name__ == "__main__":
    unittest.main()


# ldr w20,[x0,#0x10]; cmp w20,#2; cset w0,lo; ret  -> returns 1 for states 0 and 1, else 0
CSET = [0xB9401014, 0x71000A9F, 0x1A9F27E0, RET]

# Diamond repeated twice: two open conditions on x1 that join again, then
# a store of state 1 and return 1. Without merging: 4 paths; with merging,
# the second branch's join keeps one path per configuration.
#   0x1000 cbz x1, +8      (open)
#   0x1004 nop
#   0x1008 cbz x2, +8      (join point; open)
#   0x100c nop
#   0x1010 mov w9,#1 ; str w9,[x0,#0x10] ; mov w0,#1 ; ret
DIAMOND = [0xB4000041, 0xD503201F, 0xB4000042, 0xD503201F,
           0x52800029, 0xB9001009, 0x52800020, RET]


class CsetAndMergeTests(unittest.TestCase):
    def test_cset_return_is_decided_by_the_state(self):
        states, _, _ = run(CSET, classify=tool.classify_enumerator, seeds=(0, 1, 2))
        self.assertEqual(states["0"]["outcomes"][0]["returns"], 1)
        self.assertEqual(states["1"]["outcomes"][0]["returns"], 1)
        self.assertEqual(states["2"]["outcomes"][0]["returns"], 0)

    def test_merge_keeps_outcomes_and_counts_merged(self):
        plain, _, _ = run(DIAMOND, seeds=(0,))
        merged, _, _ = run(DIAMOND, seeds=(0,), merge_loops=True)
        key = lambda st: [(o["end"], o["state_after"], o["returns"]) for o in st["0"]["outcomes"]]
        self.assertEqual(key(plain), key(merged))
        self.assertEqual(plain["0"]["paths"], 4)
        # each diamond joins in the same configuration: at 0x1008 and again at
        # 0x1010 one path goes on and the other is merged
        self.assertEqual((merged["0"]["paths"], merged["0"]["merged_paths"]), (1, 2))


class SelectTests(unittest.TestCase):
    def test_scope_required_set(self):
        import json
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "reports/recon/tasks").mkdir(parents=True)
            tasks = [{"id": f"T026/STATE_MACHINE/{t}", "state": "pending", "scope": {"disposition": disp}}
                     for t, disp in (("a", "unresolved_scope_pending"), ("b", "unresolved_scope_pending"),
                                     ("c", "conditional_dependency_pending"), ("d", "unresolved_scope_pending"))]
            (root / tool.base.SHARD).write_text(json.dumps({"tasks": tasks}), encoding="utf-8")
            (root / "reports/recon/t026_scope_review_187.json").write_text(json.dumps({"rows": [
                {"task": "T026/STATE_MACHINE/a", "proposal": "required_candidate"},
                {"task": "T026/STATE_MACHINE/d", "proposal": "decision_needed"}]}), encoding="utf-8")
            (root / "reports/recon/t026_scope_decisions_187.json").write_text(json.dumps({"rows": [
                {"task": "T026/STATE_MACHINE/b", "decision": "required"},
                {"task": "T026/STATE_MACHINE/d", "decision": "excluded"}]}), encoding="utf-8")
            self.assertEqual(sorted(t["id"][-1] for t in tool.select(root, "scope_required")), ["a", "b"])
            self.assertEqual([t["id"][-1] for t in tool.select(root, "conditional")], ["c"])
