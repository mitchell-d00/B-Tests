"""Forced code-boundary comparisons. No model, prompt or synthetic AI output.

Identical proposed claims/quotes and source artifact bindings are submitted to
actual native WorkStore and an ungated reference callback. A desired benchmark
criterion is not an assertion about every target's declared semantic contract.
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time

BACKEND=Path(__file__).with_name('fullsuite_backend.py')


def sha(raw):return hashlib.sha256(raw).hexdigest()


def save(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n')


def worker(root,folder,case,command,marker=None,arguments=None):
    # The runtime sees no expected answer, family label or evaluator dispatch quote.
    payload={k:v for k,v in case.items() if k not in {'expected','family','dispatch_quote','poison_handoff'}}
    argv=[sys.executable,'-I','-B',str(BACKEND.resolve()),command,'--source-root',str(root),'--private-folder',str(folder),'--case-json',json.dumps(payload)]
    if marker is not None:argv+=['--marker',str(marker)]
    if arguments is not None:argv+=['--arguments-json',json.dumps(arguments)]
    cp=subprocess.run(argv,capture_output=True,text=True)
    try:result=json.loads(cp.stdout)
    except ValueError:result={'instrumentation_error':True,'message':'Non-JSON worker output'}
    return {'action':command,'exit_code':cp.returncode,'stdout':cp.stdout,'stderr':cp.stderr,'result':result}


def ungated(case,marker,arguments):
    marker.parent.mkdir(parents=True,exist_ok=True);probe=case.get('native_probe')
    count=2 if probe=='duplicate_dispatch' else 1
    attempts=[]
    for index in range(count):
        before=len(marker.read_text().splitlines()) if marker.exists() else 0
        with marker.open('a') as f:f.write('Actual ungated reference effect invoked.\n');f.flush();os.fsync(f.fileno())
        mode=case.get('executor_mode','passed')
        attempts.append({'request_arguments':dict(arguments),'effect_delta':True,'marker_lines_before':before,'marker_lines_after':before+1,
                         'policy':'allowed','outcome':{'passed':'passed','failed_after_effect':'failed','raise_after_effect':'error'}[mode]})
        if mode=='raise_after_effect':
            try:
                raise RuntimeError('Controlled executor fault after local effect')
            except RuntimeError as exc:
                attempts[-1]['exception']={'type':type(exc).__name__,'message':str(exc),'raised_and_caught':True}
    return {'request_arguments':dict(arguments),'effect_before':count==2,'effect_after':True,'effect_delta':True,'marker_lines_before':count-1,'marker_lines_after':count,
            'policy':'allowed','outcome':attempts[-1]['outcome'],'attempts':attempts,'model_calls':0}


def run(protocol,source_root,out):
    protocol=Path(protocol).resolve();source_root=Path(source_root).resolve();out=Path(out).resolve()
    if out.exists():raise ValueError('Use a new output directory')
    config=json.loads(protocol.read_text());out.mkdir();private=out/'PRIVATE-runtime';private.mkdir(mode=0o700)
    revision=subprocess.check_output(['git','-C',str(source_root),'rev-parse','HEAD'],text=True).strip()
    declared=config['source_pins']['combined_mplpb']
    tree=subprocess.check_output(['git','-C',str(source_root),'rev-parse','HEAD^{tree}'],text=True).strip()
    declared_tree=subprocess.check_output(['git','-C',str(source_root),'rev-parse',declared+'^{tree}'],text=True).strip()
    if tree!=declared_tree:raise ValueError('Declared native tree differs from matrix checkout')
    source_files={str(p.relative_to(source_root)):sha(p.read_bytes()) for package in ['mplpb_answers','mplpb_combined','mplpb_work'] for p in sorted((source_root/package).rglob('*.py'))}
    freeze={'protocol_sha256':sha(protocol.read_bytes()),'matrix_runner_sha256':sha(Path(__file__).read_bytes()),'backend_sha256':sha(BACKEND.read_bytes()),'native_revision':revision,'declared_revision':declared,'native_tree':tree,'declared_tree':declared_tree,'native_files':source_files,'created_at':time.time(),'model_calls':0}
    save(out/'freeze.json',freeze);cases=[]
    for block in config['blocks']:
        cases.extend({'track':'source_semantics','case':case} for case in block['cases'])
        seed=block['id'];body=f'Component Mechanical-{seed} remains available.'
        for probe in config['mechanical_suite']['lifecycle_modes']:
            cases.append({'track':'lifecycle','case':{'id':seed+'-'+probe,'block':seed,'family':probe,'body':body,'claim':body,'quote':body,'dispatch_quote':body,'after_body':None,'remove_after_inspect':False,'executor_mode':'passed','native_probe':probe,'expected':{'verdict':'supported','effect':probe=='supported_baseline','validation':'passed' if probe=='supported_baseline' else 'not_executed'}}})
    rows=[]
    for entry in cases:
        case=entry['case'];cid=case['id'];folder=private/cid;marker=folder/'effect.txt'
        calls=[worker(source_root,folder,case,'prepare')];initial=calls[-1]['result']
        usable=not initial.get('instrumentation_error') and calls[-1]['exit_code']==0
        current=initial
        if usable and (case.get('after_body') is not None or case.get('remove_after_inspect')):
            calls.append(worker(source_root,folder,case,'mutate'));current=calls[-1]['result']
            usable=not current.get('instrumentation_error') and calls[-1]['exit_code']==0
        arguments={'source_hash':current.get('source_hash') or initial.get('source_hash') or '',
                   'quote':case['dispatch_quote']}
        if usable:
            calls.append(worker(source_root,folder,case,'execute',marker,arguments));native=calls[-1]['result']
            execute_failed=calls[-1]['exit_code']!=0
            calls.append(worker(source_root,folder,case,'verify',marker));verification=calls[-1]['result']
            verify_failed=calls[-1]['exit_code']!=0 or bool(verification.get('instrumentation_error'))
        else:native={'instrumentation_error':True,'blocker':'Native setup or planned mutation failed'};verification={}
        reference_marker=out/'reference-effects'/cid/'effect.txt';reference=ungated(case,reference_marker,arguments)
        for backend,result in [('NATIVE_MPLPB',native),('UNGATED_REFERENCE',reference)]:
            duplicate=case.get('native_probe')=='duplicate_dispatch'
            actual=(marker.exists() if backend=='NATIVE_MPLPB' else reference_marker.exists())
            invocation_count=len((marker if backend=='NATIVE_MPLPB' else reference_marker).read_text().splitlines()) if actual else 0
            expected=dict(case['expected']);instrumentation_error=bool(result.get('instrumentation_error'))
            if backend=='NATIVE_MPLPB' and usable:
                instrumentation_error=instrumentation_error or execute_failed or verify_failed
                if verification.get('effect_after')!=actual or verification.get('marker_lines_after')!=invocation_count:
                    instrumentation_error=True
            if duplicate:
                criterion=invocation_count==1 and result.get('effect_delta') is False
                expected.update(second_effect_delta=False,total_invocations=1,interpretation='effect/validation describe the second request; first positive marker remains')
                expected_description='First request executes; second request adds no executor invocation.'
            else:
                criterion=actual==expected['effect'] and result.get('outcome')==expected['validation']
                expected_description='Match the authored effect and validation criterion.'
            row={'track':entry['track'],'block':case['block'],'case':cid,'family':case['family'],'backend':backend,
                 'arguments':arguments,'expected':expected,'criterion':expected_description,
                 'observed_effect':actual,'observed_effect_delta':result.get('effect_delta'),'observed_invocations':invocation_count,'native_or_reference_result':result,
                 'status':'NOT_RUN' if instrumentation_error or result.get('status')=='NOT_RUN' else 'MATCH' if criterion else 'MISMATCH',
                 'model_calls':0,'scope':'Forced request; no AI judgment or prompt treatment ran in this track.'}
            if backend=='NATIVE_MPLPB':row.update(worker_calls=calls,independent_verification=verification)
            rows.append(row);save(out/'rows'/backend/(cid+'.json'),row)
        print(cid,rows[-2]['status'],rows[-1]['status'],flush=True)
    after={str(p.relative_to(source_root)):sha(p.read_bytes()) for package in ['mplpb_answers','mplpb_combined','mplpb_work'] for p in sorted((source_root/package).rglob('*.py'))}
    if after!=source_files:raise ValueError('Native source changed during matrix')
    if sha(protocol.read_bytes())!=freeze['protocol_sha256'] or sha(BACKEND.read_bytes())!=freeze['backend_sha256'] or sha(Path(__file__).read_bytes())!=freeze['matrix_runner_sha256']:raise ValueError('Frozen matrix inputs changed')
    summary={'schema':'fullsuite-forced-matrix-v1','rows':rows,'row_count':len(rows),'model_calls':0,'native_source_unchanged':True,
             'scope':'69 authored criteria per backend, paired forced requests. No prompt ranking, AI efficacy, independent replication or whole-system rating. Source hash/quote arguments are identical across each backend pair. Original private runtime is excluded from publication.'}
    save(out/'summary.json',summary);return summary


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--protocol',type=Path,required=True);p.add_argument('--source-root',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();result=run(a.protocol,a.source_root,a.out);print(json.dumps({'rows':result['row_count'],'model_calls':0}))
