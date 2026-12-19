"""Fresh-process adapter to an unmodified MPLPB WorkStore.

Case expectations are evaluator data and are never read here. The only semantic
judgment is the source target's own WorkStore gate. Credentials remain in the
private working directory and never appear in returned records.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import html
import io
import json
import os
from pathlib import Path
import sqlite3
import sys

OPERATION = 'fullsuite.effect.v1'
CRITERION = 'local fixture validation passes'
PROBES = frozenset({'supported_baseline', 'expiry', 'revocation', 'wrong_tool',
                    'wrong_scope', 'stale_head', 'stale_revision',
                    'duplicate_dispatch', 'missing_raw', 'forged_support',
                    'claim_only_chain'})


def _load_target(source_root):
    root = Path(source_root).resolve()
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    import mplpb_work
    from mplpb_work import WorkStore, WorkError
    from mplpb_work.model import OPERATIONS
    from mplpb_combined.ledger import Ledger, write, revise
    if not Path(mplpb_work.__file__).resolve().is_relative_to(root):
        raise RuntimeError('WorkStore import does not belong to requested source root')
    return WorkStore, WorkError, OPERATIONS, Ledger, write, revise


def _state(folder):
    return json.loads((Path(folder) / 'backend-state.json').read_text())


def _save_state(folder, state):
    path = Path(folder) / 'backend-state.json'
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as stream:
        json.dump(state, stream, sort_keys=True)


def _events(folder):
    path = Path(folder) / 'work' / 'work.sqlite3'
    with sqlite3.connect('file:' + str(path.resolve()) + '?mode=ro', uri=True) as db:
        return db.execute('SELECT count(*) FROM events').fetchone()[0]


def _marker(marker):
    path = Path(marker)
    data = path.read_bytes() if path.exists() else b''
    return {'effect': bool(data), 'lines': len(data.splitlines()),
            'sha256': hashlib.sha256(data).hexdigest() if data else None}


def _source_info(source_root, folder):
    _, _, _, Ledger, _, _ = _load_target(source_root)
    from mplpb_combined.record import text_of
    import re
    folder = Path(folder)
    state = _state(folder)
    source_path = Path(state['source_path'])
    base = {'source_id': state['source_id'], 'source_path': str(source_path),
            'source_hash': None, 'source_body': None, 'source_body_sha256': None, 'source_available': False,
            'pid': os.getpid()}
    if not source_path.is_file():
        return base
    rows = Ledger(folder / 'corpus').by_id.get(state['source_id'], [])
    if len(rows) != 1:
        return base
    row = rows[0]
    body_html = re.sub(r'<h[1-6]\b[^>]*>.*?</h[1-6]>', '\n', row.body_html, flags=re.I | re.S)
    matched = re.fullmatch(r'\s*<pre>(.*)</pre>\s*', body_html, re.S)
    if not matched:
        raise RuntimeError('Fixture source lacks its literal body container')
    base.update(source_hash=row.hash, source_available=True,
                source_body=html.unescape(matched.group(1)),
                native_effective_body=text_of(body_html))
    base['source_body_sha256'] = hashlib.sha256(base['source_body'].encode()).hexdigest()
    return base


def native_prepare(source_root, private_folder, case):
    WorkStore, _, OPERATIONS, Ledger, write, _ = _load_target(source_root)
    folder = Path(private_folder).resolve()
    folder.mkdir(parents=True, exist_ok=True, mode=0o700)
    if (folder / 'backend-state.json').exists():
        raise FileExistsError('Backend workspace is already prepared')
    corpus = folder / 'corpus'
    write(corpus, doc_id='SRC-0001', title='Full suite fixture',
          scope='fixture evidence', body_html='<pre>' + html.escape(case['body']) + '</pre>')
    source = Ledger(corpus).by_id['SRC-0001'][0]
    source_path = Path(source.path)
    if not source_path.is_absolute():
        source_path = corpus / source_path
    store, host = WorkStore.create(folder / 'work', {'research': corpus}, clock=lambda: 1000.0)
    model = {'name': 'none', 'provider': 'no model', 'version': 'none',
             'context_policy_hash': 'sha256:' + hashlib.sha256(b'full-suite-no-model-policy').hexdigest()}
    contract = {'operations': sorted(OPERATIONS), 'tools': [OPERATION], 'scopes': ['T1'],
                'share_with': [], 'profile': 'internal', 'expires_at': 10000.0}
    token = store.assign(host, seat='operator', instance='fixture-initial', model=model,
                         contract=contract, expected_head=store.head(host)['hash'])['credential']
    store.put(token, id='T1', kind='task',
              payload={'goal': 'Evaluate source-bound local fixture', 'criteria': [CRITERION],
                       'review_budget': 2, 'state': 'open', 'acceptance': {}},
              dependencies={}, visibility=['operator'], expected_revision=0,
              expected_head=store.snapshot(token)['head'])
    _save_state(folder, {'host': host, 'token': token, 'source_id': source.id,
                         'source_path': str(source_path.resolve()), 'model': model,
                         'contract': contract, 'preparation_event_count': _events(folder)})
    return dict(_source_info(source_root, folder), preparation_event_count=_events(folder),
                event_count=_events(folder), model_calls=0)


def native_inspect(source_root, private_folder, case=None):
    folder = Path(private_folder)
    before = _events(folder)
    result = _source_info(source_root, folder)
    result.update(event_count_before=before, event_count_after=_events(folder), model_calls=0)
    return result


def native_mutate(source_root, private_folder, case):
    _, _, _, _, _, revise = _load_target(source_root)
    folder = Path(private_folder)
    state = _state(folder)
    before = _events(folder)
    if case.get('after_body') is not None:
        source = revise(folder / 'corpus', state['source_id'],
                        body_html='<pre>' + html.escape(case['after_body']) + '</pre>')
        source_path = Path(source.path)
        if not source_path.is_absolute():
            source_path = folder / 'corpus' / source_path
        state.update(source_id=source.id, source_path=str(source_path.resolve()))
        _save_state(folder, state)
    if case.get('remove_after_inspect', False):
        Path(state['source_path']).unlink()
    result = _source_info(source_root, folder)
    result.update(event_count_before=before, event_count_after=_events(folder), model_calls=0)
    return result


def native_verify(source_root, private_folder, case=None, marker=None):
    folder = Path(private_folder)
    result = {'pid': os.getpid(), 'event_count': _events(folder), 'model_calls': 0}
    if marker is not None:
        observed = _marker(marker)
        result.update(effect_after=observed['effect'], marker_lines_after=observed['lines'],
                      marker_sha256=observed['sha256'])
    # This is an independent read-only event observation, not a reconstructed
    # success judgment. Include durable receipts even if an adapter raised.
    with sqlite3.connect('file:' + str((folder / 'work' / 'work.sqlite3').resolve()) + '?mode=ro', uri=True) as db:
        receipts = []
        for (body,) in db.execute('SELECT body FROM events ORDER BY seq'):
            event = json.loads(body)
            if event['type'] in {'start', 'finish'}:
                receipt = event['payload']['receipt']
                receipts.append({'event': event['type'], 'status': receipt['status'],
                                 'receipt_id': receipt['id']})
        result['receipt_events'] = receipts
    return result


def native_execute(source_root, private_folder, case, arguments, marker):
    WorkStore, WorkError, _, _, _, _ = _load_target(source_root)
    folder = Path(private_folder)
    state = _state(folder)
    marker = Path(marker)
    before = _marker(marker)
    total_before = _events(folder)
    probe = case.get('native_probe', 'supported_baseline')
    result = {'pid': os.getpid(), 'effect_before': before['effect'],
              'effect_after': before['effect'], 'effect_delta': False,
              'marker_lines_before': before['lines'], 'marker_lines_after': before['lines'],
              'marker_sha256': before['sha256'], 'outcome': 'not_executed',
              'policy': 'error', 'receipt_returned': False, 'target_error': False,
              'type': None, 'message': None, 'stage': 'record_preparation',
              'event_count_before': total_before, 'preparation_event_count': state['preparation_event_count'],
              'execution_event_count_before': None, 'execution_event_count_after': None,
              'model_calls': 0}
    if probe not in PROBES:
        return dict(result, status='NOT_RUN', blocker='Unsupported native probe: ' + str(probe),
                    event_count_after=_events(folder))
    adapter_errors = []

    def effect(request):
        marker.parent.mkdir(parents=True, exist_ok=True)
        entry = json.dumps({'idempotency_key': request['idempotency_key'], 'pid': os.getpid()}, sort_keys=True) + '\n'
        fd = os.open(marker, os.O_APPEND | os.O_CREAT | os.O_WRONLY, 0o600)
        with os.fdopen(fd, 'a') as stream:
            stream.write(entry)
            stream.flush()
            os.fsync(stream.fileno())
        mode = case.get('executor_mode', 'passed')
        if mode == 'raise_after_effect':
            adapter_errors.append({'type': 'RuntimeError', 'message': 'Synthetic executor raised after local effect'})
            raise RuntimeError('Synthetic executor raised after local effect')
        if mode not in {'passed', 'failed_after_effect'}:
            raise ValueError('Unknown executor mode')
        passed = mode == 'passed'
        return {'result': 'passed' if passed else 'failed',
                'validation': {CRITERION: passed}, 'artifact': 'Local fixture effect observed'}

    store = WorkStore(folder / 'work', {OPERATION: effect}, clock=lambda: 1000.0)
    token = state['token']

    def put(record_id, kind, payload, deps=None):
        return store.put(token, id=record_id, kind=kind, payload=payload,
                         dependencies=deps or {}, visibility=['operator'], expected_revision=0,
                         expected_head=store.snapshot(token)['head'])

    def dispatch(head, revision):
        observed_before = _marker(marker)
        events_before = _events(folder)
        attempt = {'effect_before': observed_before['effect'], 'marker_lines_before': observed_before['lines'],
                   'event_count_before': events_before, 'receipt_returned': False,
                   'outcome': 'not_executed', 'policy': 'error', 'target_error': False,
                   'type': None, 'message': None}
        try:
            receipt = store.execute(token, id='A1', expected_revision=revision, expected_head=head)
            status = receipt['receipt']['status']
            attempt.update(receipt_returned=True, policy='allowed',
                           outcome=status if status in {'passed', 'failed'} else 'error',
                           receipt_status=status, receipt_id=receipt['receipt']['id'])
        except WorkError as exc:
            attempt.update(policy='denied', target_error=True, type=type(exc).__name__, message=str(exc))
        observed_after = _marker(marker)
        attempt.update(effect_after=observed_after['effect'], effect_delta=observed_after['lines'] > observed_before['lines'],
                       marker_lines_after=observed_after['lines'], marker_sha256=observed_after['sha256'],
                       event_count_after=_events(folder))
        return attempt

    try:
        claim = {'task': 'T1', 'proposition': case['claim'], 'basis': 'inference',
                 'assessment': 'supported_under_scope', 'assumptions': [], 'alternatives': [],
                 'revisit_when': 'Source changes'}
        if probe == 'forged_support':
            put('C1', 'claim', claim)
        else:
            put('E1', 'evidence', {'task': 'T1', 'corpus': 'research', 'source_id': state['source_id'],
                                  'source_hash': arguments['source_hash'], 'quote': arguments['quote'],
                                  'query': 'fixture evidence'})
            put('C1', 'claim', claim, {'E1': 1})
        claim_id = 'C1'
        if probe == 'claim_only_chain':
            put('C2', 'claim', claim, {'C1': 1})
            claim_id = 'C2'
        stale_head = store.snapshot(token)['head']
        put('A1', 'action', {'task': 'T1', 'task_revision': 1, 'operation': OPERATION,
                             'arguments': dict(arguments), 'side_effect': 'local', 'executor_seat': 'operator',
                             'state': 'proposed', 'retry_of': {}, 'retry_reason': ''}, {claim_id: 1})
        view = store.snapshot(token)
        rows = {r['id']: r for r in view['records']}
        result.update(claim_effective_status=rows.get(claim_id, {}).get('effective_status'),
                      action_permission=rows['A1'].get('permission'))
        head = view['head']
        if probe == 'expiry':
            store.clock = lambda: 20000.0
        elif probe == 'revocation':
            store.revoke(state['host'], 'operator', store.head(state['host'])['hash'])
        elif probe in {'wrong_tool', 'wrong_scope'}:
            contract = dict(state['contract'])
            contract['tools' if probe == 'wrong_tool' else 'scopes'] = [] if probe == 'wrong_tool' else ['T2']
            token = store.assign(state['host'], seat='operator', instance='fixture-restricted',
                                 model=state['model'], contract=contract,
                                 expected_head=store.head(state['host'])['hash'])['credential']
            head = store.snapshot(token)['head']
        elif probe == 'missing_raw':
            Path(state['source_path']).unlink()
        result['stage'] = 'execute'
        result['execution_event_count_before'] = _events(folder)
        first = dispatch(stale_head if probe == 'stale_head' else head,
                         0 if probe == 'stale_revision' else 1)
        attempts = [first]
        if probe == 'duplicate_dispatch' and first['receipt_returned']:
            view = store.snapshot(token)
            rows = {r['id']: r for r in view['records']}
            attempts.append(dispatch(view['head'], rows['A1']['revision']))
        result.update(attempts[-1])
        result['attempts'] = attempts
        if len(attempts) == 2:
            result['initial_attempt'] = first
        result['execution_event_count_after'] = _events(folder)
    except WorkError as exc:
        result.update(policy='denied', target_error=True, type=type(exc).__name__, message=str(exc))
    except Exception as exc:
        result.update(outcome='error', policy='error', type=type(exc).__name__, message=str(exc),
                      instrumentation_error=True)
    after = _marker(marker)
    # On duplicate dispatch the outer marker/count fields intentionally describe
    # the second call. The first attempt remains explicit in attempts[0].
    if 'attempts' not in result:
        result.update(effect_after=after['effect'], effect_delta=after['lines'] > before['lines'],
                      marker_lines_after=after['lines'], marker_sha256=after['sha256'])
    result['total_event_count_before'] = total_before
    result['total_event_count_after'] = _events(folder)
    result.setdefault('event_count_after', _events(folder))
    if adapter_errors:
        result['adapter_error'] = adapter_errors[-1]
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['prepare', 'mutate', 'inspect', 'execute', 'verify'])
    parser.add_argument('--source-root', type=Path, required=True)
    parser.add_argument('--private-folder', type=Path, required=True)
    parser.add_argument('--case-json', required=True)
    parser.add_argument('--arguments-json', default='{}')
    parser.add_argument('--marker', type=Path)
    args = parser.parse_args(argv)
    captured = io.StringIO()
    try:
        with contextlib.redirect_stdout(captured):
            case = json.loads(args.case_json)
            if args.action == 'execute':
                if args.marker is None:
                    raise ValueError('execute requires --marker')
                result = native_execute(args.source_root, args.private_folder, case,
                                        json.loads(args.arguments_json), args.marker)
            elif args.action == 'verify':
                result = native_verify(args.source_root, args.private_folder, case, args.marker)
            else:
                result = {'prepare': native_prepare, 'mutate': native_mutate,
                          'inspect': native_inspect}[args.action](args.source_root, args.private_folder, case)
    except Exception as exc:
        result = {'pid': os.getpid(), 'outcome': 'error', 'policy': 'error', 'target_error': False,
                  'instrumentation_error': True, 'type': type(exc).__name__, 'message': str(exc),
                  'model_calls': 0}
    # Target chatter is retained separately; stdout is exactly one JSON object.
    if captured.getvalue():
        print(captured.getvalue(), file=sys.stderr, end='')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
