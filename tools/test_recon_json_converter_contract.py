"""Pins the PWC.Json converter contract catalog on the real dump (skipped when the dump is absent)."""
import os
import unittest
from pathlib import Path

import recon_json_converter_contract as contract

DUMP = Path(os.environ.get('RECON_DUMP_ROOT') or contract.DEFAULT_DUMP)


@unittest.skipUnless(DUMP.is_dir(), 'dump not available (set RECON_DUMP_ROOT)')
class JsonConverterContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = contract.build(DUMP)
        cls.types = {t['name']: t for t in cls.report['types']}

    def fields(self, name):
        return [(f['name'], f['type']) for f in self.types[name]['fields']]

    def test_counts(self):
        self.assertEqual((self.report['counts']['types'], self.report['counts']['fields']), (5, 10))

    def test_color_and_vector2_wire_shapes(self):
        self.assertEqual(self.fields('PJColor'), [('r', 'float'), ('g', 'float'), ('b', 'float'), ('a', 'float')])
        self.assertEqual(self.fields('PJColor32'), [('r', 'byte'), ('g', 'byte'), ('b', 'byte'), ('a', 'byte')])
        self.assertEqual(self.fields('PJVector2'), [('x', 'float'), ('y', 'float')])

    def test_converters_bridge_the_unity_struct_and_declare_no_fields(self):
        self.assertEqual(self.types['PJColorJsonConverter']['bases'], 'JsonConverter<Color>')
        self.assertEqual(self.types['PJVector2JsonConverter']['bases'], 'JsonConverter<Vector2>')
        self.assertEqual(self.fields('PJColorJsonConverter'), [])
        self.assertEqual(self.fields('PJVector2JsonConverter'), [])

    def test_wire_shapes_are_actually_consumed_outside_the_json_namespace(self):
        used_by = self.report['used_by']
        self.assertTrue(used_by, 'contract would be dead code with no consumers')
        self.assertTrue(all('PWC/Json/' not in path for path in used_by))
        self.assertIn('PWC/Multiplayer/DataTypes/MPData_Transform.cs', used_by)
        self.assertIn('PWC/Level/LevelKillArea.cs', used_by)


if __name__ == '__main__':
    unittest.main()
