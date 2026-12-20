from pathlib import Path
import subprocess
import tempfile
import unittest

from reconcile_spine_atlas_pages import ROOT, audit, page_names, read_blobs


def atlas(*pages):
    return ("\n\n".join(f"{name}\nsize: 16,32\nfilter: Linear,Linear\nregion.png\n  xy: 0, 0"
                        for name in pages) + "\n").encode()


class SpineAtlasPageTests(unittest.TestCase):
    def setUp(self):
        self.folder = ROOT + "Test/"
        self.path = self.folder + "Test.atlas.txt"
        self.index = {"skeletons": [{"folder": "Test", "renderable": True, "pages": 2},
                                   {"folder": "NotRenderable", "renderable": False, "pages": 0}]}
        self.files = {self.folder + "one.png", self.folder + "two.png", self.path}

    def test_page_headers_ignore_region_png_names(self):
        self.assertEqual(page_names(atlas("one.png", "two.png")), ["one.png", "two.png"])

    def test_bom_crlf_and_tabs(self):
        raw = "\ufeff\r\none.png\r\n\tsize: 20, 30\r\n\tfilter: Linear, Linear\r\n"
        self.assertEqual(page_names(raw.encode()), ["one.png"])

    def test_invalid_or_unknown_format_rejected(self):
        for raw in (b"", b"region\nsize: 32,32", b"../one.png\nsize: 32,32",
                    b"one.png\nrotate: false", b"one.png\nsize: 0,32"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                page_names(raw)

    def test_exact_paths(self):
        result = audit(self.index, {self.path: atlas("one.png", "two.png")}, self.files)
        self.assertEqual(result["parsed_atlas_rows"], 1)
        self.assertEqual(result["atlas_page_declarations"], 2)
        self.assertEqual(result["exact_png_path_matches"], 2)
        self.assertEqual(result["findings"], {})

    def test_same_count_does_not_hide_wrong_path_or_case(self):
        result = audit(self.index, {self.path: atlas("one.png", "Two.png")}, self.files)
        self.assertEqual(result["exact_png_path_matches"], 1)
        self.assertEqual(result["findings"]["missing_page"],
                         [{"folder": "Test", "page": "Two.png", "case_candidates": ["two.png"]}])
        self.assertEqual(result["findings"]["unreferenced_png"],
                         [{"folder": "Test", "page": "two.png"}])

    def test_duplicate_and_count_mismatch(self):
        result = audit(self.index, {self.path: atlas("one.png", "one.png", "two.png")}, self.files)
        self.assertEqual(result["findings"]["duplicate_page"][0]["count"], 2)
        self.assertEqual(result["findings"]["index_count_mismatch"][0]["atlas"], 3)

    def test_missing_and_unrecognized_atlas_not_counted(self):
        for atlases, finding in (({}, "missing_atlas"), ({self.path: b"?"}, "unparsed_atlas")):
            with self.subTest(finding=finding):
                result = audit(self.index, atlases, self.files)
                self.assertEqual(result["parsed_atlas_rows"], 0)
                self.assertEqual(result["exact_png_path_matches"], 0)
                self.assertIn(finding, result["findings"])

    def test_git_reads_pinned_blobs_not_modified_worktree(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", "-C", tmp, *args], stderr=subprocess.STDOUT)
            git("init", "-q")
            for name, content in (("página 1.txt", b"first"), ("second.txt", b"line\nline")):
                (repo / name).write_bytes(content)
            git("add", ".")
            git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-qm", "fixture")
            commit = git("rev-parse", "HEAD").decode().strip()
            (repo / "página 1.txt").write_bytes(b"changed")
            self.assertEqual(read_blobs(repo, commit, ["página 1.txt", "second.txt"]),
                             {"página 1.txt": b"first", "second.txt": b"line\nline"})
            with self.assertRaises(ValueError):
                read_blobs(repo, commit, ["absent.txt"])


if __name__ == "__main__":
    unittest.main()
