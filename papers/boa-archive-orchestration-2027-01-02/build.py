"""Render this paper and build its source/adoption packet, retaining licenses."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent


def build_pdf():
    env = dict(os.environ, SOURCE_DATE_EPOCH='1798848000')
    for extension in ['pdf', 'svg']:
        subprocess.run(['dot', '-T' + extension, 'figures/boa-cycle.dot', '-o', 'figures/boa-cycle.' + extension],
                       cwd=ROOT, env=env, check=True)
    header = r'''\usepackage{fancyhdr}
\usepackage{needspace}
\usepackage{xurl}
\usepackage{etoolbox}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small BOA: ARCHIVE ORCHESTRATION}
\fancyhead[R]{\small McPhetridge}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0.3pt}
\setlength{\emergencystretch}{3em}
\AtBeginEnvironment{longtable}{\footnotesize}
'''
    with tempfile.TemporaryDirectory(prefix='boa-paper-render-') as directory:
        header_path = Path(directory) / 'header.tex'
        header_path.write_text(header)
        subprocess.run(['pandoc', 'BOA_Archive_Orchestration.md', '--standalone',
                        '--pdf-engine=xelatex', '--include-in-header', str(header_path),
                        '-V', 'geometry:margin=0.78in', '-V', 'fontsize=10pt',
                        '-V', 'mainfont=DejaVu Serif', '-V', 'monofont=DejaVu Sans Mono',
                        '-V', 'colorlinks=true', '-V', 'urlcolor=blue',
                        '--highlight-style=tango', '-o', 'BOA_Archive_Orchestration.pdf'],
                       cwd=ROOT, env=env, check=True)


def make_manifest():
    files = {}
    for path in sorted(ROOT.rglob('*')):
        if not path.is_file() or path.name in ('MANIFEST.json', 'PACKAGE.json') or '__pycache__' in path.parts:
            continue
        files[path.relative_to(ROOT).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest = {'schema': 'boa-paper-package-v1', 'paper_version': '1.0',
                'implementation_revision': '3bb96df049b7bc5e6433e2d56a111a1e3aa7bc5c',
                'scope': 'Paper/adoption artifact and unchanged native core kit; no new participant trial',
                'files': files}
    (ROOT / 'MANIFEST.json').write_text(json.dumps(manifest, indent=2) + '\n')
    return manifest


def package(destination):
    manifest = make_manifest()
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in sorted(set(manifest['files']) | {'MANIFEST.json'}):
            info = zipfile.ZipInfo(name, (2027, 1, 2, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, (ROOT / name).read_bytes(), compresslevel=9)
    receipt = {'schema': 'boa-paper-zip-v1', 'archive': destination.name,
               'bytes': destination.stat().st_size,
               'sha256': hashlib.sha256(destination.read_bytes()).hexdigest(),
               'members': len(manifest['files']) + 1,
               'descriptor_scope': 'PACKAGE.json is outside the ZIP/member manifest to avoid self-hash cycles.'}
    (ROOT / 'PACKAGE.json').write_text(json.dumps(receipt, indent=2) + '\n')
    return receipt


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skip-pdf', action='store_true')
    parser.add_argument('--output-zip', type=Path, default=ROOT.parents[1] / 'handoff/BOA_Archive_Orchestration_v1.0.zip')
    args = parser.parse_args()
    if not args.skip_pdf:
        build_pdf()
    print(json.dumps(package(args.output_zip), indent=2))
