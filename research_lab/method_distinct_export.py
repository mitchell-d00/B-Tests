"""Export and replay closed worked-code snapshots, without new AI inference.

Transport code is developed separately from frozen treatment/scoring inputs.
Replay runs the frozen functional probes on retained final project bytes; it
does not recreate a conversation, rerun optional native calls, or authenticate
provider identity.
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / 'comparative-tests/method-distinct-redo'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads(Path(path).read_text())


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def safe(path):
    p = Path(path)
    if p.is_absolute() or '..' in p.parts or not p.parts or '\\' in str(path):
        raise ValueError('Unsafe relative member')
    return p


def manifest(folder):
    return {p.relative_to(folder).as_posix(): {'sha256': sha(p.read_bytes()), 'bytes': p.stat().st_size}
            for p in sorted(folder.rglob('*')) if p.is_file() and p != folder / 'MANIFEST.json'}


def verify(folder):
    folder = Path(folder).resolve()
    stored = read(folder / 'MANIFEST.json')['members']
    current = manifest(folder)
    if stored != current:
        raise ValueError('Worked bundle member inventory changed')
    return folder


def export(run, out):
    run, out = Path(run).resolve(), Path(out).resolve()
    if out.exists():
        raise ValueError('Use a new export directory')
    registry = read(run / '_evaluator/registry.json')
    if any(v['state'] != 'CLOSED' for v in registry['contexts'].values()):
        raise ValueError('All worked contexts must close before export')
    if any(p.is_symlink() for area in ['assignments', '_evaluator'] for p in (run / area).rglob('*')):
        raise ValueError('Source export contains a symbolic link')
    launches = read(run / '_evaluator/launches.json')
    launched = {r['context'] for r in launches['contexts']}
    if launched != set(registry['contexts']) or len(launches['contexts']) != len(launched):
        raise ValueError('Actual launch inventory is incomplete or duplicated')
    frozen = read(SPEC / 'FROZEN_INPUTS.json')
    for path, expected in frozen['files'].items():
        if sha((ROOT / path).read_bytes()) != expected:
            raise ValueError('Frozen study input drift')
    # Audit each supplied method copy against its prospectively frozen source.
    for case in registry['config']['cases']:
        for arm in registry['config']['arms']:
            public = run / 'assignments' / case['id'] / arm['code']
            if (public / 'method.txt').read_bytes() != (SPEC / arm['prompt']).read_bytes():
                raise ValueError('Participant method copy drift')
    out.mkdir()
    try:
        shutil.copytree(run / '_evaluator/objects', out / 'objects')
        shutil.copytree(run / '_evaluator/commands', out / 'commands')
        shutil.copytree(run / '_evaluator/assessments', out / 'assessments')
        shutil.copytree(run / '_evaluator/first-responses', out / 'first-responses')
        shutil.copytree(run / '_evaluator/initial-snapshots', out / 'initial-snapshots')
        shutil.copytree(run / 'assignments', out / 'assignments')
        for name in ['PROTOCOL.json', 'CLAIM_MAP.json', 'SOURCE_MANIFEST.json', 'FROZEN_INPUTS.json', 'probes.py']:
            shutil.copyfile(SPEC / name, out / name)
        shutil.copyfile(Path(__file__), out / 'method_distinct_export.py')
        shutil.copyfile(run / '_evaluator/launches.json', out / 'launches.json')
        if (run / '_evaluator/participant-clarifications.json').exists():
            shutil.copyfile(run / '_evaluator/participant-clarifications.json', out / 'participant-clarifications.json')
        write(out / 'registry.json', registry)
        for key, row in registry['contexts'].items():
            raw = (out / 'first-responses' / (key + '.md')).read_bytes()
            if sha(raw) != row['response_sha256']:
                raise ValueError('First response drift')
            if sha(Path(row['request']).read_bytes()) != row['request_sha256']:
                raise ValueError('Assigned request drift')
            for relative, digest in row['after'].items():
                safe(relative)
                obj = out / 'objects' / digest
                if sha(obj.read_bytes()) != digest:
                    raise ValueError('Snapshot object drift')
        write(out / 'ARTIFACT.json', {'schema': 'v3-worked-closed-export', 'contexts': len(registry['contexts']),
              'source_freeze': frozen['status'], 'model_calls': None, 'provider_identity_authenticated': False,
              'scope': 'Closed source snapshots and first responses; functional replay is zero inference. Optional native service outputs are observations, not replayed model choices or automatic action mediation.'})
        write(out / 'MANIFEST.json', {'schema': 'v3-worked-inventory', 'members': manifest(out)})
        verify(out)
    except Exception:
        # Preserve a failed transport attempt for diagnosis; never silently repair.
        raise
    return {'status': 'EXPORTED', 'members': len(read(out / 'MANIFEST.json')['members']), 'out': str(out)}


def replay(bundle, out):
    bundle = verify(bundle)
    out = Path(out).resolve()
    if out.exists():
        raise ValueError('Use a new replay directory')
    if bundle in out.parents:
        raise ValueError('Replay outside immutable evidence bundle')
    out.mkdir()
    registry = read(bundle / 'registry.json')
    rows = []
    for case in registry['config']['cases']:
        for arm in registry['config']['arms']:
            contexts = [v for v in registry['contexts'].values() if v['case'] == case['id'] and v['arm'] == arm['code']]
            final = max(contexts, key=lambda r: (r['epoch'], r['seat']))
            folder = out / 'projects' / case['id'] / arm['code']
            folder.mkdir(parents=True)
            for relative, digest in final['after'].items():
                path = folder / safe(relative)
                path.parent.mkdir(parents=True, exist_ok=True)
                data = (bundle / 'objects' / digest).read_bytes()
                if sha(data) != digest:
                    raise ValueError('Snapshot object digest mismatch')
                path.write_bytes(data)
            command = [sys.executable, '-I', '-B', str(bundle / 'probes.py'), '--case', case['id'], '--root', str(folder), '--epoch', str(final['epoch'])]
            proc = subprocess.run(command, capture_output=True, text=True, timeout=180,
                                  env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
            actual = json.loads(proc.stdout)
            retained = read(bundle / 'assessments' / (case['id'] + '-' + arm['code'] + '-e' + str(final['epoch']) + '.json'))['functional']
            rows.append({'case': case['id'], 'arm': arm['code'], 'status': 'MATCH' if actual == retained else 'MISMATCH',
                         'retained': retained, 'actual': actual, 'stderr': proc.stderr, 'exit_code': proc.returncode})
    result = {'schema': 'v3-worked-functional-replay', 'model_calls': 0, 'rows': rows,
              'scope': 'Frozen functional probes over restored final project bytes. No conversation regeneration or fresh optional native-service actions.'}
    write(out / 'replay.json', result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['export', 'replay'])
    parser.add_argument('--run', type=Path)
    parser.add_argument('--bundle', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    result = export(args.run, args.out) if args.action == 'export' else replay(args.bundle, args.out)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
