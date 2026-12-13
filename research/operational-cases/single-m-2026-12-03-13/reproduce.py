"""Recompute the frozen single-M public-record counts; never writes to a service."""
import argparse
import hashlib
import json
from pathlib import Path
import urllib.error
import urllib.request
import zipfile

BASE = 'e5446c04f8fbf929aefa56d95d1e1531a785df59'
END = '95cae41c96e851758161e7301ad4a2b065bbdad8'
REPO = 'mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages'


def disposition(row, cutoff):
    if row['merged_at'] and row['merged_at'] <= cutoff:
        return 'merged'
    if row['closed_at'] and row['closed_at'] <= cutoff:
        return 'closed_unmerged'
    return 'open'


def counts(rows, start, end):
    opened = [r for r in rows if start <= r['created_at'] <= end]
    merged = [r for r in rows if r['merged_at'] and start <= r['merged_at'] <= end]
    result = dict(opened=len(opened), merged_in_window=len(merged),
                  opened_dispositions={k: sum(disposition(r, end) == k for r in opened)
                                       for k in ['merged', 'closed_unmerged', 'open']},
                  merged_from_before_window=sorted(r['number'] for r in merged if r['created_at'] < start))
    return result


def get_json(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'single-m-record-replay', 'Accept': 'application/vnd.github+json'})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data', type=Path, default=Path(__file__).parent)
    p.add_argument('--bundle', type=Path)
    p.add_argument('--public', action='store_true', help='also reread immutable public commit comparison and current served Scatter files')
    p.add_argument('--output', type=Path)
    args = p.parse_args()
    if args.output and args.output.exists():
        raise SystemExit('Use a fresh output path; earlier observations are retained')
    bundle = zipfile.ZipFile(args.bundle) if args.bundle else None
    def read(name):
        return bundle.read('data/' + name) if bundle else (args.data / name).read_bytes()
    checks = []
    def check(name, value):
        checks.append({'name': name, 'passed': bool(value)})
    if bundle:
        check('zip_crc', bundle.testzip() is None)
        manifest = dict((name, digest) for digest, name in
                        (line.split('  ', 1) for line in bundle.read('SHA256SUMS').decode().splitlines()))
        check('exact_member_inventory', set(bundle.namelist()) == set(manifest) | {'SHA256SUMS'})
        check('all_member_hashes', all(hashlib.sha256(bundle.read(n)).hexdigest() == h for n, h in manifest.items()))
    rows = json.loads(read('combined-pr-metadata.json'))
    expected = json.loads(read('verified-counts.json'))
    ids = [r['number'] for r in rows]
    check('complete_declared_pr_interval', len(ids) == len(set(ids)) == 297 and set(ids) == set(range(1, 299)) - {15})
    c = counts(rows, expected['calendar_window']['start_utc'], expected['calendar_window']['cutoff_utc'])
    check('calendar_openings_and_dispositions', c['opened'] == 85 and c['opened_dispositions'] == {'merged': 40, 'closed_unmerged': 6, 'open': 39})
    check('all_merges_include_older_openings', c['merged_in_window'] == 42 and c['merged_from_before_window'] == [198, 199])
    window = expected['checkpoint_pr_window']
    checkpoint_rows = [r for r in rows if window['start_exclusive'] < r['created_at'] <= window['cutoff_utc']]
    check('separate_checkpoint_counts', len(checkpoint_rows) == 63 and all(
        sum(disposition(r, window['cutoff_utc']) == kind for r in checkpoint_rows) == value
        for kind, value in {'merged': 38, 'closed_unmerged': 6, 'open': 19}.items()))
    commits = json.loads(read('scatter-commits.json'))
    builds = json.loads(read('scatter-pages-builds.json'))
    check('scatter_named_commits_and_publication', any(r['sha'] == '5f03ea3c95515d4d176c4aec2ab286251748d75c' and r['committer_date'] == '2026-12-13T15:55:28Z' for r in commits) and any(
        r['commit'] == '90c67717abb55846084993c71a7c0e32d2c1ce06' and r['status'] == 'built' and r['updated_at'] == '2026-12-13T16:08:34Z' for r in builds))
    public = []
    if args.public:
        try:
            comp = get_json('https://api.github.com/repos/' + REPO + '/compare/' + BASE + '...' + END)
            check('public_pinned_commit_comparison', comp['ahead_by'] == 242 and comp['behind_by'] == 0 and comp['merge_base_commit']['sha'] == BASE)
            source = json.loads(read('scatter-public-readback.json'))
            for f in source['files']:
                with urllib.request.urlopen(f['url'], timeout=60) as response:
                    observed = response.read()
                raw = 'https://raw.githubusercontent.com/mitchell-d00/scatter-sandbox-and-test-harness/' + source['source'] + '/' + f['path']
                with urllib.request.urlopen(raw, timeout=60) as response:
                    pinned = response.read()
                matches = observed == pinned and hashlib.sha256(pinned).hexdigest() == f['sha256']
                public.append({'path': f['path'], 'matches_frozen_pin': matches})
            check('public_scatter_files', all(r['matches_frozen_pin'] for r in public))
        except (urllib.error.HTTPError, urllib.error.URLError) as error:
            public.append({'availability_error': str(error)})
    result = {'scope': 'Frozen public-record reconstruction for one directing operator; no experiment, workload or human labor rerun',
              'checks': checks, 'calendar': c, 'public_readback': public,
              'outcome': 'PASS' if all(r['passed'] for r in checks) else 'FAIL',
              'public_availability': 'unavailable' if any('availability_error' in r for r in public) else ('checked' if args.public else 'not_requested')}
    if result['public_availability'] == 'unavailable':
        result['outcome'] = 'INCOMPLETE'
    if bundle:
        bundle.close()
    text = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text)
    print(text, end='')
    if result['outcome'] != 'PASS' or result['public_availability'] == 'unavailable':
        raise SystemExit(1)


if __name__ == '__main__':
    main()
