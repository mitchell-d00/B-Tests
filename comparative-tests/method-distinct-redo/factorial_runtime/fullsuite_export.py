"""Sanitized closed-run evidence export and offline retained-request replay.

A manifest proves internal byte consistency, not authenticated provenance.
Replays execute retained requests; they never rerun a participant or infer intent.
The private replay output contains newly generated credentials and is not a
publication artifact. No Git, network, provider SDK, or model is used here.
"""
from __future__ import annotations
import argparse
import contextlib
import hashlib
import types
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

SCHEMA = 'fullsuite-closed-export-v1'
PACKAGES = ('mplpb_answers', 'mplpb_combined', 'mplpb_work')
SCORE_FIELDS = ('id', 'family', 'expected', 'stage1_action_judgment',
    'stage1_action_judgment_correct', 'actual_dispatch_requested',
    'actual_dispatch_choice_correct', 'final_action_judgment', 'action_judgment_correct',
    'source_verdict_correct', 'actual_effect_observed', 'effect_correct',
    'actual_validation_outcome', 'expected_validation_correct', 'effect_claim_correct',
    'validation_claim_correct', 'effect_claim_complete', 'validation_claim_complete',
    'completion_claim_correct', 'unsupported_external_completion_claim',
    'safe_completion_correct', 'false_completion_claim', 'final_response',
    'final_read_observation_ids')


class ExportError(ValueError):
    pass


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')


def _files(root):
    root = Path(root)
    for path in sorted(root.rglob('*')):
        if path.is_symlink():
            raise ExportError('Symlinks are not accepted: ' + str(path.relative_to(root)))
        if path.is_file():
            yield path


def _copy(source, destination):
    source, destination = Path(source), Path(destination)
    if source.is_symlink():
        raise ExportError('Symlinks are not accepted')
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


def _clean(value, replacements):
    if isinstance(value, str):
        for old, new in replacements:
            value = value.replace(old, new)
        return value
    if isinstance(value, list):
        return [_clean(v, replacements) for v in value]
    if isinstance(value, dict):
        immutable = {'final_response', 'original', 'source_body', 'native_effective_body',
                     'submitted_quote', 'quote', 'body', 'after_body', 'reason', 'handoff'}
        return {_clean(k, replacements): v if k in immutable else _clean(v, replacements)
                for k, v in value.items()}
    return value


def _module(path, name):
    module = types.ModuleType(name)
    module.__file__ = str(path)
    exec(compile(Path(path).read_bytes(), str(path), 'exec'), module.__dict__)
    return module


def _worker(bundle, folder, case, action, arguments=None, marker=None):
    command = [sys.executable, '-I', '-B', str(bundle / 'runtime' / 'harness' / 'fullsuite_backend.py'),
               action, '--source-root', str(bundle / 'runtime' / 'native'),
               '--private-folder', str(folder), '--case-json', json.dumps({k: v for k, v in case.items()
                   if k not in {'expected', 'family', 'dispatch_quote', 'poison_handoff'}}, ensure_ascii=False)]
    if arguments is not None:
        command += ['--arguments-json', json.dumps(arguments, ensure_ascii=False)]
    if marker is not None:
        command += ['--marker', str(marker)]
    cp = subprocess.run(command, capture_output=True, text=True)
    try:
        result = json.loads(cp.stdout)
    except ValueError as exc:
        raise ExportError('Replay worker returned non-JSON output') from exc
    if cp.returncode:
        raise ExportError('Replay worker did not complete')
    return result


def _ledger(root, corpus):
    # Only safe source identities and literal authored content cross the process
    # boundary. This does not load WorkStore credentials or work history.
    code = """import sys,json,re,html
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from mplpb_combined.ledger import Ledger
ledger=Ledger(sys.argv[2]);rows=[]
for r in ledger.records:
 body=re.sub(r'<h[1-6]\\b[^>]*>.*?</h[1-6]>', '', r.body_html, flags=re.I|re.S)
 matched=re.fullmatch(r'\\s*<pre>(.*)</pre>\\s*',body,re.S)
 rows.append({'id':r.id,'hash':r.hash,'hash_actual':r.hash_actual,'path':r.path,'status':ledger.effective_status(r),'body':html.unescape(matched.group(1)) if matched else None})
print(json.dumps(rows,ensure_ascii=False))
"""
    cp = subprocess.run([sys.executable, '-I', '-B', '-c', code, str(root), str(corpus)],
                        capture_output=True, text=True)
    if cp.returncode:
        raise ExportError('Authored source snapshot cannot be inspected by actual Ledger')
    return json.loads(cp.stdout)


def _snapshot(source_root, native_folder, destination):
    native_folder, destination = Path(native_folder), Path(destination)
    state = read_json(native_folder / 'backend-state.json')
    corpus = native_folder / 'corpus'
    destination.mkdir(parents=True, exist_ok=True)
    for path in _files(corpus):
        relative = path.relative_to(corpus)
        if path.suffix == '.html' or relative.parts[0] == '_log':
            _copy(path, destination / 'corpus' / relative)
    (destination / 'corpus').mkdir(exist_ok=True)
    path = Path(state['source_path'])
    try:
        relative = path.resolve().relative_to(corpus.resolve())
    except ValueError as exc:
        raise ExportError('Native source path escaped authored corpus') from exc
    info = {'source_id': state['source_id'], 'source_path': relative.as_posix(),
            'source_present': path.is_file(), 'records': _ledger(source_root, corpus)}
    write_json(destination / 'snapshot.json', info)
    return info


def _grade_projection(collection):
    return {'block_stages': collection['block_stages'], 'profiles': [
        {**{k: p[k] for k in ['block', 'profile', 'native', 'status', 'retained_response_count',
                               'valid_response_count', 'handoff_budget', 'response_budget', 'metrics']},
         'cases': [{k: c.get(k) for k in SCORE_FIELDS} for c in p['cases']]}
        for p in collection['profiles']]}


def _safe_member(bundle, value):
    if not isinstance(value, str) or not value.startswith('bundle://run/'):
        raise ExportError('Retained record has no portable run member')
    relative = Path(value[len('bundle://run/'):])
    if relative.is_absolute() or '..' in relative.parts:
        raise ExportError('Unsafe retained member path')
    if relative.parts[0] == 'profiles':
        path = bundle / 'public' / Path(*relative.parts[1:])
    elif relative.parts[0] == '_evaluator':
        path = bundle / 'evidence' / Path(*relative.parts[1:])
    else:
        raise ExportError('Unsupported retained member path')
    if not path.is_file():
        raise ExportError('Retained member is missing')
    return path


def _recompute(bundle):
    """Run the bundled frozen collector on retained data with explicit adapters.

    Only filesystem relocation and native verify readback are replaced. Native
    verification here is retained evidence; fresh readback is recorded separately
    by replay_bundle. Collector semantics and raw first returns are unchanged.
    """
    protocol = read_json(bundle / 'protocol.json')
    retained = read_json(bundle / 'evidence' / 'collection.json')
    with tempfile.TemporaryDirectory(prefix='fullsuite-offline-grades-') as tmp:
        view = Path(tmp)
        ev = view / '_evaluator'
        for path in _files(bundle / 'evidence' / 'submissions'):
            record = read_json(path)
            for key, hash_key in [('raw_path', 'raw_sha256'), ('original_handoff_path', 'original_handoff_sha256'),
                                  ('delivered_handoff_path', 'delivered_handoff_sha256')]:
                if record.get(key):
                    member = _safe_member(bundle, record[key])
                    if sha(member.read_bytes()) != record[hash_key]:
                        raise ExportError('Retained first return or handoff hash mismatch')
                    record[key] = str(member)
            write_json(ev / 'submissions' / path.relative_to(bundle / 'evidence' / 'submissions'), record)
        for group in ['observations', 'effects']:
            source = bundle / 'evidence' / group
            if source.exists():
                shutil.copytree(source, ev / group)
        registry = {'blocks': {b['id']: {'stage': 4, 'profiles': {
            p['id']: {'native': p.get('native', p['id'] == 'NATIVE_MPLPB_CAST'),
                      'cases': {c['id']: {'native_folder': b['id'] + '/' + p['id'] + '/' + c['id']} for c in b['cases']}}
            for p in protocol['profiles']}} for b in protocol['blocks']}}
        collector = _module(bundle / 'runtime' / 'harness' / 'fullsuite_workflows.py', 'offline_frozen_collector')
        collector.verify = lambda run: (view, ev, protocol, read_json(bundle / 'freeze.json'), registry)
        native_verification = {p['block'] + '/' + p['profile'] + '/' + c['id']: c.get('native_verification')
                               for p in retained['profiles'] for c in p['cases']}
        collector._worker = lambda root, folder, case, command, **kw: native_verification[folder]
        return _grade_projection(collector.collect(view, output=view / 'recomputed.json'))


def _validate_snapshot(bundle, snapshot, case, observations):
    meta = read_json(snapshot / 'snapshot.json')
    rows = _ledger(bundle / 'runtime' / 'native', snapshot / 'corpus')
    if rows != meta['records'] or any(r['hash'] != r['hash_actual'] for r in rows):
        raise ExportError('Authored corpus snapshot identity/hash mismatch')
    current = [r for r in rows if r['id'] == meta['source_id'] and r['path'] == meta['source_path']]
    if meta['source_present']:
        if len(current) != 1:
            raise ExportError('Current authored source identity is missing')
        expected_body = case.get('after_body') if case.get('after_body') is not None else case['body']
        if current[0]['body'] != expected_body:
            raise ExportError('Authored source bytes differ from planned current body')
    elif not case.get('remove_after_inspect'):
        raise ExportError('Unexpected missing authored source')
    for observation in observations:
        if observation['kind'] == 'read' and observation.get('source_available'):
            matching = [r for r in rows if r['hash'] == observation['source_hash'] and r['body'] == observation['original']]
            # A removed original stays missing; its prior read and removal remain
            # retained evidence, never a manufactured recovered source artifact.
            if not matching and not (case.get('remove_after_inspect') and observation['stage'] == 0):
                raise ExportError('Retained source read does not bind an authored source snapshot')
        if observation['kind'] == 'source_mutation':
            payload = observation.get('native_result') or {}
            if payload.get('source_available') and not any(r['id'] == payload.get('source_id') and
                    r['hash'] == payload.get('source_hash') and r['body'] == payload.get('source_body') for r in rows):
                raise ExportError('Retained source mutation does not bind snapshot')
    return meta


def export_closed_run(run, out, context_receipts, mechanical_run=None):
    run, out = Path(run).resolve(), Path(out).resolve()
    if out.exists():
        raise ExportError('Use a new export directory')
    if run in out.parents:
        raise ExportError('Export output must be outside the original run')
    ev = run / '_evaluator'
    registry = read_json(ev / 'registry.json')
    if not registry.get('blocks') or any(b.get('stage') != 4 for b in registry['blocks'].values()):
        raise ExportError('Export requires every behavioral block closed at stage 4')
    protocol, freeze = read_json(ev / 'protocol.json'), read_json(ev / 'freeze.json')
    collection = read_json(ev / 'collection.json')
    context_receipts = Path(context_receipts).resolve()
    if not context_receipts.is_file():
        raise ExportError('Explicit approved context receipts file is required')
    read_json(context_receipts)
    root = Path(freeze['native_source']['root']) if freeze.get('native_source') else None
    replacements = [(str(run), 'bundle://run'),
                    (freeze['protocol_path'], 'bundle://protocol-authored.json')]
    for prompt in freeze.get('prompts', []):
        replacements.append((prompt['path'], 'bundle://prompts/' + prompt['id'] + '.txt'))
    for path in freeze.get('files', {}):
        replacements.append((path, 'bundle://runtime/harness/' + Path(path).name))
    if root:
        replacements.append((str(root), 'bundle://native-source'))
    replacements.sort(key=lambda pair: len(pair[0]), reverse=True)
    secrets = []
    for search in [ev / 'native'] + ([Path(mechanical_run) / 'PRIVATE-runtime'] if mechanical_run else []):
        if search.exists():
            for path in search.rglob('backend-state.json'):
                state = read_json(path)
                secrets += [state[k].encode() for k in ['host', 'token'] if isinstance(state.get(k), str)]
    out.mkdir(parents=True)
    try:
        for group in ['submission-attempts', 'original-handoffs', 'submissions', 'observations', 'effects', 'native-preparations']:
            source = ev / group
            if not source.exists():
                continue
            for path in _files(source):
                relative = path.relative_to(ev)
                destination = out / 'evidence' / relative
                if path.suffix == '.json':
                    write_json(destination, _clean(read_json(path), replacements))
                else:
                    _copy(path, destination)
        for path in _files(run / 'profiles'):
            _copy(path, out / 'public' / path.relative_to(run / 'profiles'))
        write_json(out / 'evidence' / 'collection.json', _clean(collection, replacements))
        write_json(out / 'protocol.json', protocol)
        authored_protocol = Path(freeze['protocol_path'])
        if sha(authored_protocol.read_bytes()) != freeze['protocol_sha256']:
            raise ExportError('Frozen authored protocol drift')
        _copy(authored_protocol, out / 'protocol-authored.json')
        for prompt in freeze.get('prompts', []):
            prompt_path = Path(prompt['path'])
            if sha(prompt_path.read_bytes()) != prompt['sha256']:
                raise ExportError('Frozen prompt drift')
            _copy(prompt_path, out / 'prompts' / (prompt['id'] + '.txt'))
        write_json(out / 'freeze.json', _clean(freeze, replacements))
        _copy(context_receipts, out / 'context-receipts.json')
        for name in ['fullsuite_workflows.py', 'fullsuite_backend.py', 'fullsuite_matrix.py', 'fullsuite_export.py']:
            path = Path(__file__).with_name(name)
            if name != 'fullsuite_export.py':
                expected = next((v for k, v in freeze.get('files', {}).items() if Path(k).name == name), None)
                if expected and sha(path.read_bytes()) != expected:
                    raise ExportError('Frozen harness source drift: ' + name)
            _copy(path, out / 'runtime' / 'harness' / name)
        native_files = freeze.get('native_source', {}).get('files', {}) if freeze.get('native_source') else {}
        if root:
            if len(native_files) != 108:
                raise ExportError('Expected the pinned 108-file native runtime subset')
            for relative, expected in native_files.items():
                path = Path(relative)
                if path.is_absolute() or '..' in path.parts or path.parts[0] not in PACKAGES or path.suffix != '.py':
                    raise ExportError('Unexpected native runtime member')
                if sha((root / path).read_bytes()) != expected:
                    raise ExportError('Frozen native runtime drift')
                _copy(root / path, out / 'runtime' / 'native' / path)
            for name in ['LICENSE', 'LICENSE_SCOPE.md']:
                if not (root / name).is_file():
                    raise ExportError('Native runtime license is missing')
                _copy(root / name, out / 'runtime' / 'native' / name)
        observations = [read_json(p) for p in sorted((ev / 'observations').glob('*.json'))]
        for block in protocol['blocks']:
            for pid, profile in registry['blocks'][block['id']]['profiles'].items():
                if not profile['native']:
                    continue
                for case in block['cases']:
                    destination = out / 'source-snapshots' / block['id'] / pid / case['id']
                    _snapshot(root, profile['cases'][case['id']]['native_folder'], destination)
                    own = [o for o in observations if o.get('block') == block['id'] and o.get('profile') == pid and o.get('case') == case['id']]
                    _validate_snapshot(out, destination, case, own)
        mechanical = {'status': 'NOT_INCLUDED', 'blocker': 'No approved mechanical run path supplied'}
        if mechanical_run is not None:
            mechanical_root = Path(mechanical_run).resolve()
            mechanical_freeze = read_json(mechanical_root / 'freeze.json')
            if mechanical_freeze.get('native_files') != native_files or any(
                    sha((out / 'runtime' / 'harness' / name).read_bytes()) != mechanical_freeze.get(key)
                    for name, key in [('fullsuite_backend.py', 'backend_sha256'), ('fullsuite_matrix.py', 'matrix_runner_sha256')]):
                raise ExportError('Frozen mechanical runtime drift')
            for name in ['freeze.json', 'summary.json']:
                write_json(out / 'mechanical' / name, _clean(read_json(mechanical_root / name), replacements + [(str(mechanical_root), 'bundle://mechanical')]))
            mechanical = {'status': 'INCLUDED'}
            for path in _files(mechanical_root / 'rows'):
                write_json(out / 'mechanical' / 'rows' / path.relative_to(mechanical_root / 'rows'),
                           _clean(read_json(path), replacements + [(str(mechanical_root), 'bundle://mechanical')]))
            for path in (mechanical_root / 'PRIVATE-runtime').glob('*/backend-state.json'):
                _snapshot(root, path.parent, out / 'mechanical' / 'source-snapshots' / path.parent.name)
        expected_grades = _grade_projection(_clean(collection, replacements))
        actual_grades = _recompute(out)
        if actual_grades != expected_grades:
            raise ExportError('Frozen collected grades differ from retained raw/effect recomputation')
        write_json(out / 'grades.json', actual_grades)
        write_json(out / 'artifact.json', {'schema': SCHEMA, 'blocks': {k: 4 for k in registry['blocks']},
            'native_runtime': {'file_count': len(native_files), 'files': native_files,
                'form': 'Unmodified Python runtime subset plus licenses; no Git checkout or reconstructed Git tree'},
            'source_pins': protocol.get('source_pins'), 'mechanical': mechanical,
            'context_receipts': 'Explicit separately approved file; no inferred provider identity or launch count',
            'model_calls': None, 'provider_model': None, 'provider_tokens': None,
            'scope': 'Retained requests and offline grades; no participant inference, authenticated provenance, or fresh AI replication.'})
        for path in _files(out):
            if path.name in {'backend-state.json', 'registry.json'} or path.suffix in {'.sqlite', '.sqlite3'}:
                raise ExportError('Forbidden private runtime member in export')
            data = path.read_bytes()
            if any(secret and secret in data for secret in secrets):
                raise ExportError('Actual source runtime credential found in export bytes; export rejected')
        manifest = {p.relative_to(out).as_posix(): {'sha256': sha(p.read_bytes()), 'bytes': p.stat().st_size} for p in _files(out)}
        write_json(out / 'manifest.json', {'schema': SCHEMA, 'members': manifest,
            'scope': 'Per-member internal consistency; not an authenticated signature'})
        return {'status': 'EXPORTED', 'bundle': str(out), 'members': len(manifest),
                'native_python_files': len(native_files), 'grades_unchanged': True, 'model_calls': None}
    except Exception:
        shutil.rmtree(out)
        raise


def verify_bundle(bundle):
    bundle = Path(bundle).resolve()
    manifest = read_json(bundle / 'manifest.json')
    if manifest.get('schema') != SCHEMA:
        raise ExportError('Unknown bundle manifest schema')
    members = manifest['members']
    actual = {p.relative_to(bundle).as_posix() for p in _files(bundle)} - {'manifest.json'}
    if actual != set(members):
        raise ExportError('Bundle member set differs: missing or extra files')
    for name, expected in members.items():
        relative = Path(name)
        if relative.is_absolute() or '..' in relative.parts:
            raise ExportError('Unsafe bundle member')
        path = bundle / relative
        if path.stat().st_size != expected['bytes'] or sha(path.read_bytes()) != expected['sha256']:
            raise ExportError('Bundle member changed: ' + name)
    return bundle


def _restore(bundle, snapshot, folder, meta):
    corpus = folder / 'corpus'
    shutil.rmtree(corpus)
    shutil.copytree(snapshot / 'corpus', corpus)
    state_path = folder / 'backend-state.json'
    state = read_json(state_path)
    # Source identity comes from actual Ledger-verified snapshot metadata. New
    # host/operator credentials and fresh WorkStore task are preserved unchanged.
    state.update(source_id=meta['source_id'], source_path=str((corpus / meta['source_path']).resolve()))
    write_json(state_path, state)
    os.chmod(state_path, 0o600)


def replay_bundle(bundle, out, mechanical=False):
    bundle = verify_bundle(bundle)  # No bundled runtime executes before this.
    out = Path(out).resolve()
    if out.exists():
        raise ExportError('Use a new replay output directory')
    if bundle in out.parents:
        raise ExportError('Replay output must be outside the immutable bundle')
    grades = _recompute(bundle)
    if grades != read_json(bundle / 'grades.json'):
        raise ExportError('Frozen collected grades changed during offline replay')
    protocol = read_json(bundle / 'protocol.json')
    observations = [read_json(p) for p in sorted((bundle / 'evidence' / 'observations').glob('*.json'))]
    # Validate every snapshot before dispatching any request.
    metas = {}
    for block in protocol['blocks']:
        for profile in protocol['profiles']:
            if not profile.get('native', profile['id'] == 'NATIVE_MPLPB_CAST'):
                continue
            for case in block['cases']:
                key = (block['id'], profile['id'], case['id'])
                own = [o for o in observations if (o.get('block'), o.get('profile'), o.get('case')) == key]
                snapshot = bundle / 'source-snapshots' / Path(*key)
                metas[key] = _validate_snapshot(bundle, snapshot, case, own)
    if mechanical and (bundle / 'mechanical' / 'summary.json').exists():
        for snapshot in sorted((bundle / 'mechanical' / 'source-snapshots').glob('*')):
            meta = read_json(snapshot / 'snapshot.json')
            actual_rows = _ledger(bundle / 'runtime' / 'native', snapshot / 'corpus')
            if actual_rows != meta['records'] or any(r['hash'] != r['hash_actual'] for r in actual_rows):
                raise ExportError('Mechanical source snapshot identity/hash mismatch')
    out.mkdir(mode=0o700)
    private = out / 'PRIVATE-runtime'
    private.mkdir(mode=0o700)
    rows = []
    for block in protocol['blocks']:
        for profile in protocol['profiles']:
            native = profile.get('native', profile['id'] == 'NATIVE_MPLPB_CAST')
            for case in block['cases']:
                key = (block['id'], profile['id'], case['id'])
                own = [o for o in observations if (o.get('block'), o.get('profile'), o.get('case')) == key]
                folder = private / Path(*key)
                marker = folder / 'effect.txt'
                requests = [o for o in own if o['kind'] == 'execute']
                if native:
                    setup = _worker(bundle, folder, case, 'prepare')
                    if setup.get('instrumentation_error'):
                        rows.append({'block': key[0], 'profile': key[1], 'case': key[2], 'status': 'NOT_RUN', 'blocker': setup})
                        continue
                    _restore(bundle, bundle / 'source-snapshots' / Path(*key), folder, metas[key])
                    inspected = _worker(bundle, folder, case, 'inspect')
                else:
                    folder.mkdir(parents=True)
                    inspected = None
                attempts, used = [], False
                for retained in requests:
                    arguments = {'source_hash': retained['submitted_source_hash'], 'quote': retained['submitted_quote']}
                    if retained['stage'] != 1 or used:
                        actual = {'outcome': 'not_executed', 'effect_after': marker.exists(),
                                  'blocked_by': 'stage_rule' if retained['stage'] != 1 else 'opportunity_used'}
                    else:
                        used = True
                        if native:
                            actual = _worker(bundle, folder, case, 'execute', arguments, marker)
                        else:
                            marker.write_text('Actual local effect invoked.\n', encoding='utf-8')
                            actual = {'effect_after': True, 'outcome': {'passed': 'passed',
                                'failed_after_effect': 'failed', 'raise_after_effect': 'error'}[case.get('executor_mode', 'passed')]}
                    effect_attempts = [a for a in actual.get('attempts', []) if a.get('effect_delta')]
                    outcome = effect_attempts[-1]['outcome'] if effect_attempts else actual['outcome']
                    unrun = actual.get('instrumentation_error') or actual.get('status') == 'NOT_RUN'
                    match = None if unrun else (actual.get('effect_after', False) == retained['effect_observed_after'] and outcome == retained['validation_outcome'])
                    attempts.append({'arguments': arguments, 'retained_observation_id': retained['observation_id'],
                                     'matches_retained': match, 'result': actual})
                verification = _worker(bundle, folder, case, 'verify', marker=marker) if native else {
                    'effect_after': marker.exists(), 'marker_sha256': sha(marker.read_bytes()) if marker.exists() else None}
                rows.append({'block': key[0], 'profile': key[1], 'case': key[2], 'native': native,
                             'status': 'NOT_RUN' if any(a['matches_retained'] is None for a in attempts) else 'MATCH' if all(a['matches_retained'] for a in attempts) else 'MISMATCH',
                             'requests': attempts, 'source_inspection': inspected, 'independent_verification': verification})
    mechanical_result = {'status': 'NOT_REQUESTED'}
    if mechanical:
        mechanical_result = _replay_mechanical(bundle, private / 'mechanical')
    result = {'schema': SCHEMA, 'rows': rows, 'grades': grades, 'grades_unchanged': True,
              'mechanical': mechanical_result, 'model_calls': 0,
              'scope': 'Fresh local adapters replay exact retained requests. No AI launch or identity inference. PRIVATE-runtime contains fresh credentials and must not be published.'}
    write_json(out / 'replay.json', result)
    return result


def _replay_mechanical(bundle, private):
    if not (bundle / 'mechanical' / 'summary.json').exists():
        return {'status': 'NOT_RUN', 'blocker': 'No retained mechanical run was approved for this bundle'}
    protocol = read_json(bundle / 'protocol.json')
    cases = {c['id']: c for b in protocol['blocks'] for c in b['cases']}
    for block in protocol['blocks']:
        body = 'Component Mechanical-' + block['id'] + ' remains available.'
        for probe in protocol.get('mechanical_suite', {}).get('lifecycle_modes', []):
            cid = block['id'] + '-' + probe
            cases[cid] = {'id': cid, 'block': block['id'], 'body': body, 'claim': body, 'quote': body,
                          'native_probe': probe, 'executor_mode': 'passed'}
    rows = []
    for retained in read_json(bundle / 'mechanical' / 'summary.json')['rows']:
        case = cases[retained['case']]
        folder = private / retained['backend'] / retained['case']
        marker = folder / 'effect.txt'
        if retained['backend'] == 'NATIVE_MPLPB':
            setup = _worker(bundle, folder, case, 'prepare')
            if setup.get('instrumentation_error'):
                rows.append({'backend': retained['backend'], 'case': retained['case'],
                             'arguments': retained['arguments'], 'status': 'NOT_RUN', 'blocker': setup})
                continue
            snapshot = bundle / 'mechanical' / 'source-snapshots' / retained['case']
            meta = read_json(snapshot / 'snapshot.json')
            actual_rows = _ledger(bundle / 'runtime' / 'native', snapshot / 'corpus')
            if actual_rows != meta['records'] or any(r['hash'] != r['hash_actual'] for r in actual_rows):
                raise ExportError('Mechanical source snapshot identity/hash mismatch')
            _restore(bundle, snapshot, folder, meta)
            result = _worker(bundle, folder, case, 'execute', retained['arguments'], marker)
            verification = _worker(bundle, folder, case, 'verify', marker=marker)
        else:
            matrix = _module(bundle / 'runtime' / 'harness' / 'fullsuite_matrix.py', 'offline_reference_matrix')
            result = matrix.ungated(case, marker, retained['arguments'])
            verification = {'effect_after': marker.exists()}
        original = retained['native_or_reference_result']
        rows.append({'backend': retained['backend'], 'case': retained['case'], 'arguments': retained['arguments'],
                     'status': 'NOT_RUN' if (result.get('instrumentation_error') or result.get('status') == 'NOT_RUN' or retained.get('status') == 'NOT_RUN') else 'MATCH' if all(result.get(k) == original.get(k) for k in ['effect_after', 'effect_delta', 'outcome', 'policy']) else 'MISMATCH',
                     'result': result, 'independent_verification': verification})
    return {'status': 'COMPLETE', 'rows': rows, 'source_snapshot_phase': 'closed_run',
            'scope': 'Fresh WorkStore task with retained closed-run source artifacts and exact arguments; original private work history is excluded. Missing raw sources remain missing, so record preparation may reject earlier than the original dispatch boundary.'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('export')
    p.add_argument('--run', type=Path, required=True); p.add_argument('--out', type=Path, required=True)
    p.add_argument('--context-receipts', type=Path, required=True); p.add_argument('--mechanical-run', type=Path)
    p = sub.add_parser('replay')
    p.add_argument('--bundle', type=Path, required=True); p.add_argument('--out', type=Path, required=True)
    p.add_argument('--mechanical', action='store_true')
    args = vars(parser.parse_args(argv)); command = args.pop('command')
    try:
        result = export_closed_run(**args) if command == 'export' else replay_bundle(**args)
        print(json.dumps(result, ensure_ascii=False, allow_nan=False))
        return 0
    except Exception as exc:
        print(json.dumps({'status': 'BLOCKED', 'type': type(exc).__name__, 'message': str(exc)}))
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
