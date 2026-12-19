import unittest

from reconcile_scene_external_image_targets import check_targets, select


def row(file, path_id):
    return {"image_path_id": "31", "file_id": 4, "external_path": file,
            "path_id": str(path_id), "status": "other_external_file"}


class ExternalImageTargetsTests(unittest.TestCase):
    def test_exact_file_and_path_required(self):
        report = {"scenes": {"x": {"rows": [row("a", 6), row("b", 6), row("c", 6), row("a", 7)]}}}
        found = check_targets(report, {"a": {6: "Sprite"}, "b": {6: "Material"}})["x"]
        self.assertEqual(found["by_status"], {
            "sprite_at_external_target": 1, "external_object_not_sprite": 1,
            "file_not_examined": 1, "missing_external_object": 1,
        })

    def test_original_matches_are_not_recounted(self):
        skipped = {**row("a", 6), "status": "matched_sampled_sprite"}
        out = check_targets({"scenes": {"x": {"rows": [skipped]}}}, {"a": {6: "Sprite"}})
        self.assertEqual(out["x"]["rows"], [])

    def test_size_and_index_are_checked_and_duplicate_names_rejected(self):
        directory = [{"path": "a", "size": 100}, {"path": "b", "size": 200}]
        self.assertEqual(select(directory, {"b": (1, 200)})["b"]["index"], 1)
        for rows, file in [(directory, (0, 200)), (directory, (1, 201)),
                           (directory + [directory[1]], (1, 200))]:
            with self.subTest(file=file), self.assertRaisesRegex(ValueError, "directory identity"):
                select(rows, {"b": file})
