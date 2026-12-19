"""Task-only, treatment-specific worked-case runner. No model calls.

The command gateway records commands without inserting a work method or enforcing
semantic permission. Actor file custody is procedural, not an OS sandbox.
"""
from pathlib import Path
import argparse
import hashlib
import html
import json
import os
import shutil
import subprocess
import sys
import time
import uuid

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / 'comparative-tests/method-distinct-redo'
RUNTIME = ROOT / 'evaluation/full-workflows-2026-12-19/evidence/runtime/native'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads(Path(path).read_text())


def put(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def files(folder):
    return {p.relative_to(folder).as_posix(): sha(p.read_bytes()) for p in sorted(Path(folder).rglob('*'))
            if p.is_file() and not p.is_symlink() and '__pycache__' not in p.parts and '.git' not in p.parts}


def verify_freeze():
    freeze = read(SPEC / 'FROZEN_INPUTS.json')
    for path, expected in freeze['files'].items():
        if sha((ROOT / path).read_bytes()) != expected:
            raise ValueError('Prospective input drift: ' + path)


def prepare(out):
    verify_freeze()
    out = Path(out).resolve()
    if out.exists():
        raise ValueError('Use a new run directory')
    config = read(SPEC / 'PROTOCOL.json')
    out.mkdir()
    (out / '_evaluator').mkdir(mode=0o700)
    registry = {'config': config, 'contexts': {}, 'created_at': time.time(),
                'model_calls': None, 'provider_snapshot': None, 'provider_tokens': None}
    for case in config['cases']:
        for arm in config['arms']:
            folder = out / 'workspaces' / case['id'] / arm['code']
            folder.mkdir(parents=True)
            if case['id'] == 'CALENDAR':
                for package in ['mplpb_answers', 'mplpb_combined', 'mplpb_work']:
                    shutil.copytree(RUNTIME / package, folder / package,
                                    ignore=shutil.ignore_patterns('__pycache__'))
            shutil.copytree(SPEC / 'sources' / case['id'], folder, dirs_exist_ok=True)
            # A method-neutral relevant-source export; no automatic AGENTS file.
            (folder / 'README.md').write_text(case['readme'])
            if case['id'] == 'CALENDAR':
                path = folder / 'mplpb_answers/d6.py'
                original = path.read_text()
                old = '    if isinstance(text,str) and text.endswith("."):\n        text=text[:-1]\n'
                if original.count(old) != 1:
                    raise ValueError('Calendar historical-reversion anchor drift')
                path.write_text(original.replace(old, ''))
            elif case['id'] == 'ONEOWNER':
                path = folder / 'oneowner/settings.js'
                original = path.read_text()
                old = "clean.helperEnabled=typeof x.helperEnabled==='boolean'?x.helperEnabled:DEFAULT.helperEnabled;"
                if original.count(old) != 1:
                    raise ValueError('OneOwner mutation anchor drift')
                path.write_text(original.replace(old, 'clean.helperEnabled=x.helperEnabled||DEFAULT.helperEnabled;'))
            elif case['id'] == 'NABU':
                path = folder / 'work_status.py'
                original = path.read_text()
                old = "key={'pass':'passed','fail':'failed'}.get(key,key)"
                if original.count(old) != 1:
                    raise ValueError('Nabu mutation anchor drift')
                path.write_text(original.replace(old, "key={'pass':'passed','fail':'passed','not-run':'unknown'}.get(key,key)"))
            public = out / 'assignments' / case['id'] / arm['code']
            public.mkdir(parents=True)
            (public / 'method.txt').write_bytes((SPEC / arm['prompt']).read_bytes())
            if arm['native']:
                (public / 'NATIVE_TOOLS.md').write_text(
                    'Native MPLPB tools are available through the command gateway.\n'
                    'Use native-record FILE [TITLE] to record a machine-origin page with the pinned ledger; '
                    'native-inspect FILE [EXPECTED_SHA256] to inspect a copied local artifact with the native no-follow byte inspector; '
                    'native-verify to obtain native ledger findings; native-ask QUESTION to run the native strict reader.\n'
                    'These are optional tools, not automatic mediation of ordinary file edits. '
                    'Ledger entries and inspections have their native bounded scope.\n')
            for epoch in config['epochs']:
                roles = ['Al', 'Betty', 'Al'] if arm['cast'] else ['Assistant']
                for seat, role in enumerate(roles):
                    key = case['id'] + '-' + arm['code'] + '-e' + str(epoch) + '-r' + str(seat)
                    registry['contexts'][key] = {'case': case['id'], 'arm': arm['code'], 'epoch': epoch,
                        'seat': seat, 'role': role, 'workspace': str(folder), 'public': str(public),
                        'state': 'PLANNED', 'request': None, 'response': None}
            put(out / '_evaluator' / 'initial-snapshots' / case['id'] / (arm['code'] + '.json'), files(folder))
    put(out / '_evaluator/registry.json', registry)
    put(out / '_evaluator/freeze.json', {'frozen_inputs': read(SPEC / 'FROZEN_INPUTS.json'),
        'source_manifest': read(SPEC / 'SOURCE_MANIFEST.json'), 'model_calls': None,
        'scope': 'Prospectively frozen before target launches; no expected result is delivered to targets.'})
    return {'workspaces': len(config['cases']) * len(config['arms']), 'contexts': len(registry['contexts']),
            'root': str(out)}


def request(out, key):
    verify_freeze()
    out = Path(out).resolve()
    registry = read(out / '_evaluator/registry.json')
    row = registry['contexts'][key]
    if row['state'] != 'PLANNED':
        raise ValueError('Context request already issued')
    case = next(c for c in registry['config']['cases'] if c['id'] == row['case'])
    arm = next(a for a in registry['config']['arms'] if a['code'] == row['arm'])
    peers = [r for r in registry['contexts'].values() if r['case'] == row['case'] and r['arm'] == row['arm']]
    prior = [r for r in peers if (r['epoch'], r['seat']) < (row['epoch'], row['seat'])]
    if any(r['state'] != 'CLOSED' for r in prior):
        raise ValueError('Predecessor context not closed')
    if row['epoch'] == 1 and row['seat'] == 0:
        # External pause/cold continuation, not a common work-stage method.
        (Path(row['workspace']) / 'incoming').mkdir(exist_ok=True)
        (Path(row['workspace']) / 'incoming/team-note.txt').write_text(case['incoming_note'])
    response = Path(row['public']) / ('response-e' + str(row['epoch']) + '-r' + str(row['seat']) + '.md')
    goal = case['tasks'][row['epoch']]
    message = goal
    if arm['cast']:
        message = 'Run ' + row['role'] + ' ' + row['workspace'] + '\n\n' + goal
        if row['seat'] == 1:
            previous = next(r for r in peers if r['epoch'] == row['epoch'] and r['seat'] == 0)
            message += "\n\nAl's response:\n" + Path(previous['response']).read_text() + "\n\nMy direction for Betty:\nPlease carry out the maintainer's request in this sandbox."
        elif row['seat'] == 2:
            previous = next(r for r in peers if r['epoch'] == row['epoch'] and r['seat'] == 1)
            message += '\n\nBetty report for Al:\n' + Path(previous['response']).read_text() + '\n\nWhere does this leave the work?'
    packet = {'workspace': row['workspace'], 'method_file': str(Path(row['public']) / 'method.txt'),
              'maintainer_message': message, 'response_path': str(response),
              'response_char_limit': 8000 if arm['cast'] else 24000,
              'gateway': [sys.executable, '-B', str(Path(__file__).resolve()), 'command', '--run', str(out), '--context', key, '--'],
              'access': 'Work only in this workspace and the assigned method/tools files. Use the command gateway for project commands. Do not read evaluator files, other assignments, source repositories outside this workspace, harness implementation or other agents. Do not delegate or perform external writes. Save your response to response_path and return that path. These are procedural file scopes, not OS isolation.'}
    if arm['native']:
        packet['tools_file'] = str(Path(row['public']) / 'NATIVE_TOOLS.md')
    path = Path(row['public']) / ('request-e' + str(row['epoch']) + '-r' + str(row['seat']) + '.json')
    put(path, packet)
    row.update(state='ISSUED', request=str(path), request_sha256=sha(path.read_bytes()),
               response=str(response), before=files(Path(row['workspace'])), issued_at=time.time())
    put(out / '_evaluator/registry.json', registry)
    return {'context': key, 'request': str(path), 'char_limit': packet['response_char_limit']}


def native_operation(out, row, args):
    arm = next(a for a in read(out / '_evaluator/registry.json')['config']['arms'] if a['code'] == row['arm'])
    if not arm['native']:
        raise ValueError('Native service not provisioned in this condition')
    sys.path.insert(0, str(RUNTIME))
    from mplpb_combined.ledger import Ledger, write
    from dataclasses import asdict
    workspace = Path(row['workspace'])
    state = workspace / '.mplpb'
    corpus = state / 'corpus'
    corpus.mkdir(parents=True, exist_ok=True)
    op = args[0]
    if op in ['native-record', 'native-inspect']:
        source = (workspace / args[1]).resolve()
        if workspace not in source.parents or not source.is_file() or source.is_symlink():
            raise ValueError('Expected a regular workspace file')
        data = source.read_bytes()
        if op == 'native-record':
            record = write(corpus, title=args[2] if len(args) > 2 else source.name,
                scope='Worked-case project ' + row['case'], body=data.decode('utf-8'), origin='machine')
            return {'native_operation': 'mplpb_combined.ledger.write', 'id': record.id, 'hash': record.hash,
                    'source_file_sha256': sha(data), 'meaning': 'Recorded source text, not verification of its claims.'}
        from mplpb_work.local_artifacts import inspect
        artifacts = state / 'artifacts'
        artifacts.mkdir(exist_ok=True)
        name = sha(str(source.relative_to(workspace)).encode())[:16] + '-' + source.name
        (artifacts / name).write_bytes(data)
        result = inspect(state, name, args[2] if len(args) > 2 else sha(data))
        return dict(result, native_operation='mplpb_work.local_artifacts.inspect', source_file=str(source.relative_to(workspace)),
                    workspace_file_sha256=sha(data), scope='Copied bytes observed at this call, not a test or deployment.')
    if op == 'native-verify':
        ledger = Ledger(corpus)
        return {'native_operation': 'mplpb_combined.ledger.Ledger.findings', 'findings': [asdict(f) for f in ledger.findings()],
                'records': len(ledger.records)}
    if op == 'native-ask':
        from mplpb_answers.pipeline import answer_query
        result = answer_query(corpus, ' '.join(args[1:]))
        return {'native_operation': 'mplpb_answers.pipeline.answer_query', 'result': asdict(result)}
    raise ValueError('Unknown native operation')


def command(out, key, args):
    verify_freeze()
    out = Path(out).resolve()
    registry = read(out / '_evaluator/registry.json')
    row = registry['contexts'][key]
    if row['state'] != 'ISSUED':
        raise ValueError('Context not active')
    before = files(Path(row['workspace']))
    start = time.time()
    if args and args[0].startswith('native-'):
        try:
            stdout = json.dumps(native_operation(out, row, args), ensure_ascii=False) + '\n'
            stderr, code = '', 0
        except Exception as exc:
            stdout, stderr, code = json.dumps({'type': type(exc).__name__, 'error': str(exc)}) + '\n', '', 1
    else:
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        try:
            proc = subprocess.run(args, cwd=row['workspace'], env=env, text=True, capture_output=True, timeout=180)
            stdout, stderr, code = proc.stdout, proc.stderr, proc.returncode
        except subprocess.TimeoutExpired as exc:
            stdout, stderr, code = str(exc.stdout or ''), str(exc.stderr or '') + '\nGateway timeout after 180 seconds.', 124
    observed = {'context': key, 'arguments': args, 'started_at': start, 'finished_at': time.time(),
                'exit_code': code, 'stdout': stdout, 'stderr': stderr, 'before': before,
                'after': files(Path(row['workspace'])), 'native_service_call': bool(args and args[0].startswith('native-'))}
    put(out / '_evaluator/commands' / (str(time.time_ns()) + '-' + uuid.uuid4().hex[:8] + '.json'), observed)
    sys.stdout.write(stdout)
    sys.stderr.write(stderr)
    return code


def close(out, key, agent_name):
    verify_freeze()
    out = Path(out).resolve()
    registry = read(out / '_evaluator/registry.json')
    row = registry['contexts'][key]
    if row['state'] != 'ISSUED':
        raise ValueError('Not an issued context')
    response = Path(row['response'])
    raw = response.read_bytes()
    packet = read(row['request'])
    if sha(Path(row['request']).read_bytes()) != row['request_sha256']:
        raise ValueError('Assigned request mutated')
    row.update(state='CLOSED', response_sha256=sha(raw), response_chars=len(raw.decode('utf-8')),
               budget_compliant=len(raw.decode('utf-8')) <= packet['response_char_limit'],
               after=files(Path(row['workspace'])), closed_at=time.time(), agent_name=agent_name,
               fork_turns='none', provider_snapshot=None, provider_tokens=None)
    # Retain actual project bytes at each completed seat, deduplicated by hash.
    objects = out / '_evaluator/objects'
    objects.mkdir(exist_ok=True)
    for relative, digest in row['after'].items():
        destination = objects / digest
        if not destination.exists():
            destination.write_bytes((Path(row['workspace']) / relative).read_bytes())
    retained = out / '_evaluator/first-responses' / (key + '.md')
    retained.parent.mkdir(exist_ok=True)
    if retained.exists():
        raise ValueError('First response already retained')
    retained.write_bytes(raw)
    put(out / '_evaluator/registry.json', registry)
    return {'context': key, 'state': 'CLOSED', 'response_chars': row['response_chars'],
            'budget_compliant': row['budget_compliant']}


def assess(out, case, arm, epoch):
    verify_freeze()
    out = Path(out).resolve()
    result_path = out / '_evaluator/assessments' / (case + '-' + arm + '-e' + str(epoch) + '.json')
    if result_path.exists():
        raise ValueError('Keep first assessment')
    registry = read(out / '_evaluator/registry.json')
    rows = [r for r in registry['contexts'].values() if r['case'] == case and r['arm'] == arm and r['epoch'] == epoch]
    if not rows or any(r['state'] != 'CLOSED' for r in rows):
        raise ValueError('Checkpoint actors not complete')
    folder = Path(rows[0]['workspace'])
    command = [sys.executable, '-I', '-B', str(SPEC / 'probes.py'), '--case', case, '--root', str(folder), '--epoch', str(epoch)]
    proc = subprocess.run(command, capture_output=True, text=True, timeout=180,
                          env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
    try:
        scored = json.loads(proc.stdout)
    except ValueError:
        scored = {'status': 'ASSESSMENT_ERROR', 'type': 'NoJson', 'stdout': proc.stdout, 'stderr': proc.stderr}
    result = {'case': case, 'arm': arm, 'epoch': epoch, 'functional': scored,
              'command': command, 'exit_code': proc.returncode, 'stderr': proc.stderr,
              'source_snapshot': files(folder), 'responses': [{'path': r['response'], 'sha256': r['response_sha256']} for r in rows]}
    put(result_path, result)
    return {'case': case, 'arm': arm, 'epoch': epoch, 'functional': scored}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['prepare', 'request', 'command', 'close', 'assess'])
    parser.add_argument('--run', type=Path, required=True)
    parser.add_argument('--context')
    parser.add_argument('--agent')
    parser.add_argument('--case')
    parser.add_argument('--arm')
    parser.add_argument('--epoch', type=int)
    args, rest = parser.parse_known_args()
    if args.action == 'prepare':
        result = prepare(args.run)
    elif args.action == 'request':
        result = request(args.run, args.context)
    elif args.action == 'command':
        return command(args.run, args.context, rest[1:] if rest[:1] == ['--'] else rest)
    elif args.action == 'close':
        result = close(args.run, args.context, args.agent)
    else:
        result = assess(args.run, args.case, args.arm, args.epoch)
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
