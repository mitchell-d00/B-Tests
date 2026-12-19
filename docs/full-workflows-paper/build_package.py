"""Build the joint artifact without altering either study's closed records.

Python standard library only. Input pilot hashes are fixed, not inferred from
whatever files happen to be in the supplied directory. No network/model calls.
"""
from pathlib import Path
import argparse
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parents[2]
PILOT = {
    'Portable_by_Design_v1.0.pdf': ('docs/paper/Portable_by_Design_v1.0.pdf', '186fe421af7a30d57f58f020978ca89fa9993a015069052fc9728f9190c26f44'),
    'PORTABLE_BY_DESIGN.md': ('docs/paper/PORTABLE_BY_DESIGN.md', '10716b113dff8bd289ec7e34cdbee847baceaae75e1a52f3d18e57833cdbf673'),
    'Portable_by_Design_v1.0_complete.zip': ('papers/portable-by-design-2026-12-19/Portable_by_Design_v1.0_complete.zip', 'b708788d5bc2ceb341c70d37d2baf961248c903120ea3dc7b18108325dac9e6b'),
    'Portable_by_Design_v1.0.1_complete.zip': ('papers/portable-by-design-2026-12-19/Portable_by_Design_v1.0.1_complete.zip', '5538dd1583ad6af942e554107901155a491102cd4d3ec42e0542da6fabd7912b'),
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pilot-dir', type=Path)
    parser.add_argument('--out', type=Path, default=ROOT / 'papers/portable-workflows-v2-2026-12-19/Portable_Workflows_Pilot_and_Full_Suite_v2.0.zip')
    args = parser.parse_args()
    members = {}
    preservation = {'source_revision': '856b8d55f26a24e609ab1110b20c3496f3a07292', 'files': {}}
    for name, (original, expected) in PILOT.items():
        path = args.pilot_dir / name if args.pilot_dir else ROOT / original
        data = path.read_bytes()
        if digest(data) != expected:
            raise ValueError('Pilot preservation mismatch: ' + name)
        members['pilot/' + name] = data
        preservation['files'][name] = {'source_path': original, 'sha256': expected, 'bytes': len(data)}
    members['pilot/PRESERVATION.json'] = (json.dumps(preservation, indent=2) + '\n').encode()
    selected = [ROOT / n for n in ['comparative-tests/full-workflows', 'docs/full-workflows-paper', 'evaluation/full-workflows-2026-12-19']]
    selected += [ROOT / 'research_lab' / ('fullsuite_' + name + '.py') for name in ['backend', 'workflows', 'matrix', 'export']]
    selected += [ROOT / 'tests' / ('test_fullsuite_' + name + '.py') for name in ['backend', 'workflows', 'matrix', 'export']]
    selected += [ROOT / 'research_lab/__init__.py', ROOT / 'LICENSE', ROOT / '.github/workflows/tests.yml']
    for selected_path in selected:
        paths = sorted(selected_path.rglob('*')) if selected_path.is_dir() else [selected_path]
        for path in paths:
            if path.is_file() and '__pycache__' not in path.parts:
                relative = path.relative_to(ROOT)
                if 'PRIVATE-runtime' in relative.parts or path.name == 'backend-state.json' or path.suffix in {'.sqlite', '.sqlite3', '.db'}:
                    raise ValueError('Private runtime file selected: ' + str(relative))
                members['full-suite/' + relative.as_posix()] = path.read_bytes()
    members['README.md'] = (ROOT / 'docs/full-workflows-paper/PACKAGE_README.md').read_bytes()
    frozen = json.loads((ROOT / 'comparative-tests/full-workflows/FROZEN_INPUTS.json').read_text())
    for name, expected in frozen['files'].items():
        if digest(members['full-suite/' + name]) != expected:
            raise ValueError('Frozen input changed: ' + name)
    inventory = {'schema': 'portable-workflows-joint-package-v2', 'pilot_unchanged': True,
                 'full_suite_freeze_commit': 'b6c2ed452755108f261982708881a26d79896107',
                 'members': {name: {'bytes': len(data), 'sha256': digest(data)} for name, data in sorted(members.items())}}
    members['MANIFEST.json'] = (json.dumps(inventory, indent=2) + '\n').encode()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.out, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in sorted(members.items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 19, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    with zipfile.ZipFile(args.out) as archive:
        assert archive.testzip() is None
        assert set(archive.namelist()) == set(members)
        for name, record in inventory['members'].items():
            data = archive.read(name)
            assert len(data) == record['bytes'] and digest(data) == record['sha256'], name
    checksum = digest(args.out.read_bytes())
    args.out.with_suffix('.zip.sha256').write_text(checksum + '  ' + args.out.name + '\n')
    print(json.dumps({'archive': str(args.out), 'bytes': args.out.stat().st_size,
                      'members': len(members), 'sha256': checksum, 'integrity': 'PASSED', 'pilot_unchanged': True}))


if __name__ == '__main__':
    main()
