#!/usr/bin/env python3
"""Recheck bounded adjacent automatic-movement findings from raw assets and saved ARM64 windows."""
import gzip, hashlib, json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[5]
OUT=Path(__file__).resolve().parent
checks=[]
def check(name, ok): checks.append({'check':name,'passed':bool(ok)})

def source_rows(cls):
 p=ROOT/'out/mb'/(cls+'.jsonl.gz')
 return p, [json.loads(line) for line in gzip.open(p,'rt')]

meta=json.loads((OUT/'adjacent-movers.json').read_text())
for key,expected in [('binary_sha256','b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728'),('metadata_sha256','1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6')]:
 p=ROOT/('out/recon/il2cpp/libil2cpp.so' if key=='binary_sha256' else 'out/recon/il2cpp/global-metadata.dat')
 check(key,meta[key]==expected and hashlib.sha256(p.read_bytes()).hexdigest()==expected)
for entry in meta['methods']:
 p=ROOT/entry['path'];check('method_hash:'+entry['method'],p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==entry['sha256'])
fish_path,fish=source_rows('Game.Level.LevelMovingFish')
check('fish_records',len(fish)==4 and {r['_file'] for r in fish}=={'level26','level59'})
afc_path,afc=source_rows('PazuCore.PazuCoreAddressables.AFC.AFCItweenMoveToRandomPosition')
check('AFC_component_records',len(afc)==30 and {r['_file'] for r in afc}=={'resources.assets'})
self_calls=[]
for r in afc:
 calls=r.get('_onTargetReach',{}).get('m_PersistentCalls',{}).get('m_Calls',[])
 self_calls.append(len(calls)==1 and calls[0].get('m_Target',{}).get('m_PathID')==r['_path_id'] and calls[0].get('m_MethodName')=='MoveTo' and calls[0].get('m_CallState')==2)
check('AFC_self_repeat_unityevents',len(self_calls)==30 and all(self_calls))
check('fish_gzip_hash',hashlib.sha256(fish_path.read_bytes()).hexdigest()==next(x['source_sha256'] for x in meta['serialized_components'] if x['type']=='Game.Level.LevelMovingFish'))
check('AFC_gzip_hash',hashlib.sha256(afc_path.read_bytes()).hexdigest()==next(x['source_sha256'] for x in meta['serialized_components'] if x['type']=='PazuCore.PazuCoreAddressables.AFC.AFCItweenMoveToRandomPosition'))
fish_asm=(OUT/'adjacent/LevelMovingFish_MoveFish.asm.txt').read_text()
check('fish_tween_and_repeat',all(s in fish_asm for s in ['LeanTween.moveLocalY','LeanTween.moveLocalX','LTDescr.setLoopPingPong','LeanTween.delayedCall']))
new_asm=(OUT/'adjacent/AFCItweenMoveToRandomPosition_GetNewPosition.asm.txt').read_text()
move_asm=(OUT/'adjacent/AFCItweenMoveToRandomPosition_MoveTo.asm.txt').read_text()
check('random_position_range_calls',new_asm.count('0x3cc5fe8')==2)
check('AFC_iTween_moveTo_and_completion_key', 'iTween.MoveTo' in move_asm and 'oncompleteaction' in move_asm)
callback_asm=(OUT/'adjacent/AFCItweenMoveToRandomPosition_MoveTob__12_0.asm.txt').read_text()
check('AFC_completion_invokes_UnityEvent', '0x3cda874' in callback_asm)
# Type declarations keep these movers distinct from controllable LevelAnimal/ILevelAvatar entities.
fish_stub=(ROOT/'out/cpp2il/DiffableCs/Assembly-CSharp/Game/Level/LevelMovingFish.cs').read_text()
afc_stub=(ROOT/'out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/PazuCoreAddressables/AFC/AFCItweenMoveToRandomPosition.cs').read_text()
check('fish_is_visual_component', 'class LevelMovingFish : MonoBehaviour' in fish_stub and '_fish; //Field offset: 0x20' in fish_stub)
check('AFC_is_generic_component', 'class AFCItweenMoveToRandomPosition : MonoBehaviour' in afc_stub)
extractor=OUT/'extract_ui_movers.py'
extract=subprocess.run([sys.executable,str(extractor)],cwd=ROOT,capture_output=True,text=True,timeout=120)
check('ui_mover_hierarchy_extractor',extract.returncode==0)
if extract.returncode==0:
 ui=json.loads((OUT/'ui-movers.json').read_text())
 asset=ROOT/'out/assets/resources.assets'
 check('ui_mover_asset_hash',ui['resources_assets_sha256']==hashlib.sha256(asset.read_bytes()).hexdigest())
 check('30_random_movers_joined_to_gameobjects',ui['component_count']==30 and len(ui['records'])==30 and len({r['game_object_path_id'] for r in ui['records']})==30)
 check('all_random_movers_are_balloon_recttransforms',all((r['game_object_name'].casefold().endswith('ballon') or r['game_object_name'].casefold().startswith('ballon')) and r['game_object_component_types'].count('RectTransform')==1 for r in ui['records']))
 check('all_random_movers_under_fallback_ui_roots',all(r['root_name'].startswith('Fallback_') for r in ui['records']) and sum(ui['root_counts'].values())==30)
report={'passed':all(c['passed'] for c in checks),'checks':checks,'runtime_executed':False,'scope':'serializer-backed counts and opcode/string joins for selected non-avatar movers'}
(OUT/'adjacent-validation.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'passed':report['passed'],'checks':len(checks),'failed':[c['check'] for c in checks if not c['passed']]},indent=2))
raise SystemExit(0 if report['passed'] else 1)
