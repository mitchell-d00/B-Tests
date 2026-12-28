"""Read-only integrity and authorship/hosting inventory check; no experiment."""
from pathlib import Path
import hashlib,json,zipfile,sys
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def verify():
 m=json.loads((HERE/'PUBLICATION_MANIFEST.json').read_text())
 for n,h in m['files'].items():
  p=ROOT/n
  assert p.is_file() and sha(p.read_bytes())==h,n
 scope=json.loads((HERE/'HOSTING_SCOPE.json').read_text())
 assert len(scope['retained_external_papers'])==3
 for row in scope['retained_external_papers']:
  assert sha((ROOT/row['path']).read_bytes())==row['sha256'],row['path']
 for row in scope['withdrawn']:assert not (ROOT/row['path']).exists(),row['path']
 papers=json.loads((HERE/'AUTHOR_PAPER_CROSSWALK.json').read_text())
 assert len(papers)==26 and len({r['sha256'] for r in papers})==26
 for row in papers:
  assert row['author']=='Mitchell D. McPhetridge'
  assert sha((ROOT/row['path']).read_bytes())==row['sha256'],row['path']
 with zipfile.ZipFile(ROOT/m['return_packet']['path']) as z:
  assert z.testzip() is None
  entries=json.loads(z.read('SHA256.json'))
  assert set(entries)==set(z.namelist())-{'SHA256.json'}
  for n,h in entries.items():assert sha(z.read(n))==h,n
 print(json.dumps({'declared_files_verified':len(m['files']),'author_editions':len(papers),'withdrawals':len(scope['withdrawn']),'scope':'Integrity and hosting inventory only; original grades unchanged.'}))
if __name__=='__main__':verify()
