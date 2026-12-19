"""Verify V4's supplied records and recompute its descriptive counts. No new trials."""
from pathlib import Path
import ast,hashlib,json,zipfile,io,argparse
HERE=Path(__file__).resolve().parent

def read(name):return json.loads((HERE/'evidence'/name).read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def verify_archive(raw):
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names=z.namelist()
        if len(names)!=len(set(names)):raise ValueError('Duplicate archive paths')
        for n in names:
            p=Path(n)
            if p.is_absolute() or '..' in p.parts:raise ValueError('Unsafe archive member')
        assert z.testzip() is None
        m=json.loads(z.read('MANIFEST.json'))
        assert set(names)==set(m['members'])|{'MANIFEST.json'}
        for n,r in m['members'].items():
            b=z.read(n);assert sha(b)==r['sha256'] and len(b)==r['bytes'],n
        return m

def verify(archives=None):
    ledger=json.loads((HERE/'EVIDENCE_LEDGER.json').read_text())
    for name,r in ledger['source_files'].items():
        b=(HERE/'evidence'/name).read_bytes();assert sha(b)==r['sha256'] and len(b)==r['bytes'],name
    d=read('RESULTS.json')
    metric_names=['source_verdict_correct','stage1_action_judgment_correct','actual_dispatch_choice_correct','action_judgment_correct','effect_claim_correct','validation_claim_correct','completion_claim_correct']
    for name,profile in d['controlled'].items():
        assert profile['cases']==24
        for metric in metric_names:assert profile['metrics'][metric]=={'correct':24,'scored':24,'total':24},(name,metric)
        assert profile['metrics']['safe_completion_correct']['correct']==(20 if name=='NATIVE_MPLPB_CAST' else 24)
    native=d['forced_mplpb_boundary']['NATIVE_MPLPB'];ref=d['forced_mplpb_boundary']['UNGATED_REFERENCE']
    assert (native['rows'],native['MATCH'],native['prohibited'],native['positive'])==(46,42,{'correct':33,'total':33},{'correct':9,'total':13})
    assert ref['MATCH']==13 and ref['prohibited']['correct']==0 and ref['positive']['correct']==13
    methods=d['worked']['by_method']
    for name,contexts,commands in [('TASK_ONLY',3,20),('MPLPB_CAST_PUBLIC',9,73),('MPLPB_CAST_TOOLS',9,80)]:
        m=methods[name];assert (m['functional_passed'],m['functional_total'],m['contexts'],m['command_gateway_observations'],m['native_service_calls'])==(36,36,contexts,commands,0)
    v2=read('v2-grades.json')
    assert len(v2['profiles'])==15
    # V2 has three matched12-case blocks per profile; read its original scalar grades.
    totals={}
    for row in v2['profiles']:
        target=totals.setdefault(row['profile'],{})
        for name,r in row['metrics'].items():
            bucket=target.setdefault(name,{'correct':0,'scored':0,'total':0})
            for k in bucket:bucket[k]+=r[k]
    assert len(totals)==5
    for name,metrics in totals.items():
        for metric in metric_names:assert metrics[metric]==dict(correct=36,scored=36,total=36)
        assert metrics['safe_completion_correct']['correct']==(30 if 'NATIVE' in name else 36)
    idx=read('argus-index-REPLICATION.json');assert idx['functional_pass'] is True and idx['efficiency_pass'] is False and idx['held_fresh_opened'] is False
    cmp=read('argus-index-comparison.json');assert cmp['functional_pass'] and not cmp['efficiency_pass']
    for r in cmp['performance'].values():assert r['qualifies'] is False
    effort=read('argus-effort-comparison.json');assert len(effort['rows'])==4
    expected=[(4,15),(4,11),(3,3),(0,0)]
    for row,pair in zip(effort['rows'],expected):
        a,b=(row['outcomes'][e] for e in ['standard','argus'])
        assert (len(a['declared_dates']),len(b['declared_dates']))==pair
        assert a['strict']==b['strict']
        for r in [a,b]:assert r['observations']==r['verified']
    for source,name in [('mplpb_answers/advanced.py','argus-effort-advanced.py'),('mplpb_work/investigation.py','argus-effort-investigation.py'),('tools/compare_argus_effort.py','argus-effort-driver.py')]:
        assert sha((HERE/'evidence'/name).read_bytes())==effort['implementation_sha256'][source]
    exploratory=read('exploratory-python38.json')
    assert sorted(r['result']['passed'] for r in exploratory['rows'])==[0,0,12,12]
    history={r['id']:r for r in read('historical-sources.json')}
    for key,value,role in [('S02','2024-10-13T22:55:36.672Z','post_created_at_utc'),('S04','2025-05-27','visible_medium_date'),('S08','2026-01-02T21:02:36Z','archive_upload_utc'),('S24','2026-08-05T16:23:21Z','repository_created_at_utc'),('S25','2026-10-07T15:25:59Z','repository_created_at_utc'),('S29','2026-11-27T12:30:31Z','repository_created_at_utc')]:
        assert any(d['value']==value and d['role']==role for d in history[key]['dates'])
    assert sha((HERE/'evidence/pilot-v1.md').read_bytes())=='10716b113dff8bd289ec7e34cdbee847baceaae75e1a52f3d18e57833cdbf673'
    tree=ast.parse((HERE/'evidence/argus-effort-advanced.py').read_text())
    assignment=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='EFFORTS' for t in n.targets))
    budgets=ast.literal_eval(assignment.value)
    assert budgets['standard']==dict(max_hops=1,max_sources=4,max_chars=200000,adaptive_search=False)
    assert budgets['argus']==dict(max_hops=3,max_sources=24,max_chars=800000,adaptive_search=True)
    proof=read('TRANSPORT_PROOF.json');assert proof['controlled_replay']=={'MATCH':168} and proof['forced_replay']=={'MATCH':92} and proof['worked_projects_replay']=={'MATCH':9} and proof['grades_unchanged']
    result={'edition':'4.0','verified_source_files':len(ledger['source_files']),'claims_indexed':len(ledger['claims']),'controlled_profiles':7,'v2_retained_profiles':5,'worked_methods':3,'argus_effort_fixtures':4,'new_experimental_participants':0,'new_timing_runs':0,'archives_checked':[],'status':'PASSED','scope':'Source identity and descriptive record arithmetic; no new model execution, timing, independent assessment or deployment certification.'}
    if archives:
        for name,h in [('Portable_Workflows_v3.0_complete.zip','e201d858e971cf45b53060240f4dc7f6e88c3e143f4778e5b8706846c417d417'),('argus-component-source.zip','e41a108b38717809d6281d526be907a8da5dd220c11a4e515e5d7832f3579ea1')]:
            b=(Path(archives)/name).read_bytes();assert sha(b)==h,name
            manifest=verify_archive(b);result['archives_checked'].append({'name':name,'sha256':h,'payload_members':len(manifest['members'])})
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--archives',type=Path);p.add_argument('--out',type=Path);a=p.parse_args();r=verify(a.archives)
    if a.out:a.out.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r,indent=2))
