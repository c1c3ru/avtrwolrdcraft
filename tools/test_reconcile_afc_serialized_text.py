import struct
import unittest
from types import SimpleNamespace as NS

from UnityPy.enums import ClassIDType

from reconcile_afc_serialized_text import SOURCE, join, raw_check, string_field


def row(id_, owner, file=SOURCE, slot=0, **fields):
    return {"_file": file, "_path_id": id_, "m_GameObject": {"m_FileID": slot, "m_PathID": owner}, **fields}


class AfcSerializedTextTests(unittest.TestCase):
    def test_join_uses_same_file_and_same_gameobject(self):
        afc = [row(1, 8, _key="test"), row(2, 8, _key="ignore")]
        text = [row(5, 8, "other", m_Text="Wrong"), row(9, 8, m_Text="Correct")]
        self.assertEqual(list(join(afc, text, "m_Text", {"test"})),
                         [("test", 8, 1, 9, "Correct")])

    def test_ambiguous_blank_or_external_is_not_claimed(self):
        afc = [row(1, 8, _key="test")]
        for text in [[row(3, 8, m_Text=" ")],
                     [row(3, 8, m_Text="a"), row(4, 8, m_Text="b")],
                     [row(3, 8, slot=1, m_Text="a")]]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                list(join(afc, text, "m_Text", {"test"}))

    def test_check_requires_owner_and_length_prefixed_exact_value(self):
        data = struct.pack("<iq", 0, 8) + string_field("olá")
        objects = {1: NS(type=ClassIDType.MonoBehaviour, get_raw_data=lambda: data)}
        raw_check(objects, 8, 1, "olá")
        for owner, value in [(8, "ol"), (9, "olá")]:
            with self.subTest(owner=owner, value=value), self.assertRaisesRegex(ValueError, "owner or"):
                raw_check(objects, owner, 1, value)
