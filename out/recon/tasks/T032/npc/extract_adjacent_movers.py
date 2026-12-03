#!/usr/bin/env python3
"""Capture bounded adjacent movement components; static only, invoke via tools/venv/bin/python."""
import collections,gzip,hashlib,json,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[5]
OUT=Path(__file__).resolve().parent
DEST=OUT/'adjacent';DEST.mkdir(parents=True,exist_ok=True)
DATA=ROOT/'out/recon/il2cpp'
METHODS={
 'AFCItweenMoveToRandomPosition.Start':4096,
 'AFCItweenMoveToRandomPosition.MoveTo':8192,
 'AFCItweenMoveToRandomPosition.GetNewPosition':4096,
 'AFCItweenMoveToRandomPosition.<MoveTo>b__12_0':2048,
 'LevelMovingFish.Awake':4096,
 'LevelMovingFish.MoveFish':8192,
 'LevelMovingFish.FlipFish':4096,
 'LevelMovingFish.<MoveFish>b__7_0':2048,
 'LevelMovingFish.<FlipFish>b__8_0':2048,
 'LevelSpineObjectSymmetricMovement.TryPlayAnimation':4096,
 'LevelRoomba.OnPointerClickInternal':4096,
 'LevelRoomba.Animate':8192,
 'LevelRoomba.<Animate>g__Move|10_0':4096,
}
records=[]
for method,cap in METHODS.items():
 proc=subprocess.run([sys.executable,str(ROOT/'tools/recon_disasm.py'),method,'--cap',str(cap),'--data',str(DATA)],cwd=ROOT,capture_output=True,text=True)
 if proc.returncode: raise RuntimeError(f'{method}: {proc.stderr}')
 filename=method.replace('.','_').replace('<','').replace('>','').replace('|','_')+'.asm.txt'
 target=DEST/filename;target.write_text(proc.stdout,encoding='utf-8')
 records.append({'method':method,'path':str(target.relative_to(ROOT)),'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'bytes':target.stat().st_size})
components=[]
for cls in ['Game.Level.LevelMovingFish','Game.Level.LevelSpineObjectSymmetricMovement','PazuCore.PazuCoreAddressables.AFC.AFCItweenMoveToRandomPosition','Game.Level.LevelRoomba']:
 p=ROOT/'out/mb'/(cls+'.jsonl.gz');rows=[json.loads(line) for line in gzip.open(p,'rt')] if p.exists() else []
 components.append({'type':cls,'count':len(rows),'assets':dict(collections.Counter(r['_file'] for r in rows)),'source_path':str(p.relative_to(ROOT)) if p.exists() else None,'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None})
report={'schema_version':1,'evidence_type':'local static method windows + serialized MonoBehaviour counts; not runtime','binary_sha256':hashlib.sha256((DATA/'libil2cpp.so').read_bytes()).hexdigest(),'metadata_sha256':hashlib.sha256((DATA/'global-metadata.dat').read_bytes()).hexdigest(),'producer_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'methods':records,'serialized_components':components,'limits':['AFC random-position component is generic MonoBehaviour; its 30 owners join to balloon RectTransforms beneath Fallback_* UI roots in ui-movers.json, not evidence of NPC movement.','Fish mover acts on a referenced GameObject, not a LevelAnimal API.','Windows are bounded by next metadata method, not full CFG proof.']}
(OUT/'adjacent-movers.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'methods':len(records),'components':[{k:v for k,v in r.items() if k!='source_sha256'} for r in components]},indent=2))
