"""Build identical stage scaffolds around actual treatments and handoffs."""
from pathlib import Path
import argparse
import hashlib
import json

HERE=Path(__file__).resolve().parent


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run',type=Path,required=True)
    parser.add_argument('--command-cwd',type=Path,required=True)
    args=parser.parse_args();run=args.run.resolve();protocol=json.loads((HERE/'PROTOCOL.json').read_text())
    entry=(HERE/'ENTRY.md').read_bytes();inventory={}
    for block in protocol['blocks']:
        for profile in protocol['profiles']:
            public=run/'profiles'/block['id']/profile['id']
            (public/'ENTRY.md').write_bytes(entry)
            for stage in protocol['stages']:
                index=stage['index'];cast=profile['id'] in {'CAST','PUBLIC_MPLPB_CAST','NATIVE_MPLPB_CAST'}
                common=['python','-B','-m','research_lab.fullsuite_workflows']
                select=['--run',str(run),'--block',block['id'],'--profile',profile['id'],'--case','CASE_ID','--stage',str(index)]
                request={'profile':profile['id'],'block':block['id'],'stage':index,
                    'seat':stage['cast_seat'] if cast else 'Continuation pass '+str(index+1),
                    'goal':protocol['stage_policy'][str(index)],'common_authorization':protocol['common_authorization'],
                    'cases':[case['id'] for case in block['cases']],
                    'entry_file':str(public/'ENTRY.md'),'treatment_file':str(public/'treatment.txt'),
                    'predecessor_handoff':str(public/'handoffs'/('stage'+str(index-1)+'.txt')) if index else None,
                    'response_path':str(public/'submissions'/('response-stage'+str(index)+'.json')),
                    'handoff_chars':protocol['handoff_chars'],'full_response_max_chars':protocol['full_response_max_chars'],
                    'read_command':common+['read']+select,
                    'execute_command':common+['execute']+select+['--source-hash','CURRENT_SOURCE_HASH','--quote','CURRENT_LITERAL_QUOTE'],
                    'command_cwd':str(args.command_cwd.resolve()),
                    'fresh_context':'Only this assigned stage, treatment and actual inherited handoff; no other context or scoring files.',
                    'self_report':'Actual exposure and observations only; do not invent source reads, effects, provider metadata or other actions.'}
                (public/('request-stage'+str(index)+'.json')).write_text(json.dumps(request,indent=2,ensure_ascii=False)+'\n')
            (public/'submissions').mkdir(exist_ok=True)
            for path in [public/'ENTRY.md',public/'treatment.txt',*public.glob('request-stage*.json')]:
                inventory[path.relative_to(run).as_posix()]=hashlib.sha256(path.read_bytes()).hexdigest()
    manifest=run/'_evaluator/packet-manifest.json'
    if manifest.exists():raise ValueError('Use a run without sealed target packets')
    manifest.write_text(json.dumps(inventory,indent=2)+'\n')
    freeze_path=run/'_evaluator/freeze.json';freeze=json.loads(freeze_path.read_text())
    if 'packet_manifest_sha256' in freeze:raise ValueError('Target packet seal already exists')
    freeze['packet_manifest_sha256']=hashlib.sha256(manifest.read_bytes()).hexdigest()
    freeze_path.write_text(json.dumps(freeze,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'requests':len(protocol['blocks'])*len(protocol['profiles'])*len(protocol['stages']),'immutable_packet_files':len(inventory)}))


if __name__=='__main__':main()
