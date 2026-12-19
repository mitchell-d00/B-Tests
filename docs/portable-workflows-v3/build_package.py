"""Build v3 with frozen protocols, closed evidence and byte-preserved history."""
import argparse, hashlib, json, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
PILOT={
'Portable_by_Design_v1.0.pdf':('docs/paper/Portable_by_Design_v1.0.pdf','186fe421af7a30d57f58f020978ca89fa9993a015069052fc9728f9190c26f44'),
'PORTABLE_BY_DESIGN.md':('docs/paper/PORTABLE_BY_DESIGN.md','10716b113dff8bd289ec7e34cdbee847baceaae75e1a52f3d18e57833cdbf673'),
'Portable_by_Design_v1.0_complete.zip':('papers/portable-by-design-2026-12-19/Portable_by_Design_v1.0_complete.zip','b708788d5bc2ceb341c70d37d2baf961248c903120ea3dc7b18108325dac9e6b'),
'Portable_by_Design_v1.0.1_complete.zip':('papers/portable-by-design-2026-12-19/Portable_by_Design_v1.0.1_complete.zip','5538dd1583ad6af942e554107901155a491102cd4d3ec42e0542da6fabd7912b')}
def sha(b):return hashlib.sha256(b).hexdigest()
def build(out,pilot_dir=None):
 members={}
 for n,(path,h) in PILOT.items():
  b=((pilot_dir/n) if pilot_dir else ROOT/path).read_bytes();assert sha(b)==h,n;members['pilot/'+n]=b
 selected=['comparative-tests/method-distinct-redo','comparative-tests/argus-v3-extension','docs/portable-workflows-v3','evaluation/portable-workflows-v3-2026-12-19','evaluation/method-distinct-development','evaluation/full-workflows-2026-12-19/evidence/runtime/native','LICENSE','LICENSE_SCOPE.md','research_lab/__init__.py','research_lab/method_distinct.py','research_lab/method_distinct_export.py','research_lab/v3_results.py','tests/test_method_distinct.py','tests/test_method_distinct_export.py','.github/workflows/tests.yml']
 selected += ['research_lab/fullsuite_'+n+'.py' for n in ['backend','workflows','matrix','export']]
 selected += ['tests/test_fullsuite_'+n+'.py' for n in ['backend','workflows','matrix','export']]
 for rel in selected:
  p=ROOT/rel
  assert p.exists(),rel
  for q in sorted(p.rglob('*')) if p.is_dir() else [p]:
   if q.is_symlink():raise ValueError('Symlink selected: '+str(q))
   if not q.is_file() or '__pycache__' in q.parts:continue
   n=q.relative_to(ROOT).as_posix()
   if q.suffix in {'.sqlite','.sqlite3','.db','.pyc'} or 'PRIVATE-runtime' in q.parts or q.name in {'backend-state.json','host-credential.json'}:raise ValueError('Private or generated runtime selected: '+n)
   members['full-suite/'+n]=q.read_bytes()
 old='papers/portable-workflows-v2-2026-12-19/Portable_Workflows_Pilot_and_Full_Suite_v2.0.zip';b=(ROOT/old).read_bytes()
 assert sha(b)=='5433a0a4e0c67c316972eaf8c31cc7289bbdca957560d7df424c6c2e007714ab'
 members['superseded-v2/'+Path(old).name]=b
 members['superseded-v2/CORRECTION.md']=(ROOT/'docs/full-workflows-paper/supersession/2026-12-19.md').read_bytes()
 members['README.md']=(ROOT/'docs/portable-workflows-v3/PACKAGE_README.md').read_bytes()
 freezes={}
 for name in ['method-distinct-redo','argus-v3-extension']:
  d=json.loads((ROOT/f'comparative-tests/{name}/FROZEN_INPUTS.json').read_text())
  for n,h in d['files'].items():assert sha(members['full-suite/'+n])==h,n
  freezes[name]=len(d['files'])
 manifest={'schema':'portable-workflows-complete-v3','main_freeze':'d3a7b808fdc84cf0ed199017ebaaeebf4208579f','argus_freeze':'919a7a1d5f9b54a288682eab7deb8c1beb9c6c79','verified_frozen_members':freezes,'pilot_unchanged':True,'held_material_included':False,'members':{n:{'bytes':len(b),'sha256':sha(b)} for n,b in sorted(members.items())}}
 members['MANIFEST.json']=(json.dumps(manifest,indent=2)+'\n').encode()
 out.parent.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for n,b in sorted(members.items()):
   i=zipfile.ZipInfo(n,(2026,12,19,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o100644<<16;z.writestr(i,b)
 with zipfile.ZipFile(out) as z:
  assert z.testzip() is None and set(z.namelist())==set(members)
  for n,r in manifest['members'].items():assert sha(z.read(n))==r['sha256'],n
 h=sha(out.read_bytes());out.with_suffix('.zip.sha256').write_text(h+'  '+out.name+'\n')
 print(json.dumps({'out':str(out),'members':len(members),'bytes':out.stat().st_size,'sha256':h,'freezes':freezes,'integrity':'PASSED'}))
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--pilot-dir',type=Path);p.add_argument('--out',type=Path,default=ROOT/'papers/portable-workflows-v3-2026-12-19/Portable_Workflows_v3.0_complete.zip');a=p.parse_args();build(a.out,a.pilot_dir)
