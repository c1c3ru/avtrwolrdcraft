"""Pins the PWC.WorldMakerData save contract catalog on the real dump (skipped when the dump is absent)."""
import os
import unittest
from pathlib import Path

import recon_world_maker_data_contract as contract

DUMP = Path(os.environ.get('RECON_DUMP_ROOT') or contract.DEFAULT_DUMP)


@unittest.skipUnless(DUMP.is_dir(), 'dump not available (set RECON_DUMP_ROOT)')
class WorldMakerDataContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = contract.build(DUMP)
        cls.types = {t['name']: t for t in cls.report['types']}

    def fields(self, name):
        return [(f['name'], f['type']) for f in self.types[name]['fields']]

    def values(self, name):
        return [(v['name'], v['value']) for v in self.types[name]['values']]

    def test_counts(self):
        counts = self.report['counts']
        self.assertEqual((counts['types'], counts['fields'], counts['enum_values'], counts['save_keys']),
                          (6, 7, 5, 2))

    def test_house_level_street_save_shapes(self):
        self.assertEqual(self.fields('MakerHouseData'),
                          [('ID', 'string'), ('StreetType', 'WorldMakerStreetType'),
                           ('BuildingType', 'WorldMakerBuildingType'), ('MakerLevelsData', 'List<MakerLevelData>')])
        self.assertEqual(self.fields('MakerLevelData'), [('ID', 'int'), ('LevelType', 'LevelType')])
        self.assertEqual(self.fields('MakerStreetData'), [('MakerHouseIDs', 'List<String>')])

    def test_building_and_street_type_enums(self):
        self.assertEqual(self.values('WorldMakerBuildingType'), [('None', 0), ('B1', 1), ('B2', 2)])
        self.assertEqual(self.values('WorldMakerStreetType'), [('None', 0), ('S1', 1)])

    def test_manager_declares_no_instance_fields_only_statics_and_properties(self):
        self.assertEqual(self.fields('WorldMakerDataManager'), [])

    def test_playerprefs_key_prefixes_declared_on_the_manager(self):
        self.assertEqual(self.report['save_keys'], [
            {'name': 'MAKER_HOUSE_DATA_PLAYER_PREFS_KEY_PREFIX', 'value': 'WorldMakerHouseData_'},
            {'name': 'MAKER_STREET_DATA_PLAYER_PREFS_KEY_PREFIX', 'value': 'WorldMakerStreetData_'},
        ])

    def test_save_shapes_are_actually_consumed_outside_the_world_maker_data_namespace(self):
        used_by = self.report['used_by']
        self.assertTrue(used_by, 'contract would be dead code with no consumers')
        self.assertTrue(all('PWC/WorldMakerData/' not in path for path in used_by))
        self.assertIn('PWC/Street/StreetManager.cs', used_by)
        self.assertIn('PWC/World/WorldStreetEntry.cs', used_by)


if __name__ == '__main__':
    unittest.main()
