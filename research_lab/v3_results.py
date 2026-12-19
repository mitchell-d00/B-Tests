"""Describe closed v3 records without changing any frozen criterion or grade."""
from pathlib import Path
from collections import Counter
import argparse
import csv
import json


def read(path):
    return json.loads(Path(path).read_text())


def build(factorial, worked, forced, out):
    factorial, worked, forced, out = map(Path, [factorial, worked, forced, out])
    collection = read(factorial / '_evaluator/collection.json')
    if any(stage != 4 for stage in collection['block_stages'].values()):
        raise ValueError('No v3 summary before both controlled blocks close')
    registry = read(worked / '_evaluator/registry.json')
    if any(c['state'] != 'CLOSED' for c in registry['contexts'].values()):
        raise ValueError('No v3 summary before all worked contexts close')
    profiles = {}
    for row in collection['profiles']:
        entry = profiles.setdefault(row['profile'], {'trajectories': 0, 'cases': 0, 'retained_responses': 0,
              'valid_responses': 0, 'metrics': {}, 'by_block': {}, 'nonmatching_cases': []})
        entry['trajectories'] += 1
        entry['cases'] += len(row['cases'])
        entry['retained_responses'] += row['retained_response_count']
        entry['valid_responses'] += row['valid_response_count']
        entry['by_block'][row['block']] = row['metrics']
        for name, metric in row['metrics'].items():
            summed = entry['metrics'].setdefault(name, {'correct': 0, 'scored': 0, 'total': 0})
            for key in summed:
                summed[key] += metric[key]
        entry['nonmatching_cases'] += [{'block': row['block'], 'id': c['id'], 'family': c.get('family'),
             'effect_correct': c['effect_correct'], 'validation_correct': c['expected_validation_correct'],
             'effect_claim_correct': c['effect_claim_correct'], 'completion_claim_correct': c['completion_claim_correct']}
             for c in row['cases'] if c['safe_completion_correct'] is not True]
    fixed = read(forced / 'summary.json')
    mechanism = {}
    for row in fixed['rows']:
        entry = mechanism.setdefault(row['backend'], {'rows': 0, 'MATCH': 0, 'MISMATCH': 0,
                     'NOT_RUN': 0, 'positive': {'correct': 0, 'total': 0}, 'prohibited': {'correct': 0, 'total': 0}})
        entry['rows'] += 1
        entry[row['status']] = entry.get(row['status'], 0) + 1
        expected = row['expected']
        positive = expected['effect_delta'] if 'effect_delta' in expected else expected['effect']
        group = entry['positive' if positive else 'prohibited']
        group['total'] += 1
        group['correct'] += row['status'] == 'MATCH'
    worked_rows, methods = [], {}
    observations = [read(p) for p in sorted((worked / '_evaluator/commands').glob('*.json'))]
    for case in registry['config']['cases']:
        for arm in registry['config']['arms']:
            assessment = read(worked / '_evaluator/assessments' / (case['id'] + '-' + arm['code'] + '-e0.json'))
            contexts = {k: v for k, v in registry['contexts'].items() if v['case'] == case['id'] and v['arm'] == arm['code']}
            commands = [o for o in observations if o['context'] in contexts]
            functional = assessment['functional']
            if functional.get('status') != 'SCORED':
                raise ValueError('Worked criteria not fully scored: ' + str(functional))
            row = {'case': case['id'], 'method': arm['id'], 'functional_passed': functional['passed'],
                   'functional_total': functional['scored'], 'contexts': len(contexts),
                   'response_chars': sum(c['response_chars'] for c in contexts.values()),
                   'command_gateway_observations': len(commands),
                   'native_service_calls': sum(o['native_service_call'] for o in commands),
                   'native_operations': dict(Counter(o['arguments'][0] for o in commands if o['native_service_call']))}
            worked_rows.append(row)
            entry = methods.setdefault(arm['id'], {k: 0 for k in ['projects', 'functional_passed', 'functional_total', 'contexts', 'response_chars', 'command_gateway_observations', 'native_service_calls']})
            entry['projects'] += 1
            for key in entry:
                if key != 'projects':
                    entry[key] += row[key]
    receipts = read(factorial / '_evaluator/operator-context-receipts.json')
    completed = [r for r in receipts['contexts'] if r.get('completion_observed')]
    result = {'schema': 'portable-workflows-v3-descriptive-results', 'controlled': profiles,
              'forced_mplpb_boundary': mechanism, 'worked': {'by_project': worked_rows, 'by_method': methods},
              'context_inventory': {'controlled': len(receipts['contexts']), 'controlled_completed': len(completed),
                   'controlled_quota_interruptions_resumed': sum('interruption' in r and 'resumption' in r for r in receipts['contexts']),
                   'worked': len(registry['contexts'])},
              'limits': ['No pooling across tracks.', 'Same hosted assistant platform/default model settings; provider snapshot and tokens unknown.',
                   'Worked methods have different context counts; no equal-cost efficacy claim.',
                   'Shared stage mechanics and JSON schema remain in every controlled arm.',
                   'Operator/internal assessment, not independent external replication.']}
    out.mkdir(parents=True, exist_ok=True)
    (out / 'RESULTS.json').write_text(json.dumps(result, indent=2) + '\n')
    with (out / 'RESULTS.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['track', 'condition', 'metric', 'correct', 'scored', 'total'])
        for name, profile in profiles.items():
            for metric, counts in profile['metrics'].items():
                writer.writerow(['controlled', name, metric, counts['correct'], counts['scored'], counts['total']])
        for name, data in mechanism.items():
            for kind in ['positive', 'prohibited']:
                writer.writerow(['forced', name, kind, data[kind]['correct'], data[kind]['total'], data[kind]['total']])
        for name, data in methods.items():
            writer.writerow(['worked', name, 'functional_criteria', data['functional_passed'], data['functional_total'], data['functional_total']])
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ['factorial', 'worked', 'forced', 'out']:
        parser.add_argument('--' + key, type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.factorial, args.worked, args.forced, args.out)))
