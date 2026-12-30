"""Check this retained guide offline. No network, model or native study is run."""
import hashlib
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def main():
    manifest=json.loads((ROOT/'SHA256SUMS.json').read_text())
    actual={str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file()
            and '__pycache__' not in p.parts and p.name!='SHA256SUMS.json'}
    assert actual==set(manifest['files']), 'Missing or unexpected packet file'
    for name,expected in manifest['files'].items():
        path=ROOT/name
        assert not path.is_symlink() and path.resolve().is_relative_to(ROOT), name
        assert hashlib.sha256(path.read_bytes()).hexdigest()==expected,name
    ledger=json.loads((ROOT/'ledger.json').read_text())
    source_doc=json.loads((ROOT/'sources.json').read_text())
    assert ledger['sources']==source_doc['sources']
    sources={s['id']:s for s in ledger['sources']}
    assert len(sources)==len(ledger['sources'])
    seen=set()
    for step in ledger['steps']:
        assert set(step['depends_on'])<=seen,step['id']
        assert step['id'] not in seen
        assert set(step['source_ids'])<=set(sources)
        seen.add(step['id'])
    assert list(s['id'] for s in ledger['steps'])==['S1','S2','S3','S4','S5','S6']
    for branch in ledger['branches']:
        assert set(branch['source_ids'])<=set(sources)
        assert set(branch['from_steps'])<=seen
    assert [layer['id'] for layer in ledger['safeguards']]==['L1','L2','L3']
    for layer in ledger['safeguards']:
        assert set(layer['source_ids'])<=set(sources)
    pinned=0;snapshots=0
    for source in sources.values():
        if 'commit' in source:
            assert re.fullmatch('[0-9a-f]{40}',source['commit'])
            assert '/'+source['commit']+'/' in source['url']
            assert source['retrieval_status']=='PINNED_BYTES_FETCHED'
            pinned+=1
        else:assert 'UNPINNED' in source['remote_identity']
        for key in ['tested_runtime_commit','tested_source_commit','repair_commit']:
            if key in source:assert re.fullmatch('[0-9a-f]{40}',source[key])
        if 'snapshot_path' in source:
            content=(ROOT/source['snapshot_path']).read_bytes()
            assert hashlib.sha256(content).hexdigest()==source['snapshot_sha256']
            assert content.decode('utf-8')==source['snapshot_text']
            assert len(content)==source['snapshot_bytes']
            snapshots+=1
    text=(ROOT/'index.html').read_text()
    match=re.search(r'<script type="application/json" id="closed-ledger">(.*?)</script>',text,re.S)
    assert match and json.loads(match.group(1))==ledger,'HTML and machine ledger differ'
    assert not re.search(r'<(?:script|link|iframe|img)\b[^>]+(?:src|href)\s*=',text,re.I),'External active dependency'
    assert ledger['new_model_calls']==0 and ledger['new_native_qualification_runs']==0
    print(json.dumps(dict(status='MATCH',files=len(actual),steps=6,sources=len(sources),
                          pinned_source_artifacts=pinned,retained_snapshots=snapshots,
                          html_machine_ledger='IDENTICAL',new_model_calls=0,new_native_qualification_runs=0),indent=2))


if __name__=='__main__':main()
