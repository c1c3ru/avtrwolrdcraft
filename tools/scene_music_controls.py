"""Join serialized music speakers to existing interior renderer indices, without name guesses.

The world export retains GameObject ids; the client export retains the renderer's name,
sprite and transform. Only a unique match across both exports is accepted. Missing artwork
stays unbound. No UnityPy or full bundle load is needed.
"""
from collections import defaultdict


def identity(row):
    return (row['go'], row['sprite'].removesuffix('.png'),
            *(round(row[k], 4) for k in ('x', 'y', 'sx', 'sy', 'rot')))


def build_controls(speakers, music_names, world_renderers, interior_renderers):
    indices = defaultdict(list)
    for index, row in enumerate(interior_renderers):
        indices[identity(row)].append(index)
    world_by_identity = defaultdict(list)
    by_go = defaultdict(list)
    for row in world_renderers:
        world_by_identity[identity(row)].append(row)
        by_go[row.get('go_id')].append(row)
    controls = []
    for speaker in speakers:
        if not speaker['enabled']:
            continue
        track, tracks = speaker['soundName'], speaker['soundNames']
        cycle = not track and bool(tracks) and all(t in music_names for t in tracks)
        if track not in music_names and not cycle:
            continue
        bound = []
        for row in by_go[speaker['gameObject']]:
            sig = identity(row)
            if len(indices[sig]) == len(world_by_identity[sig]) == 1:
                bound.extend(indices[sig])
        control = dict(component=speaker['component'], path_id=speaker['path_id'],
                       gameObject=speaker['gameObject'], renderers=sorted(set(bound)),
                       track=track or None, tracks=list(tracks) if cycle else [],
                       cycle=cycle, isOn=speaker['isOn'], selfStarts=speaker['selfStarts'],
                       loop=speaker['loop'])
        if not bound:
            control['reason'] = 'sem renderer unico nos exports world/interior atuais'
        controls.append(control)
    return controls
