from pathlib import Path
import hashlib,json,os,platform,subprocess,sys,tarfile,time
ROOT=Path('/workspace/btests-full-suite');SPEC=ROOT/'comparative-tests/argus-v3-extension';OUT=Path('/workspace/v3-argus-native-rerun-20261219')
assert not OUT.exists();OUT.mkdir();(OUT/'logs').mkdir();run=OUT/'public-rerun';run.mkdir()
freeze=json.loads((SPEC/'FROZEN_INPUTS.json').read_text())
def verify():
 for n,h in freeze['files'].items():assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==h,n
verify(); env=dict(os.environ,PYTHONPATH=str(SPEC/'runtime'),PYTHONDONTWRITEBYTECODE='1');history=[]
def call(name,args):
 start=time.time();stdout=OUT/'logs'/(name+'.stdout');stderr=OUT/'logs'/(name+'.stderr')
 with stdout.open('w') as a,stderr.open('w') as b:cp=subprocess.run(args,cwd=SPEC/'study',env=env,stdout=a,stderr=b)
 row={'name':name,'arguments':args,'exit_code':cp.returncode,'started_at':start,'finished_at':time.time(),'stdout_sha256':hashlib.sha256(stdout.read_bytes()).hexdigest(),'stderr_sha256':hashlib.sha256(stderr.read_bytes()).hexdigest()};history.append(row);(OUT/'execution-history.json').write_text(json.dumps(history,indent=2)+'\n');print(name,cp.returncode,flush=True);verify()
 if cp.returncode:raise RuntimeError(name+' failed; retain first outputs and stop')
retained=OUT/'retained-public';retained.mkdir()
with tarfile.open(SPEC/'study/evidence/first-public-runs.tar.gz') as archive:
 assert not any('fresh' in n.lower() or 'held' in n.lower() for n in archive.getnames());archive.extractall(retained,filter='data')
call('regrade-original',[sys.executable,'-B',str(SPEC/'study/compare.py'),str(retained),str(SPEC/'study/FREEZE.json'),str(OUT/'original-regraded.json')])
a=json.loads((OUT/'original-regraded.json').read_text());b=json.loads((SPEC/'study/evidence/comparison.json').read_text());assert a==b
for arm in ['flat','chunk']:
 for mode in ['development','scale']:
  scratch=OUT/('scratch-'+arm+'-'+mode);scratch.mkdir()
  args=[sys.executable,'-B',str(SPEC/'study/replay.py'),'--arm',arm,'--prior',str(SPEC/'prior'),'--out',str(run/(arm+'-'+mode+'-first')),'--scratch',str(scratch)]
  if mode=='development':args+=['--fixture',str(SPEC/'study/development.json')]
  call(arm+'-'+mode,args)
# Independent pre-timing functional prescreen uses the same explicit public criteria.
import gzip
def load(path):
 with gzip.open(path,'rt') as f:return json.load(f)
def native(row):
 x=row['answer'];d=x.get('documentary_support') or {};return {**{k:x[k] for k in ['kind','answer_supported','diagnostic','claims','missing','text']},'reference_stage':d.get('response_stage',d.get('subject_stage'))}
dev=[{r['id']:r for p in sorted((run/(arm+'-development-first')).glob('*.json.gz')) for r in [load(p)]} for arm in ['flat','chunk']]
okay=all(r['grade'] for group in dev for r in group.values()) and all(native(row)==native(dev[1][key]) for key,row in dev[0].items())
for tier in [22,23,58,100,500,1000]:
 left,right=[load(run/(arm+'-scale-first')/('scale-'+str(tier)+'.json.gz')) for arm in ['flat','chunk']]
 okay=okay and len(left)==len(right) and all(native(a)==native(b) for a,b in zip(left,right,strict=True)) and all(r['all_citations_exact'] for r in left+right) and sum(r.get('expected_exact_link') is True for r in right)==2
(OUT/'functional-prescreen.json').write_text(json.dumps({'passed':okay,'scope':'Pre-timing public functional checks; original final comparator remains authoritative'},indent=2)+'\n');assert okay
scratch=OUT/'scratch-timing';scratch.mkdir()
call('single-worker-timing',[sys.executable,'-B',str(SPEC/'study/replay.py'),'--arm','chunk','--prior',str(SPEC/'prior'),'--out',str(run/'benchmark-first'),'--scratch',str(scratch),'--bench'])
call('compare-rerun',[sys.executable,'-B',str(SPEC/'study/compare.py'),str(run),str(SPEC/'study/FREEZE.json'),str(OUT/'comparison.json')])
result=json.loads((OUT/'comparison.json').read_text());(OUT/'REPLICATION.json').write_text(json.dumps({'source_freeze_commit':'919a7a1d5f9b54a288682eab7deb8c1beb9c6c79','original_comparison_reproduced_by_regrading':True,'functional_pass':result['functional_pass'],'efficiency_pass':result['efficiency_pass'],'performance':result['performance'],'python':sys.version,'platform':platform.platform(),'runtime_source_unchanged':True,'model_calls':0,'held_fresh_opened':False,'automatic_promotion':False,'scope':'One public native replication on this host, retaining original thresholds; no fresh held inputs or changes to primary v3 grades.'},indent=2)+'\n');print('FINISHED',result['functional_pass'],result['efficiency_pass'],flush=True)
