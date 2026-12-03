#!/usr/bin/env python3
"""Enumerate registered generic alternatives for four null MoveNext definitions.

A canonical instantiation/pointer candidate does not replace the null non-generic
slot or prove a requested runtime instance/body contract.
"""
import argparse
import bisect
from collections import defaultdict
from pathlib import Path
import struct
import recon_navigation as nav
from recon_t026_flow_census import flow
import recon_t025_generics as registration

TARGETS={2009:('0x060007da','<Enumerate>d__10'),2936:('0x06000b79','<ForEachTask>d__18`1'),
         2942:('0x06000b7f','<ForEachTaskNonLinear>d__19`1'),28842:('0x060070ab','<WaitForObjects>d__6`1')}


def recover(elf,meta):
    reg=registration.verify(elf,meta);tables=reg['tables'];specs={};identities={}
    for idx,(token,owner) in TARGETS.items():
        t=meta.tables['methods'];nav.require(0<=idx<t['count'],'generic machine definition outside metadata')
        raw=struct.unpack_from('<7I4H',meta.data,t['offset']+idx*36)
        nav.require(meta.string(raw[0])=='MoveNext' and f'0x{raw[6]:08x}'==token and meta.types[raw[1]]['name']==owner,'generic machine exact metadata identity mismatch')
        identities[idx]=dict(method_definition_index=idx,token=token,name='MoveNext',declaring_type=owner,
                             declaring_type_index=raw[1],parameter_count=raw[10])
    tab=tables['method_specs'];base=int(tab['vaddr'],16)
    for i in range(tab['count']):
        raw=struct.unpack_from('<3i',elf.data,elf.offset(base+i*12,12))
        if raw[0] not in TARGETS:continue
        nav.require(all(x==-1 or 0<=x<tables['generic_insts']['count'] for x in raw[1:]),'generic machine instantiation outside registration')
        specs[i]=dict(index=i,raw=list(raw),vaddr=hex(base+i*12),definition=raw[0])
    def inst(index):
        if index==-1:return None
        tab=tables['generic_insts'];slot=int(tab['vaddr'],16)+index*8;ptr=elf.pointer(slot)
        count=struct.unpack_from('<I',elf.data,elf.offset(ptr,4))[0];nav.require(0<count<64,'generic argument count invalid')
        argv=elf.pointer(ptr+8);args=[]
        for j in range(count):
            p=elf.pointer(argv+j*8);data,bits=struct.unpack_from('<QI',elf.data,elf.offset(p,12))
            args.append(dict(pointer=hex(p),type_code=hex((bits>>16)&255),data=hex(data),bits=hex(bits),
                             interpretation='Raw Il2CppType only; no universal data-as-TypeDef assumption.'))
        return dict(index=index,argument_count=count,arguments=args)
    functions=defaultdict(list);tab=tables['generic_method_functions'];base=int(tab['vaddr'],16)
    for i in range(tab['count']):
        raw=struct.unpack_from('<4i',elf.data,elf.offset(base+i*16,16))
        if raw[0] not in specs:continue
        nav.require(0<=raw[1]<tables['generic_method_pointers']['count'],'generic machine function index outside table')
        slot=int(tables['generic_method_pointers']['vaddr'],16)+raw[1]*8;ptr=elf.pointer(slot)
        nav.require(ptr==0 or elf.executable(ptr),'generic machine function not executable')
        functions[raw[0]].append(dict(row_index=i,row=list(raw),pointer_slot=hex(slot),target=hex(ptr) if ptr else None,
                                     classification='STATIC_registered_generic_alternative_not_runtime_selection'))
    records=[]
    for idx,identity in identities.items():
        selected=[]
        for si,spec in specs.items():
            if spec['definition']!=idx:continue
            selected.append(dict(method_spec=spec,class_instantiation=inst(spec['raw'][1]),method_instantiation=inst(spec['raw'][2]),
                                 registered_functions=functions[si]))
        records.append(dict(identity=identity,method_specs=selected,direct_method_pointer_still_unresolved=True,
                            distinct_registered_targets=sorted({f['target'] for s in selected for f in s['registered_functions'] if f['target']}),
                            semantic_completion=False))
    return dict(records=records,registration=reg['registration'])


def produce(source,report,output):
    binary=(source/'libil2cpp.so').read_bytes();metadata=(source/'global-metadata.dat').read_bytes();nav.verify_pair(binary,metadata)
    elf,meta=nav.Elf(binary),nav.Metadata(metadata)
    result=recover(elf,meta)
    reg=registration.verify(elf,meta)
    pointers=reg['tables']['generic_method_pointers'];base=int(pointers['vaddr'],16)
    rows,resolve=nav.load_index(source/'metadata_methods.jsonl',elf,meta)
    starts={int(r['vaddr'],16) for r in rows if r.get('vaddr')}
    for i in range(pointers['count']):
        p=elf.pointer(base+8*i)
        if p and elf.executable(p):starts.add(p)
    starts=sorted(starts);output.mkdir(parents=True,exist_ok=True);windows=[]
    for target in sorted({t for r in result['records'] for t in r['distinct_registered_targets']}):
        begin=int(target,16);at=bisect.bisect_right(starts,begin)
        nav.require(at<len(starts),'generic target has no bounded next entry')
        stop=min(starts[at],begin+65536);offset=elf.offset(begin,stop-begin)
        data=binary[offset:offset+stop-begin];dest=output/(target[2:]+'.bin');dest.write_bytes(data)
        graph=flow(elf,begin,stop,resolve);path=output/(target[2:]+'.json');nav.atomic_json(path,graph)
        windows.append(dict(start=target,inspection_exclusive_stop=hex(stop),bytes=len(data),sha256=nav.sha(data),raw_path=str(dest),
                            local_graph=str(path),local_graph_sha256=nav.sha(path.read_bytes()),complete_body_proven=False,
                            boundary='Next known metadata or registered generic pointer; operational inspection bound, not full body proof.'))
    result['generic_target_windows']=windows
    result.update(schema_version=1,scope='Registered generic alternatives for four null MoveNext MethodDefs; no instance selection or semantic recovery',
                  native_sha256=nav.sha(binary),metadata_sha256=nav.sha(metadata),producer_sha256=nav.sha(Path(__file__).read_bytes()),
                  helpers_sha256={Path(m.__file__).name:nav.sha(Path(m.__file__).read_bytes()) for m in (nav,registration)},
                  flow_producer_sha256=nav.sha(Path(__import__('recon_t026_flow_census').__file__).read_bytes()),
                  method_index_sha256=nav.sha((source/'metadata_methods.jsonl').read_bytes()),
                  semantic_completion=False,can_close_t026=False,game_executed=False,queue_modified=False,
                  limits=['Null direct slots are not rewritten or classified as abstract/unused.',
                          'Generic registrations do not prove concrete runtime usage, requested type selection, complete bodies or generic-sharing correctness.',
                          'Raw generic argument data is preserved without assuming every type code stores a TypeDef index.'])
    nav.atomic_json(report,result);return result

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,default=nav.ROOT/'out/recon/il2cpp')
    p.add_argument('--report',type=Path,default=nav.ROOT/'reports/recon/t026_generic_machines.json')
    p.add_argument('--output',type=Path,default=nav.ROOT/'out/recon/t026-generic-machines')
    a=p.parse_args();r=produce(a.source,a.report,a.output)
    print([dict(definition=x['identity']['method_definition_index'],specs=len(x['method_specs']),targets=x['distinct_registered_targets']) for x in r['records']])
