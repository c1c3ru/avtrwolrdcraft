#!/usr/bin/env python3
"""Read-only T026 closure audit. Coverage counts never certify behavior."""
from collections import Counter
import fcntl
import json
from pathlib import Path
import recon_navigation as nav


def audit(root,report):
    path=root/'reports/recon/tasks.json'
    with path.with_suffix('.json.lock').open('a+') as lock:
        fcntl.flock(lock,fcntl.LOCK_SH)
        snapshot=path.read_bytes();queue=json.loads(snapshot);tasks={t['id']:t for t in queue['tasks']}
        parent=tasks['T026'];children=[t for t in tasks.values() if t.get('parent_id')=='T026']
        refs={};mismatches=[]
        for child in children:
            for ref in child.get('input_refs',[]):
                p=ref['path']
                if p not in refs:
                    candidate=(root/p).resolve()
                    nav.require(candidate.is_relative_to(root.resolve()),'input outside root')
                    refs[p]=nav.sha(candidate.read_bytes()) if candidate.is_file() else None
                if refs[p]!=ref['sha256']:mismatches.append(dict(task=child['id'],path=p,expected=ref['sha256'],actual=refs[p]))
        files=['t026_inventory.json','t026_flow_census.json','t026_generic_machines.json','t026_next_frame.json','t026_condition.json','t026_scheduler.json']
        loaded={};sources=[]
        for name in files:
            p=root/'reports/recon'/name;content=p.read_bytes();loaded[name]=json.loads(content)
            sources.append(dict(path=str(p.relative_to(root)),sha256=nav.sha(content)))
        inv=loaded['t026_inventory.json'];flow=loaded['t026_flow_census.json']
        blockers=[dict(id=d,state=tasks[d]['state'],reason='Parent prerequisite not accepted') for d in parent['dependencies'] if tasks[d]['state']!='done']
        if any(t['state']!='done' for t in children):blockers.append(dict(id='child-acceptance',reason='Discovered lifecycle children not all independently accepted'))
        if mismatches:blockers.append(dict(id='stale-inputs',reason='Planning input hashes changed; reconfiguration/review required'))
        if not inv.get('state_machine_discovery_complete'):blockers.append(dict(id='universe',reason='Inherited/manual machine discovery remains open'))
        if not inv.get('event_and_callback_discovery_complete'):blockers.append(dict(id='events-callbacks',reason='Event/closure candidates are not complete temporal contracts'))
        if any(not loaded[n].get('semantic_completion',False) for n in files[3:]):blockers.append(dict(id='semantic-gaps',reason='Pilot contracts retain body/helper/exception/callback/scheduler gaps'))
        result=dict(schema_version=1,task='T026',queue_revision=queue['revision'],queue_sha256=nav.sha(snapshot),parent_state=parent['state'],
                    child_counts=dict(Counter(t['state'] for t in children)),children=len(children),input_files_checked=len(refs),stale_inputs=mismatches,
                    machine_inventory=inv['counts'],bounded_flow=flow['counts'],
                    registered_generic_targets=sum(len(r['distinct_registered_targets']) for r in loaded['t026_generic_machines.json']['records']),
                    blockers=blockers,can_close_t026=False,semantic_acceptance=False,queue_modified=False,
                    sources=sources,producer_sha256=nav.sha(Path(__file__).read_bytes()),
                    limit='This auditor verifies snapshots/hash integrity and identifies missing gates; it never substitutes semantic review or makes a done decision.')
        nav.require(path.read_bytes()==snapshot,'queue changed during shared snapshot audit')
        nav.atomic_json(report,result);return result

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=nav.ROOT)
    p.add_argument('--report',type=Path,default=nav.ROOT/'reports/recon/t026_acceptance.json')
    a=p.parse_args();r=audit(a.root,a.report);print({k:r[k] for k in ['queue_revision','children','child_counts','input_files_checked','can_close_t026']})
