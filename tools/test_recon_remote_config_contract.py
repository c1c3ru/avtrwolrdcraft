"""Pins the PWC.RemoteConfig contract catalog on the real dump (skipped when the dump is absent)."""
import os
import unittest
from pathlib import Path

import recon_remote_config_contract as contract

DUMP = Path(os.environ.get('RECON_DUMP_ROOT') or contract.DEFAULT_DUMP)


@unittest.skipUnless(DUMP.is_dir(), 'dump not available (set RECON_DUMP_ROOT)')
class RemoteConfigContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = contract.build(DUMP)
        cls.types = {t['name']: t for t in cls.report['types']}

    def fields(self, name):
        return [(f['name'], f['type']) for f in self.types[name]['fields']]

    def test_counts(self):
        self.assertEqual((self.report['counts']['types'], self.report['counts']['fields']), (14, 45))

    def test_config_data_matches_the_documented_contract(self):
        self.assertEqual(self.fields('ConfigData'), [
            ('isMultiplayerEnabled', 'bool'), ('zoneBuildingItems', 'ZoneBuildingItem[]'),
            ('_hashedZoneBuildingItems', 'Dictionary<Int32, ZoneBuildingItem>'), ('liveBuildNumber', 'int'),
            ('avatarIdAvailabilityType', 'AvatarIdAvailabilityType'),
            ('shouldShowAvatarPassConsentPopup', 'bool'), ('shouldShowBirthdayWidget', 'bool'),
            ('isRTAEnabled', 'bool'), ('homeWidgetSecretsCollectionId', 'string'),
            ('packCurrencyRefundables', 'List<PackCurrencyRefundable>'),
            ('activeSecretsCollectionsIds', 'String[]'), ('<IsValid>k__BackingField', 'bool')])

    def test_price_and_promo_fields_live_under_remote_sourced_types(self):
        # PackCurrencyRefundable.price and ZoneBuildingItem's promo fields are cloud-fetched values;
        # a zero/placeholder here must never be read as the item's real/original price.
        self.assertIn(('price', 'int'), self.fields('PackCurrencyRefundable'))
        self.assertEqual(self.fields('ZoneBuildingItem'), [
            ('id', 'int'), ('iconUrl', 'string'), ('coverUrl', 'string'), ('videoUrl', 'string'),
            ('type', 'Type'), ('isFree', 'bool')])
        self.assertEqual(set(self.report['remote_sourced_types']),
                          {'ConfigData', 'ZoneBuildingItem', 'PackCurrencyRefundable', 'CloudResponse'})

    def test_cloud_response_wraps_config_data(self):
        self.assertEqual(self.fields('CloudResponse'), [('configData', 'ConfigData')])
        self.assertEqual(self.types['CloudResponse']['bases'], 'Response')

    def test_manager_holds_config_data_behind_a_non_static_backing_field(self):
        self.assertIn(('<Data>k__BackingField', 'ConfigData'), self.fields('PWCRemoteConfigManager'))

    def test_static_and_const_members_are_not_fields(self):
        # OnTextureDownloadedAction and Instance are static on PWCRemoteConfigManager; _instance is static
        # on PWCGameUpdatePopup. None of these may surface as declared instance fields.
        manager_fields = {name for name, _ in self.fields('PWCRemoteConfigManager')}
        self.assertFalse(manager_fields & {'OnTextureDownloadedAction', '<Instance>k__BackingField'})
        self.assertNotIn('_instance', {name for name, _ in self.fields('PWCGameUpdatePopup')})


if __name__ == '__main__':
    unittest.main()
