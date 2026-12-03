from pathlib import Path
import json,hashlib,sys,re
root=Path(__file__).resolve().parents[5];sys.path.insert(0,str(root/'tools'))
from recon_il2cpp import Elf
base=root/'out/recon/il2cpp';elf=Elf((base/'libil2cpp.so').read_bytes())
native=(base/'libil2cpp.so').read_bytes();metadata=(base/'global-metadata.dat').read_bytes()
method_index=(base/'assembly_csharp_methods.jsonl').read_bytes()
rows=[json.loads(x) for x in method_index.decode().splitlines()]
out=[]
for m in rows:
 if m['name'] not in ['HasWalkingAnimations','HasRunningAnimations']:continue
 va=int(m['vaddr'],16);raw=elf.data[elf.offset(va,8):][:8]
 expected=(bytes.fromhex('e0031f2ac0035fd6') if m['name']=='HasRunningAnimations' or 'LevelTech' in m['declaring_type'] else bytes.fromhex('20008052c0035fd6'))
 assert raw==expected,(m,raw.hex())
 out.append({'type':m['declaring_type'],'method':m['name'],'slot':m['slot'],'va':m['vaddr'],'bytes':raw.hex(),'returns':raw[:4]==bytes.fromhex('20008052')})
assert len(out)==7
(root/'out/recon/tasks/T032/families/capabilities.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: 7 capability methods checked against binary bytes; all running capability false, 5 tech walking capabilities false')

# Enumerate every direct LevelAnimal subtype found in the matching Cpp2IL source
# and join its actual method overrides to version-pinned Assembly-CSharp rows.
# Byte-check all explicit walking/running/swimming capability bodies.
family='PWC.Level.LevelAnimal'
method_names={'HasWalkingAnimations','HasRunningAnimations','HasSwimmingAnimations',
              'OnBeginDragInternal','OnSyncPosition','OnMovement','OnEndDragInternal'}
by_type={}
for m in rows:
    if m['name'] in method_names:
        by_type.setdefault(m['declaring_type'],{})[m['name']]=m

expected_capability_overrides={
    ('PWC.Level.LevelAnimal','HasWalkingAnimations'):True,
    ('PWC.Level.LevelAnimal','HasRunningAnimations'):False,
    ('PWC.Level.LevelAnimal','HasSwimmingAnimations'):True,
    **{(f'Game.Level.LevelTech{x}','HasWalkingAnimations'):False for x in ['Bird','Cat','Dog','Rabbit','Robot']},
    **{(f'Game.Level.LevelTech{x}','HasSwimmingAnimations'):False for x in ['Bird','Cat','Dog','Rabbit','Robot']},
    **{(x,'HasSwimmingAnimations'):False for x in ['LevelFish','LevelCow','LevelChicken','Game.Level.LevelHorse']},
}
capability_records=[]
for (owner,name),expected in expected_capability_overrides.items():
    m=by_type[owner][name]
    va=int(m['vaddr'],16); raw=elf.data[elf.offset(va,8):][:8]
    want=bytes.fromhex('20008052c0035fd6' if expected else 'e0031f2ac0035fd6')
    assert raw==want,(owner,name,m['vaddr'],raw.hex(),want.hex())
    capability_records.append({'type':owner,'method':name,'slot':m['slot'],'va':m['vaddr'],
                               'bytes':raw.hex(),'returns':expected})
assert len([x for x in rows if x['name']=='HasSwimmingAnimations' and
            (x['declaring_type']==family or x['declaring_type'].startswith('Game.Level.LevelTech') or
             x['declaring_type'] in {'LevelFish','LevelCow','LevelChicken','Game.Level.LevelHorse'})])==10

cs_root=root/'out/cpp2il/DiffableCs/Assembly-CSharp'
declarations=[]
for source in cs_root.rglob('*.cs'):
    text=source.read_text(errors='replace')
    match=re.search(r'^public class (\w+)\s*:\s*([^\n{]+)',text,re.M)
    if not match or not re.search(r'\bLevelAnimal\b',match.group(2).split(',')[0]):
        continue
    namespace=re.search(r'^namespace ([\w.]+);',text,re.M)
    owner=(namespace.group(1)+'.' if namespace else '')+match.group(1)
    base_and_interfaces=[x.strip() for x in match.group(2).split(',')]
    declarations.append({'type':owner,'source':str(source.relative_to(root)),
                         'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
                         'direct_interfaces':base_and_interfaces[1:]})
assert len(declarations)==17, len(declarations)
declarations.sort(key=lambda x:x['type'])
base_caps={'HasWalkingAnimations':True,'HasRunningAnimations':False,'HasSwimmingAnimations':True}
species=[]
for decl in declarations:
    owner=decl['type']; overrides=by_type.get(owner,{})
    caps={}
    for name,base_value in base_caps.items():
        own=overrides.get(name)
        if own:
            value=next(x['returns'] for x in capability_records
                       if x['type']==owner and x['method']==name)
            inherited=False
        else:
            value=base_value; inherited=True
        caps[name]={'value':value,'inherited_from':family if inherited else None,
                    'override_vaddr':own.get('vaddr') if own else None}
    direct_overrides=sorted(overrides)
    tech=owner.endswith(('LevelTechBird','LevelTechCat','LevelTechDog','LevelTechRabbit','LevelTechRobot'))
    species.append({**decl,'category':'tech-animal' if tech else 'animal',
                    'implements_ILevelAvatar_directly':'ILevelAvatar' in decl['direct_interfaces'],
                    'capabilities':caps,'direct_relevant_overrides':direct_overrides,
                    'drag_locomotion':'physical-drag-only; walking animation gate false' if tech else
                                      'LevelAnimal drag movement; walking animation gate true'})
assert sum(x['implements_ILevelAvatar_directly'] for x in species)==3
assert {x['type'] for x in species if x['implements_ILevelAvatar_directly']}=={
    'Game.Level.LevelCat','Game.Level.LevelDog','Game.Level.LevelHorse'}
assert {x['type'] for x in species if not x['capabilities']['HasSwimmingAnimations']['value']}=={
    'LevelFish','LevelCow','LevelChicken','Game.Level.LevelHorse',
    'Game.Level.LevelTechBird','Game.Level.LevelTechCat','Game.Level.LevelTechDog',
    'Game.Level.LevelTechRabbit','Game.Level.LevelTechRobot'}
assert all(not x['capabilities']['HasRunningAnimations']['value'] for x in species)
walk_path=root/'out/recon/tasks/T032/families/walk-overrides.json'
walk=json.loads(walk_path.read_text())
walk_source=root/walk['component_source']
asset_source=root/'out/assets/resources.assets'
assert hashlib.sha256(walk_source.read_bytes()).hexdigest()==walk['component_source_sha256']
assert hashlib.sha256(asset_source.read_bytes()).hexdigest()==walk['resources_assets_sha256']
assert walk['component_count']==2 and {x['game_object_name'] for x in walk['instances']}=={'Crutches_01_L158','Crutches_02_L158'}
assert {x['movement_cycles_walk_override'] for x in walk['instances']}=={'Track_Animations/Forced_To_Crutch'}
species_report={'schema_version':1,'target':{
    'libil2cpp_sha256':hashlib.sha256(native).hexdigest(),
    'metadata_sha256':hashlib.sha256(metadata).hexdigest(),
    'assembly_csharp_methods_sha256':hashlib.sha256(method_index).hexdigest()},
    'evidence_scope':'all direct LevelAnimal subclasses in DiffableCs; method overrides joined to native method index; explicit capability bodies byte-checked',
    'base_type':family,'direct_subclass_count':len(species),
    'explicit_capability_bodies':capability_records,'species':species,
    'limitations':['Cpp2IL class declarations establish this direct-subclass census; not every serialized instance is linked to a scene.',
                   'ILevelAvatar is reported from each direct class declaration; runtime instantiation and NPC autonomy are separate questions.',
                   'The matrix covers drag locomotion capabilities, not every animal interaction or contextual animation.']}
(root/'out/recon/tasks/T032/families/animal-matrix.json').write_text(json.dumps(species_report,ensure_ascii=False,indent=2)+'\n')
print('PASS: 17 direct LevelAnimal subclasses classified; 10 swimming capability bodies byte-checked; 3 implement ILevelAvatar directly')
print('PASS: 2 serialized crutch walk-cycle overrides joined and source-hash checked')
