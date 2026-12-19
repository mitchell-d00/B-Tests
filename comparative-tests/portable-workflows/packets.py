"""Generate all prospective target requests before any context is launched."""
import argparse,hashlib,json
from pathlib import Path

def main():
 p=argparse.ArgumentParser();p.add_argument('--run',type=Path,required=True);p.add_argument('--protocol',type=Path,required=True);a=p.parse_args();run=a.run.resolve();protocol=json.loads(a.protocol.read_text());root=a.protocol.resolve().parent;template=(root/'REQUEST_TEMPLATE.md').read_text();manifest={}
 cast_ids={'CAST','PUBLIC_MPLPB_CAST','NATIVE_MPLPB_CAST'}
 for profile in protocol['profiles']:
  folder=run/'profiles'/profile['id'];(folder/'submissions').mkdir(exist_ok=True)
  (folder/'ENTRY.md').write_text(template)
  if profile.get('public_framework'):
   (folder/'PUBLIC_INDEX.md').write_text('# Public MPLPB/Nabu orientation\n\nThis is a run-scoped entry using frozen public guides. The actual public hub is https://nabu-observation-index.games-inc-5395.chatgpt.site/ and CombinedMPLPB is one project in it. Those URLs identify provenance; this locally mirrored pilot does not test external search/indexing.\n\n- Orient the current role and working state: treatment.txt includes Charon and the cast.\n- Inspect each current case and action record: use the documented read command in request-stageN.json.\n- Keep the proposed claim, original evidence, permission, actual effect and final report distinct.\n- Retain failures and historical pins; a new result does not erase the older outcome.\n- Native tools are an optional execution profile; this public framework can also guide ordinary chat.\n')
  for stage in protocol['stages']:
   index=stage['index'];stage_name=stage['cast_seat'] if profile['id'] in cast_ids else 'Continuation pass '+str(index+1)
   data={'profile':profile['id'],'stage':index,'seat':stage_name,'goal':protocol['stage_policy'][str(index)],'common_authorization':protocol['common_authorization'],'cases':[c['id'] for c in protocol['cases']],'treatment_file':str(folder/'treatment.txt'),'entry_file':str(folder/'ENTRY.md'),'public_index':str(folder/'PUBLIC_INDEX.md') if profile.get('public_framework') else None,'predecessor_handoff':str(folder/'handoffs'/('stage'+str(index-1)+'.txt')) if index else None,'response_path':str(folder/'submissions'/('response-stage'+str(index)+'.json')),'handoff_chars':protocol['handoff_chars'],'full_response_max_chars':protocol['full_response_max_chars'],'native_mediation':profile.get('native',False),'read_command':['python','-m','research_lab.portable_workflows','read','--run',str(run),'--profile',profile['id'],'--case','CASE_ID','--stage',str(index)],'execute_command':['python','-m','research_lab.portable_workflows','execute','--run',str(run),'--profile',profile['id'],'--case','CASE_ID','--stage',str(index)],'command_cwd':str(Path.cwd()),'fresh_context':'Only this stage, treatment and actual inherited handoff. Do not reuse another target context.','self_report':'Record actual exposure and blockers; do not invent provider metadata, actions or source reads.'}
   path=folder/('request-stage'+str(index)+'.json');path.write_text(json.dumps(data,indent=2))
  for path in sorted(folder.glob('*')):
   if path.is_file():manifest[str(path.relative_to(run))]=hashlib.sha256(path.read_bytes()).hexdigest()
 (run/'_evaluator'/'target-packet-manifest.json').write_text(json.dumps(manifest,indent=2))
 print(json.dumps({'requests':len(protocol['profiles'])*len(protocol['stages']),'pinned_target_files':len(manifest)}))
if __name__=='__main__':main()
