import json
import unittest
from pathlib import Path
from export_phone_contacts import build, CATALOG, SOURCE, OUTPUT
from audit_interior_catalog_completeness import parse_catalog


class ContactsExportTests(unittest.TestCase):
    def test_filter_and_deduplicate_by_scene(self):
        source = {"a": {"avatars": [{"id": 8, "onPhone": True}, {"id": 2, "onPhone": False},
                                    {"id": 8, "onPhone": True}, {"id": 3, "onPhone": True}]},
                  "b": {"avatars": [{"id": 8, "onPhone": True}]}}
        self.assertEqual(build(source, {"a", "b"}), {"scenes": [
            {"key": "a", "ids": [8, 3]}, {"key": "b", "ids": [8]}]})

    def test_empty_scene_distinct_from_missing_source(self):
        self.assertEqual(build({"a": {"avatars": []}}, {"a"}), {"scenes": [{"key": "a", "ids": []}]})
        with self.assertRaises(ValueError):
            build({}, {"a"})

    def test_invalid_flag_and_id_rejected(self):
        for avatar in ({"id": 8}, {"id": 8, "onPhone": 1}, {"id": 0, "onPhone": True}):
            with self.subTest(avatar=avatar), self.assertRaises(ValueError):
                build({"a": {"avatars": [avatar]}}, {"a"})

    def test_id_must_fit_the_csharp_int32_dto(self):
        def source(id_, on_phone=True):
            return {"a": {"avatars": [{"id": id_, "onPhone": on_phone}]}}
        for id_, on_phone in [(2**31, True), (2**31, False), (10**30, True)]:
            with self.subTest(id=id_, on_phone=on_phone), self.assertRaises(ValueError):
                build(source(id_, on_phone), {"a"})
        self.assertEqual(build(source(2**31 - 1), {"a"}),
                         {"scenes": [{"key": "a", "ids": [2**31 - 1]}]})

    def test_real_catalog_and_resource_match(self):
        keys = {key for key, _, _ in parse_catalog(CATALOG.read_text())}
        actual = build(json.loads(SOURCE.read_text()), keys)
        self.assertEqual(actual, json.loads(OUTPUT.read_text()))
        scenes = {row["key"]: row["ids"] for row in actual["scenes"]}
        self.assertEqual(len(scenes), 58)
        self.assertEqual(sum(map(len, scenes.values())), 394)
        self.assertEqual(scenes["office_build_t1s3_1"], [100391, 100392, 100394, 100395, 100396, 100397])
        self.assertEqual(scenes["office_build_t1s3"], [])
        self.assertEqual(scenes["cabin"], [100003, 100004])
        self.assertEqual(len(scenes["bakery_build_t1s3"]), 8)
