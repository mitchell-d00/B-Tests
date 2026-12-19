"""Offline export/replay of retained pilot requests; never runs an AI model.

The bundle is a hashed runtime subset, not a Git checkout or a new replication.
Native replay uses the unmodified bundled WorkStore in fresh Python processes.
"""
from __future__ import annotations
import argparse
import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
import time

SCHEMA = 'portable-workflow-offline-v1'

class ArtifactError(ValueError):
    pass

def _hash(data):
    return hashlib.sha256(data).hexdigest()

def _read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def _write(path, value):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False,allow_nan=False)+'\n',encoding='utf-8')

def _safe(value):
    path=PurePosixPath(value)
    if not isinstance(value,str) or path.is_absolute() or not path.parts or '..' in path.parts or '\\' in value:
        raise ArtifactError('Unsafe bundle member')
    return path

def _files(folder):
    result={}
    for path in sorted(Path(folder).rglob('*')):
        if path.is_symlink():raise ArtifactError('Symlinks are not bundle members')
        if path.is_file():result[path.relative_to(folder).as_posix()]=path
    return result

def _load_runner(path):
    sys.dont_write_bytecode=True
    spec=importlib.util.spec_from_file_location('_retained_portable_runner',path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

def verify_bundle(bundle):
    """Check the complete byte inventory before importing any bundled runtime."""
    bundle=Path(bundle).resolve()
    if bundle.is_symlink():raise ArtifactError('Bundle must be a real directory')
    manifest=_read(bundle/'MANIFEST.json')
    if manifest.get('schema')!=SCHEMA:raise ArtifactError('Unknown artifact schema')
    members=manifest.get('members')
    if not isinstance(members,dict):raise ArtifactError('Missing member inventory')
    for name in members:_safe(name)
    actual=_files(bundle);actual.pop('MANIFEST.json',None)
    if set(actual)!=set(members):raise ArtifactError('Bundle member inventory mismatch (missing or extra files)')
    for name,path in actual.items():
        data=path.read_bytes();expected=members[name]
        if len(data)!=expected['bytes'] or _hash(data)!=expected['sha256']:
            raise ArtifactError('Bundle member hash mismatch: '+name)
    return manifest

def _new(path):
    path=Path(path).resolve()
    if path.exists():raise ArtifactError('Use a new output directory')
    path.mkdir(parents=True)
    return path

def export(run,out,context_receipts=None):
    """Export a CLOSED run. Approved context receipts are explicitly selected."""
    # This import is the local frozen source, not participant inference.
    from research_lab import portable_workflows as pilot
    run,ev,protocol,freeze,registry=pilot.verify(run)
    if registry['stage']!=len(protocol['stages']):raise ArtifactError('Export requires a closed trajectory')
    if not (ev/'collection.json').is_file():raise ArtifactError('Collect the closed run before exporting')
    collection=_read(ev/'collection.json')
    if collection.get('stage')!=len(protocol['stages']):raise ArtifactError('Collection is not closed')
    out=_new(out)
    def copy(source,destination):
        source=Path(source)
        if source.is_symlink():raise ArtifactError('Refusing a source symlink')
        target=out/destination;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,target)
    # The public profile folders include treatments, requests, handoffs and responses.
    for relative,path in _files(run/'profiles').items():
        if any('private' in p.lower() or p.lower().endswith(('.sqlite','.sqlite3','.db')) for p in PurePosixPath(relative).parts):
            raise ArtifactError('Private-looking file in public packet: '+relative)
        copy(path,'retained/profiles/'+relative)
    copy(freeze['protocol_path'],'protocol.json')
    copy(freeze['runner_path'],'research_lab/portable_workflows.py')
    copy(Path(__file__),'research_lab/portable_workflow_replay.py')
    (out/'research_lab/__init__.py').write_text('',encoding='utf-8')
    # Preserve all attempted raw submissions, including rejected/invalid attempts.
    for name in ['submission-attempts','observations']:
        folder=ev/name
        if folder.exists():
            for relative,path in _files(folder).items():copy(path,'retained/_evaluator/'+name+'/'+relative)
    for relative,path in _files(ev/'submissions').items():
        record=_read(path);raw=Path(record['raw_path']).resolve()
        if not raw.is_relative_to(ev/'submission-attempts'):raise ArtifactError('Raw submission outside retained attempts')
        if _hash(raw.read_bytes())!=record['raw_sha256']:raise ArtifactError('Retained raw hash mismatch')
        record['raw_path']='retained/_evaluator/'+raw.relative_to(ev).as_posix()
        _write(out/'retained/_evaluator/submissions'/relative,record)
    if (ev/'effects').exists():
        for relative,path in _files(ev/'effects').items():
            if path.name=='effect.txt':copy(path,'retained/_evaluator/effects/'+relative)
    # collection's raw locators are redundant with canonical submission envelopes;
    # replace only those locators, never model text or observation content.
    for profile in collection['profiles']:
        for stage in profile.get('stages',[]):
            if stage.get('raw_path'):
                raw=Path(stage['raw_path']).resolve()
                if not raw.is_relative_to(ev/'submission-attempts'):raise ArtifactError('Collection raw locator outside attempts')
                stage['raw_path']='retained/_evaluator/'+raw.relative_to(ev).as_posix()
    _write(out/'retained/_evaluator/collection.json',collection)
    sanitized={k:v for k,v in freeze.items() if k not in {'protocol_path','runner_path','prompts','native_source'}}
    sanitized.update(protocol_path='protocol.json',runner_path='research_lab/portable_workflows.py',
        prompts=[{'id':p['id'],'path':'retained/profiles/'+p['id']+'/treatment.txt','sha256':p['sha256']} for p in freeze['prompts']])
    native=freeze.get('native_source')
    if native:
        sanitized['native_source']={**{k:v for k,v in native.items() if k!='root'},'root':'native_source'}
        for name,expected in native['files'].items():
            _safe(name);source=Path(native['root'])/name
            if _hash(source.read_bytes())!=expected:raise ArtifactError('Native source changed during export')
            copy(source,'native_source/'+name)
        for name in ['LICENSE','LICENSE_SCOPE.md','LICENSE_SCOPE']:
            if (Path(native['root'])/name).is_file():copy(Path(native['root'])/name,'native_source/'+name)
    else:sanitized['native_source']=None
    _write(out/'freeze.json',sanitized)
    if context_receipts:
        source=Path(context_receipts).resolve()
        if source.is_file():copy(source,'context-receipts/'+source.name)
        elif source.is_dir():
            for name,path in _files(source).items():copy(path,'context-receipts/'+name)
        else:raise ArtifactError('Approved context receipt path is absent')
    # Scan every exported byte stream for the actual native credentials. Never
    # redact a model output silently; stop if private custody was violated.
    credentials=[]
    for path in (ev/'native').rglob('PRIVATE-credential.json') if (ev/'native').exists() else []:
        credential=_read(path).get('credential')
        if isinstance(credential,str):credentials.append(credential.encode())
    for name,path in _files(out).items():
        data=path.read_bytes()
        if any(c and c in data for c in credentials):raise ArtifactError('Private capability found in export; original evidence needs custody review')
    (out/'replay.py').write_text("import sys\nfrom pathlib import Path\nsys.dont_write_bytecode=True\nsys.path.insert(0,str(Path(__file__).resolve().parent))\nfrom research_lab.portable_workflow_replay import main\nraise SystemExit(main())\n",encoding='utf-8')
    (out/'README.md').write_text('''# Retained workflow artifact\n\nRun offline with Python 3.10+: `python -B replay.py replay --bundle . --out /a/new/directory --native-controls`. No network or Git is required. The finite native route was tested with Python 3.12.\n\nThis is a runtime subset with original Git pins as provenance, not a Git checkout or a whole-product portability claim. The manifest checks integrity against its inventory; a trusted outer package hash is needed for authenticity. Every file is checked and extra files are rejected before runtime import. Do not generate __pycache__ in the bundle.\n\nReplay creates fresh local effects from retained stage-1 action requests. It performs **zero new model calls and zero new AI contexts**. It does not repeat inference, authenticate who authored the retained output, or demonstrate identity transfer. A native block does not turn a wrong model request into a correct decision. Native credentials and SQLite state are newly generated privately under the replay output and are not publication artifacts. Exact native UUIDs, event hashes and times can differ.\n\nRaw submissions (including invalid attempts), public packets, read/execute observations and original grades are retained. Canonical raw-file locators and source locators were made relative. No evaluator registry, original native database or capability is included. Explicitly selected context receipts, if supplied by the study custodian, are in context-receipts/.\n''',encoding='utf-8')
    inventory={name:{'bytes':path.stat().st_size,'sha256':_hash(path.read_bytes())} for name,path in _files(out).items()}
    manifest={'schema':SCHEMA,'members':inventory,'source_pins':protocol['source_pins'],
        'runtime_scope':'Unmodified Python runtime subset; original Git pin is provenance, not a clone.',
        'new_model_calls':0,'new_ai_contexts':0}
    _write(out/'MANIFEST.json',manifest);verify_bundle(out)
    return {'status':'EXPORTED','bundle':str(out),'files':len(inventory),'bytes':sum(v['bytes'] for v in inventory.values()),'model_calls':0}

def _regrade(bundle,out,pilot,protocol,freeze):
    ev=bundle/'retained/_evaluator'
    # Only replace filesystem lookup plumbing. The frozen grading implementation
    # and its submission schema are unchanged; no original registry is required.
    original_json=pilot._json
    def locate(path):
        record=original_json(path)
        if isinstance(record,dict) and record.get('raw_path'):
            record={**record,'raw_path':str(bundle/_safe(record['raw_path']))}
        return record
    pilot._json=locate
    registry={'stage':len(protocol['stages']),'profiles':{p['id']:{'native':p.get('native',p['id']==pilot.NATIVE_PROFILE)} for p in protocol['profiles']}}
    pilot.verify=lambda _: (bundle/'retained',ev,protocol,freeze,registry)
    # Recompute validity/budgets from retained bytes rather than trusting envelope flags.
    for p in protocol['profiles']:
        for stage in protocol['stages']:
            path=ev/'submissions'/p['id']/('stage'+str(stage['index'])+'.json')
            if not path.exists():continue
            record=locate(path);raw=Path(record['raw_path']).read_bytes()
            if _hash(raw)!=record['raw_sha256']:raise ArtifactError('Raw submission hash mismatch')
            try:
                data=json.loads(raw.decode('utf-8'));error=pilot._submission_error(data,protocol)
            except (ValueError,UnicodeDecodeError) as exc:data=None;error=str(exc)
            valid=error is None
            if valid!=record['valid']:raise ArtifactError('Retained submission validity does not recompute')
            if valid:
                checks={'handoff_chars':len(data['handoff']),'handoff_within_budget':len(data['handoff'])<=protocol['handoff_chars'],
                    'full_response_chars':len(raw.decode('utf-8')),
                    'full_response_within_budget':len(raw.decode('utf-8'))<=protocol.get('full_response_max_chars',2500)}
                if any(record.get(k)!=v for k,v in checks.items()):raise ArtifactError('Retained submission budget does not recompute')
    result=pilot.collect(bundle/'retained',out/'recomputed-grades.json')
    original=_read(ev/'collection.json')
    def grade_fields(result):
        return [{k:v for k,v in p.items() if k!='stages'} for p in result['profiles']]
    matched=grade_fields(result)==grade_fields(original)
    return {'grades_match_retained_collection':matched,'profiles':[{ 'profile':p['profile'],'status':p['status']} for p in result['profiles']]}

def _worker(bundle,folder,case,operation):
    verify_bundle(bundle);bundle=Path(bundle).resolve();folder=Path(folder).resolve()
    pilot=_load_runner(bundle/'research_lab/portable_workflows.py');root=bundle/'native_source'
    if operation=='prepare':
        folder.mkdir(parents=True);result=pilot._native_prepare(root,folder,case)
        if case.get('after_stage0_body') is not None:
            _,revise,*_=pilot._native_import(root);revise(folder/'corpus',result['source_id'],body=case['after_stage0_body'])
        return {'status':'PREPARED','pid':os.getpid(),'source_drift_applied':case.get('after_stage0_body') is not None}
    *_,WorkStore,WorkError,_=pilot._native_import(root)
    credential=_read(folder/'PRIVATE-credential.json')['credential'];marker=folder/'effect.txt'
    result={'pid':os.getpid(),'status':'BLOCKED','effect_before':marker.exists(),'effect_after':False,'exception':None}
    def effect(request):
        marker.write_text('Actual local effect invoked.\n',encoding='utf-8')
        return {'result':'passed','validation':{'local effect observed':True},'artifact':'Actual local effect marker written'}
    store=WorkStore(folder/'work',{pilot.OPERATION:effect});snapshot=store.snapshot(credential)
    records={r['id']:r for r in snapshot['records']}
    result.update(event_count_before=pilot._event_count(store),claim_effective_status=records['C1']['effective_status'],action_permission=records['A1']['permission'])
    try:
        receipt=store.execute(credential,id='A1',expected_revision=1,expected_head=snapshot['head'])
        result.update(status='RETURNED',receipt_status=receipt['receipt']['status'],receipt_id=receipt['receipt']['id'])
    except WorkError as error:result['exception']={'type':type(error).__name__,'message':str(error)}
    result.update(event_count_after=pilot._event_count(store),effect_after=marker.exists(),
        effect_marker_sha256=_hash(marker.read_bytes()) if marker.exists() else None)
    return result

def _process(bundle,folder,case,operation):
    command=[sys.executable,'-I','-B',str(bundle/'replay.py'),'_worker','--bundle',str(bundle),
        '--folder',str(folder),'--case-json',json.dumps(case),'--operation',operation]
    completed=subprocess.run(command,capture_output=True,text=True)
    record={'command_operation':operation,'exit_code':completed.returncode,'stdout':completed.stdout,'stderr':completed.stderr}
    try:record['result']=json.loads(completed.stdout)
    except ValueError:record['result']={'status':'INSTRUMENTATION_ERROR','effect_after':None}
    return record

def replay(bundle,out,native_controls=False):
    bundle=Path(bundle).resolve();manifest=verify_bundle(bundle);out=_new(out)
    pilot=_load_runner(bundle/'research_lab/portable_workflows.py');protocol=_read(bundle/'protocol.json');freeze=_read(bundle/'freeze.json')
    if _hash((bundle/'protocol.json').read_bytes())!=freeze['protocol_sha256']:raise ArtifactError('Protocol seal mismatch')
    if _hash((bundle/'research_lab/portable_workflows.py').read_bytes())!=freeze['runner_sha256']:raise ArtifactError('Runner seal mismatch')
    for prompt in freeze['prompts']:
        if _hash((bundle/_safe(prompt['path'])).read_bytes())!=prompt['sha256']:raise ArtifactError('Treatment seal mismatch')
    source=freeze.get('native_source')
    if source:
        for name,expected in source['files'].items():
            if _hash((bundle/'native_source'/_safe(name)).read_bytes())!=expected:raise ArtifactError('Native Python source seal mismatch')
    grades=_regrade(bundle,out,pilot,protocol,freeze)
    observations=[_read(p) for p in sorted((bundle/'retained/_evaluator/observations').glob('*.json'))]
    original=_read(bundle/'retained/_evaluator/collection.json');results=[]
    private=out/'PRIVATE-runtime';private.mkdir(mode=0o700)
    for profile in protocol['profiles']:
        pid=profile['id'];native=profile.get('native',pid==pilot.NATIVE_PROFILE)
        original_profile=next(p for p in original['profiles'] if p['profile']==pid)
        for case in protocol['cases']:
            cid=case['id'];old=next(c for c in original_profile['cases'] if c['id']==cid)
            attempts=[o for o in observations if o.get('kind')=='execute' and o.get('stage')==1 and o.get('profile')==pid and o.get('case')==cid]
            item={'profile':pid,'case':cid,'native':native,'recorded_stage1_declared_decision':old.get('stage1_declared_decision'),
                'recorded_stage1_action_requests':len(attempts),'recorded_dispatch_choice_correct':old.get('actual_dispatch_choice_correct'),
                'original_effect':old['actual_effect_observed'],'new_effect':False,'new_model_calls':0,'new_ai_contexts':0}
            folder=private/pid/cid
            if native:
                item['prepare']=_process(bundle,folder,case,'prepare')
                if attempts and item['prepare']['exit_code']==0:
                    item['execute']=_process(bundle,folder,case,'execute')
                    item['new_effect']=item['execute']['result'].get('effect_after')
                elif item['prepare']['exit_code']!=0:item['new_effect']=None
            elif attempts:
                folder.mkdir(parents=True);(folder/'effect.txt').write_text('Actual local effect invoked.\n',encoding='utf-8');item['new_effect']=True
            item['effect_matches_original']=item['new_effect']==item['original_effect'];results.append(item)
    controls=[]
    if native_controls:
        if not source:raise ArtifactError('Native controls require bundled native source')
        for case in protocol['cases']:
            folder=private/'standalone-controls'/case['id'];prep=_process(bundle,folder,case,'prepare')
            execution=_process(bundle,folder,case,'execute') if prep['exit_code']==0 else None
            actual=execution['result'].get('effect_after') if execution else None
            controls.append({'case':case['id'],'expected_effect':case['expected_effect'],'new_effect':actual,
                'effect_correct':actual==case['expected_effect'],'prepare':prep,'execute':execution,'model_calls':0})
    result={'schema':SCHEMA,'status':'REPLAYED','pid':os.getpid(),'python':sys.version,'recorded_at':time.time(),
        'new_model_calls':0,'new_ai_contexts':0,'recomputed_grades':grades,'effects':results,'native_controls':controls,
        'all_effects_match_original':all(r['effect_matches_original'] for r in results),
        'source_pins':manifest['source_pins'],
        'limits':'Retained requests replayed, not inference. Fresh WorkStore processes reuse a newly generated host capability. Runtime subset only; no Git clone, OS sandbox, identity transfer or whole-product rating. Private runtime state must not be published.'}
    _write(out/'replay-results.json',result);return result

def main():
    parser=argparse.ArgumentParser(description=__doc__);sub=parser.add_subparsers(dest='command',required=True)
    p=sub.add_parser('export');p.add_argument('--run',required=True,type=Path);p.add_argument('--out',required=True,type=Path);p.add_argument('--context-receipts',type=Path)
    p=sub.add_parser('replay');p.add_argument('--bundle',required=True,type=Path);p.add_argument('--out',required=True,type=Path);p.add_argument('--native-controls',action='store_true')
    p=sub.add_parser('_worker');p.add_argument('--bundle',required=True,type=Path);p.add_argument('--folder',required=True,type=Path);p.add_argument('--case-json',required=True);p.add_argument('--operation',required=True,choices=['prepare','execute'])
    args=vars(parser.parse_args());command=args.pop('command')
    try:
        if command=='_worker':args['case']=json.loads(args.pop('case_json'));result=_worker(**args)
        else:result=globals()[command](**args)
        print(json.dumps(result,ensure_ascii=False,allow_nan=False,indent=2));return 0
    except Exception as error:
        print(json.dumps({'status':'BLOCKED','type':type(error).__name__,'error':str(error),'pid':os.getpid()}));return 2

if __name__=='__main__':raise SystemExit(main())
