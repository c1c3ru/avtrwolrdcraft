"""Tests for build_field_offsets.py. Run: python3 -m unittest discover -s <this folder> -p 'test_*.py'"""
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_field_offsets as b  # noqa: E402

SAMPLE = """namespace Game.Things;

public class Outer
{
\tpublic struct Inner
\t{
\t\tpublic int a; //Field offset: 0x0
\t\tpublic int b; //Field offset: 0x0
\t\tpublic int c; //Field offset: 0x8

\t}

\tprivate const string Multi = "
line two"; //Field offset: 0x0
\tprivate const string Brace = "{"; //Field offset: 0x0
\tprivate int _x; //Field offset: 0x0
\tprivate int _y; //Field offset: 0x14
\tprivate static Outer Instance; //Field offset: 0x8
\t[ThreadStatic]
\tprivate static int t; //Field offset: 0x80000004
\tprivate static int bad; //Field offset: 0xFFFFFFFF
\tinternal static readonly long Blob; //Field offset: 0x270 || Has Field RVA (address hidden)

\tpublic void M() { } //Length: 4
}
"""


class ParseTests(unittest.TestCase):
    def setUp(self):
        self.ns, self.types, self.fields = b.parse_file(SAMPLE, "x.cs")
        self.by = {f["field"]: f for f in self.fields}

    def test_types_and_nesting(self):
        self.assertEqual(self.ns, "Game.Things")
        self.assertEqual([(t["kind"], t["name"], t["declaring"]) for t in self.types],
                         [("class", "Outer", []), ("struct", "Inner", ["Outer"])])

    def test_fields_lines_and_owner(self):
        self.assertEqual(len(self.fields), 11)
        self.assertEqual(self.by["a"]["cs_line"], 7)
        self.assertEqual(self.types[self.by["a"]["type_index"]]["name"], "Inner")
        self.assertEqual(self.types[self.by["_x"]["type_index"]]["name"], "Outer")

    def test_multiline_const_cites_opening_line(self):
        f = self.by["Multi"]
        self.assertTrue(f["multiline_decl"])
        self.assertEqual(f["cs_line"], 13)
        self.assertEqual(f["modifiers"], ["private", "const"])

    def test_brace_inside_string_does_not_break_nesting(self):
        self.assertEqual(self.types[self.by["_y"]["type_index"]]["name"], "Outer")

    def test_field_rva_flag(self):
        self.assertTrue(self.by["Blob"]["has_field_rva"])
        self.assertFalse(self.by["_x"]["has_field_rva"])

    def test_unbalanced_file_fails(self):
        with self.assertRaises(b.ParseError):
            b.parse_file("public class A\n{\n\tprivate int x; //Field offset: 0x10\n", "y.cs")


class ClassifyTests(unittest.TestCase):
    def test_rules(self):
        c = b.classify
        self.assertEqual(c("class", ["private", "const"], 0, False), ("const-placeholder", "unknown"))
        self.assertEqual(c("class", ["private", "static"], 0x8, False), ("static-block", "static-block"))
        self.assertEqual(c("class", ["static"], 0x80000004, False), ("thread-static-block", "thread-static-block"))
        self.assertEqual(c("class", ["static"], 0xFFFFFFFF, False), ("unknown-sentinel", "unknown"))
        self.assertEqual(c("class", ["private"], 0x14, False), ("instance", "real"))
        self.assertEqual(c("class", ["private"], 0, True), ("instance-zero-placeholder", "unknown"))
        self.assertEqual(c("struct", ["public"], 0, True), ("instance", "real"))
        self.assertEqual(c("struct", ["public"], 0, False), ("instance-zero-placeholder", "unknown"))


class CommittedOutputTests(unittest.TestCase):
    def test_versioned_outputs_are_current(self):
        root = HERE.parents[5]
        if not (root / b.SO).is_file():
            self.skipTest("libil2cpp.so not bootstrapped (tools/recon_il2cpp.py)")
        self.assertEqual(b.main(["--root", str(root), "--check"]), 0)


if __name__ == "__main__":
    unittest.main()
