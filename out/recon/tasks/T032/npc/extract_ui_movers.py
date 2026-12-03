#!/usr/bin/env python3
"""Join AFC random-position components to their resource-asset UI hierarchy."""
import gzip
import hashlib
import json
from pathlib import Path

import UnityPy

ROOT = Path(__file__).resolve().parents[5]
OUT = Path(__file__).resolve().parent
ASSET = ROOT / 'out/assets/resources.assets'
SOURCE = ROOT / 'out/mb/PazuCore.PazuCoreAddressables.AFC.AFCItweenMoveToRandomPosition.jsonl.gz'

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

rows = [json.loads(line) for line in gzip.open(SOURCE, 'rt', encoding='utf-8')]
env = UnityPy.load(str(ASSET))
objects = {obj.path_id: obj for obj in env.objects}

def typetree(path_id):
    return objects[path_id].read_typetree()

records = []
for row in rows:
    component_id = row['_path_id']
    assert row['_file'] == 'resources.assets'
    assert objects[component_id].type.name == 'MonoBehaviour'
    game_object_id = row['m_GameObject']['m_PathID']
    game_object = typetree(game_object_id)
    assert game_object['m_Name']
    component_types = [objects[c['component']['m_PathID']].type.name
                       for c in game_object['m_Component']]
    transform_ids = [c['component']['m_PathID'] for c in game_object['m_Component']
                     if objects[c['component']['m_PathID']].type.name in ('Transform', 'RectTransform')]
    assert len(transform_ids) == 1
    transform_id = transform_ids[0]
    ancestry = []
    seen = set()
    while transform_id:
        assert transform_id not in seen
        seen.add(transform_id)
        transform = typetree(transform_id)
        go_ref = transform['m_GameObject']
        assert go_ref['m_FileID'] == 0
        parent_go = typetree(go_ref['m_PathID'])
        ancestry.append({'game_object_path_id': go_ref['m_PathID'], 'name': parent_go['m_Name']})
        parent = transform.get('m_Father', {})
        assert parent.get('m_FileID', 0) == 0
        transform_id = parent.get('m_PathID', 0)
    ancestry.reverse()
    records.append({
        'component_path_id': component_id,
        'game_object_path_id': game_object_id,
        'game_object_name': game_object['m_Name'],
        'game_object_component_types': component_types,
        'hierarchy_root_to_owner': ancestry,
        'root_name': ancestry[0]['name'],
        'tween': {'range_x': row['_rangeOnX'], 'range_y': row['_rangeOnY'], 'speed': row['_speed']},
    })

assert len(records) == 30
assert len({r['component_path_id'] for r in records}) == 30
assert len({r['game_object_path_id'] for r in records}) == 30
assert all(r['game_object_name'].casefold().endswith('ballon') or
           r['game_object_name'].casefold().startswith('ballon') for r in records)
assert all(r['root_name'].startswith('Fallback_') for r in records)
assert all(r['game_object_component_types'].count('RectTransform') == 1 and
           r['game_object_component_types'].count('CanvasRenderer') == 1 for r in records)

report = {
    'schema_version': 1,
    'evidence_type': 'static Unity asset hierarchy join; not runtime',
    'resources_assets_sha256': digest(ASSET),
    'serialized_mover_source': str(SOURCE.relative_to(ROOT)),
    'serialized_mover_source_sha256': digest(SOURCE),
    'component_count': len(records),
    'classification': 'AFC random-position tween instances are balloon GameObjects below fallback UI roots; evidence does not classify them as NPC movement.',
    'root_counts': {name: sum(r['root_name'] == name for r in records)
                    for name in sorted({r['root_name'] for r in records})},
    'records': records,
    'limits': [
        'Unity asset serialization does not establish whether each fallback view was visible in a particular runtime session.',
        'Sibling MonoBehaviour script names are not resolved by this hierarchy join.',
        'A UI balloon tween is not evidence of autonomous LevelAnimal/ILevelAvatar movement.',
    ],
}
(OUT / 'ui-movers.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'components': len(records), 'roots': report['root_counts'],
                  'resources_assets_sha256': report['resources_assets_sha256']}, ensure_ascii=False))
