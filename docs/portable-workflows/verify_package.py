"""Verify an extracted complete artifact, without importing its runtime."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys


def verify(folder):
    folder=Path(folder).resolve();manifest=json.loads((folder/'PACKAGE_MANIFEST.json').read_text())
    expected=manifest['members'];actual={}
    for path in folder.rglob('*'):
        if path.is_symlink():raise ValueError('Symlink member')
        if path.is_file():actual[path.relative_to(folder).as_posix()]=path
    actual.pop('PACKAGE_MANIFEST.json',None)
    if set(actual)!=set(expected):raise ValueError('Missing or extra package files')
    for name,record in expected.items():
        key=PurePosixPath(name)
        if key.is_absolute() or '..' in key.parts or '\\' in name:raise ValueError('Unsafe member')
        raw=actual[name].read_bytes()
        if len(raw)!=record['bytes'] or hashlib.sha256(raw).hexdigest()!=record['sha256']:
            raise ValueError('Member changed: '+name)
    return {'status':'VERIFIED','files':len(expected),'scope':'Integrity against the manifest; use a separately trusted ZIP hash for authenticity. No runtime or model executed.'}


if __name__=='__main__':
    try:print(json.dumps(verify(sys.argv[1] if len(sys.argv)>1 else '.'),indent=2))
    except Exception as error:print(json.dumps({'status':'BLOCKED','error':str(error)}));raise SystemExit(2)
