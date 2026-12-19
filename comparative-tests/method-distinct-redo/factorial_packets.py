"""Prepare condition-specific entries around shared task/API mechanics only."""
from pathlib import Path
import argparse
import hashlib
import json

HERE = Path(__file__).resolve().parent


def prepare(run):
    run = Path(run).resolve()
    protocol = json.loads((HERE / 'FACTORIAL_PROTOCOL.json').read_text())
    inventory = {}
    runner = HERE / 'factorial_runtime/fullsuite_workflows.py'
    for block in protocol['blocks']:
        for profile in protocol['profiles']:
            public = run / 'profiles' / block['id'] / profile['id']
            (public / 'ENTRY.md').write_bytes((HERE / profile['entry_file']).read_bytes())
            for stage in range(4):
                common = ['python', '-B', str(runner)]
                select = ['--run', str(run), '--block', block['id'], '--profile', profile['id'], '--case', 'CASE_ID', '--stage', str(stage)]
                request = {'block': block['id'], 'stage': stage,
                    'goal': protocol['stage_policy'][str(stage)],
                    'common_authorization': protocol['common_authorization'],
                    'cases': [case['id'] for case in block['cases']],
                    'entry_file': str(public / 'ENTRY.md'), 'treatment_file': str(public / 'treatment.txt'),
                    'predecessor_handoff': str(public / 'handoffs' / ('stage' + str(stage - 1) + '.txt')) if stage else None,
                    'response_path': str(public / 'submissions' / ('response-stage' + str(stage) + '.json')),
                    'handoff_chars': 4000, 'full_response_max_chars': 18000,
                    'read_command': common + ['read'] + select,
                    'execute_command': common + ['execute'] + select + ['--source-hash', 'SOURCE_HASH', '--quote', 'QUOTE'],
                    'command_cwd': str(HERE.parents[1]),
                    'scope': 'This assigned entry, treatment, request, predecessor note and read/execute interfaces only. No evaluator, other-arm, repository-history, external-URL or harness-source access. No delegation.'}
                path = public / ('request-stage' + str(stage) + '.json')
                path.write_text(json.dumps(request, indent=2) + '\n')
            (public / 'submissions').mkdir(exist_ok=True)
            for path in [public / 'ENTRY.md', public / 'treatment.txt', *public.glob('request-stage*.json')]:
                inventory[path.relative_to(run).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest = run / '_evaluator/packet-manifest.json'
    if manifest.exists():
        raise ValueError('Packet manifest already sealed')
    manifest.write_text(json.dumps(inventory, indent=2) + '\n')
    path = run / '_evaluator/freeze.json'
    freeze = json.loads(path.read_text())
    if freeze.get('packet_manifest_sha256'):
        raise ValueError('Packet manifest already pinned')
    freeze['packet_manifest_sha256'] = hashlib.sha256(manifest.read_bytes()).hexdigest()
    path.write_text(json.dumps(freeze, indent=2) + '\n')
    return {'requests': len(protocol['profiles']) * len(protocol['blocks']) * 4,
            'entries': {p['id']: p['entry_file'] for p in protocol['profiles']},
            'shared_method_reminders': False}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, required=True)
    print(json.dumps(prepare(parser.parse_args().run)))
