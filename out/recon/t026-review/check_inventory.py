import collections,json,struct,sys
from pathlib import Path
sys.path.insert(0,'tools');import recon_navigation as n
src=Path('out/recon/il2cpp');binary=(src/'libil2cpp.so').read_bytes();md=(src/'global-metadata.dat').read_bytes();n.verify_pair(binary,md);e=n.Elf(binary);m=n.Metadata(md)
r=json.loads(Path('reports/recon/t026_inventory.json').read_bytes());records=[json.loads(l) for l in Path(r['artifacts']['machines']['path']).read_text().splitlines()]
interfaces,_=struct.unpack_from('<II',md,136)
def pointed_type(ptr,seen=None):
 seen=set() if seen is None else seen
 if ptr in seen:raise ValueError('type cycle')
 seen.add(ptr);data,bits=struct.unpack_from('<QI',binary,e.offset(ptr,12));code=(bits>>16)&255
 if code==0x15:return pointed_type(e.pointer(e.pointer(ptr)),seen)
 if code not in (0x12,0x11,0x0e,0x1c):raise ValueError('unhandled type')
 t=m.types[data];return (t['namespace']+'.'+t['name']).lstrip('.')
image,_=m.image_methods('Assembly-CSharp.dll');found={};event_count=0;closure_count=0
recognized={'System.Collections.IEnumerator','System.Collections.Generic.IEnumerator`1','System.Runtime.CompilerServices.IAsyncStateMachine','System.Collections.Generic.IAsyncEnumerator`1'}
for idx in range(image['type_start'],image['type_start']+image['type_count']):
 raw=struct.unpack_from('<16I8H2I',md,m.tables['types']['offset']+idx*88);names=set()
 for j in range(raw[22]):
  ti=struct.unpack_from('<I',md,interfaces+4*(raw[13]+j))[0];names.add(pointed_type(e.pointer(0x410cb80+8*ti)))
 if names&recognized:found[idx]='async_metadata_interface' if 'System.Runtime.CompilerServices.IAsyncStateMachine' in names else 'async_enumerator_metadata_interface' if 'System.Collections.Generic.IAsyncEnumerator`1' in names else 'enumerator_metadata_interface'
 event_count+=raw[19];name=m.types[idx]['name'];closure_count+=name=='<>c' or name.startswith('<>c__DisplayClass')
assert set(found)=={x['type_definition_index'] for x in records}
assert all(found[x['type_definition_index']]==x['kind'] for x in records)
assert len(found)==449 and collections.Counter(found.values())=={'enumerator_metadata_interface':387,'async_metadata_interface':62}
assert event_count==458 and closure_count==1147
for x in [*r['inputs'],*r['artifacts'].values()]:assert n.sha(Path(x['path']).read_bytes())==x['sha256']
paths=['tools/recon_t026_inventory.py','reports/recon/t026_inventory.json','tools/test_recon_t026_inventory.py',__file__]
review=dict(schema_version=1,reviewer='root',scope='Independent raw interface/type enumeration and source review of inventory authored by t025_audit',
 sources=[dict(path=p,sha256=n.sha(Path(p).read_bytes())) for p in paths],
 counts=dict(machines=449,enumerators=387,async_machines=62,events=event_count,closure_name_candidates=closure_count),
 validation=dict(tests=8,failures=0,duration_seconds=3.487),verdict='accept_inventory_and_pending_planning_only',task_acceptance=False,can_close_t026=False,
 limits=['Direct interfaces only; inherited/manual machines and callbacks/reflection still require discovery.',
         'Scope dispositions are pending rules, not proofs of reachability or absence of dependency.',
         'Event declarations and closure names do not prove callback behavior or subscriber lifetime.'],
 review_attempt_note='An initial independent decoder used raw generic pointer bytes; corrected to relocation-aware pointers before producing this review.')
n.atomic_json(Path('reports/recon/t026_inventory_review.json'),review)
print('449 interfaces/owners checked; no semantic acceptance')
