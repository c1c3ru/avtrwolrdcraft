from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace as NS
import unittest

from UnityPy.enums import ClassIDType

from reconcile_datapack_sprite_refs import build, inventory, reference


def ptr(file_id, path_id):
    return NS(m_FileID=file_id, m_PathID=path_id)


class SpriteReferencesTests(unittest.TestCase):
    def test_local_lookup_preserves_large_signed_path_id_and_type(self):
        key = -(2**62)
        targets = {key: NS(type=ClassIDType.Texture2D)}
        hit = reference(ptr(0, key), ClassIDType.Texture2D, targets, [])
        self.assertEqual(hit["path_id"], str(key))
        self.assertEqual(hit["status"], "local_expected_class")
        self.assertEqual(reference(ptr(0, key), ClassIDType.SpriteAtlas, targets, [])["status"],
                         "unexpected_local_class")
        self.assertEqual(reference(ptr(0, 5), ClassIDType.Texture2D, targets, [])["status"],
                         "missing_local_object")

    def test_external_pointer_does_not_use_same_local_path_id(self):
        result = reference(ptr(1, 2), ClassIDType.Texture2D,
                           {2: NS(type=ClassIDType.Texture2D)}, [NS(path="resources.assets")])
        self.assertEqual(result["status"], "external_not_resolved")
        self.assertEqual(result["external_path"], "resources.assets")
        self.assertEqual(reference(ptr(-1, 2), ClassIDType.Texture2D, {}, [])["status"],
                         "invalid_file_id")

    def test_null_and_missing_fields_remain_distinct(self):
        sprite = NS(m_RD=NS(texture=ptr(0, 7), alphaTexture=ptr(0, 0)))
        parsed = NS(objects={5: NS(type=ClassIDType.Sprite, read=lambda: sprite),
                             7: NS(type=ClassIDType.Texture2D)}, externals=[])
        result = inventory(parsed)
        self.assertEqual(result["sprite_count"], 1)
        self.assertEqual(result["texture2d_count"], 1)
        self.assertEqual(result["by_status"], {
            "texture": {"local_expected_class": 1}, "alpha_texture": {"null": 1},
            "sprite_atlas": {"field_absent": 1},
        })

    def test_reject_wrong_bundle_before_reading_directory(self):
        with TemporaryDirectory() as tmp:
            source = Path(tmp) / "sample"
            source.write_bytes(b"UnityFS\0")
            with self.assertRaisesRegex(ValueError, "datapack size"):
                build(source)
