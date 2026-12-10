import json
import unittest
from pathlib import Path

from scene_music_controls import build_controls
import export_scene_music as esm


def renderer(gid=10, name='Speaker', sprite='speaker', x=1):
    return dict(go_id=gid, go=name, sprite=sprite, x=x, y=2, sx=1, sy=1, rot=0)


def speaker(**extra):
    return dict(dict(component='LevelToggleableAudio', path_id=100, gameObject=10,
                     enabled=True, track=None, soundName='Loop', soundNames=[], isOn=False,
                     selfStarts=True, loop=True), **extra)


class ControlJoinTests(unittest.TestCase):
    def test_joins_by_gameobject_then_exact_export_identity(self):
        world = [renderer(10, x=1), renderer(20, x=5)]
        interior = [renderer(20, x=5), renderer(10, x=1, sprite='speaker.png')]
        controls = build_controls([speaker()], {'Loop'}, world, interior)
        self.assertEqual(controls[0]['renderers'], [1])

    def test_same_name_in_another_position_does_not_bind(self):
        controls = build_controls([speaker()], {'Loop'}, [renderer()], [renderer(x=99)])
        self.assertEqual(controls[0]['renderers'], [])
        self.assertIn('reason', controls[0])

    def test_ambiguous_renderer_is_not_guessed(self):
        for world, interior in [([renderer()], [renderer(), renderer()]),
                                ([renderer(10), renderer(20)], [renderer()])]:
            self.assertEqual(build_controls([speaker()], {'Loop'}, world, interior)[0]['renderers'], [])

    def test_missing_sprite_retains_serialized_audio_state(self):
        c = build_controls([speaker(isOn=True)], {'Loop'}, [], [])[0]
        self.assertEqual(c['renderers'], [])
        self.assertTrue(c['isOn'])
        self.assertEqual(c['track'], 'Loop')

    def test_sfx_and_disabled_components_are_not_controls(self):
        self.assertEqual(build_controls([speaker(soundName='TV'), speaker(enabled=False)],
                                        {'Loop'}, [renderer()], [renderer()]), [])

    def test_cycle_retains_serialized_order_and_initial_state(self):
        c = build_controls([speaker(component='LevelToggleableMultipleAudio', soundName='',
                                    soundNames=['Z_Loop', 'A_Loop'], isOn=True)],
                           {'Z_Loop', 'A_Loop'}, [renderer()], [renderer()])[0]
        self.assertEqual(c['tracks'], ['Z_Loop', 'A_Loop'])
        self.assertTrue(c['cycle'])
        self.assertTrue(c['isOn'])
        self.assertIsNone(c['track'])

    def test_mixed_music_and_sfx_cycle_is_not_partially_reordered(self):
        self.assertEqual(build_controls([speaker(soundName='', soundNames=['Loop', 'TV'])],
                                        {'Loop'}, [renderer()], [renderer()]), [])


class RealControlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = esm.build_all(esm.CATALOG.read_text())

    def test_real_renderer_bindings_and_clips_exist(self):
        count = 0
        for key, music in self.results.items():
            interior = json.loads((esm.DEST / key / f'{key}.json').read_text())
            seen = set()
            for control in music['speakers']:
                for index in control['renderers']:
                    self.assertNotIn(index, seen, key)
                    seen.add(index)
                    r = interior['renderers'][index]
                    self.assertTrue((esm.DEST / key / 'sprites' / (r['sprite'] + '.png')).is_file(), key)
                    count += 1
                for track in ([control['track']] if control['track'] else control['tracks']):
                    self.assertTrue((esm.DEST.parent / 'Sound/Music' / (track + '.ogg')).is_file(), track)
        self.assertEqual(count, 52)

    def test_pharmacy_is_bound_to_its_speaker(self):
        c, = self.results['pharmacy_t1s2']['speakers']
        self.assertEqual(c['renderers'], [50])
        self.assertEqual(c['tracks'], ['Doctor_Office_Loop_1', 'Doctor_Office_Loop_2'])
        self.assertTrue(c['isOn'])

    def test_exactly_five_speakers_are_unbound(self):
        self.assertEqual({key for key, result in self.results.items()
                          for c in result['speakers'] if not c['renderers']},
                         {'countryclubstreet_l187', 'jellybean_street', 'toystore', 'dentist', 'garage'})

    def test_serialized_controls_preserve_fourteen_autoplay_interiors(self):
        active = [key for key, result in self.results.items()
                  if any(c['selfStarts'] and c['isOn'] and c['track'] for c in result['speakers'])]
        self.assertEqual(len(active), 14)


if __name__ == '__main__':
    unittest.main()
