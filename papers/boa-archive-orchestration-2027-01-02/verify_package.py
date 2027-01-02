"""Verify declared paper members and the nested portable core; execute nothing."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile

ROOT = Path(__file__).resolve().parent


def safe_name(name):
    path = PurePosixPath(name)
    if path.is_absolute() or '..' in path.parts or '\\' in name:
        raise ValueError('Unsafe manifest path')
    return path


def verify(root=ROOT):
    manifest = json.loads((root / 'MANIFEST.json').read_text())
    for name, expected in manifest['files'].items():
        safe_name(name)
        data = (root / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError('Paper member hash mismatch: ' + name)
    kit = root / 'runtime/BOA-Archive-Core-0.1.zip'
    expected = '94fe9203c2278135d76fb0caa672a675720d317fb539259136f5748587d8948d'
    if hashlib.sha256(kit.read_bytes()).hexdigest() != expected:
        raise ValueError('Pinned native kit mismatch')
    with zipfile.ZipFile(kit) as archive:
        if archive.testzip() is not None:
            raise ValueError('Native kit CRC mismatch')
        inner = json.loads(archive.read('MANIFEST.json'))
        if set(archive.namelist()) != set(inner['files']) | {'MANIFEST.json'}:
            raise ValueError('Unexpected native kit inventory')
        for name, digest in inner['files'].items():
            safe_name(name)
            if hashlib.sha256(archive.read(name)).hexdigest() != digest:
                raise ValueError('Native member hash mismatch: ' + name)
    descriptor = root / 'PACKAGE.json'
    outer = root.parents[1] / 'handoff/BOA_Archive_Orchestration_v1.0.zip'
    outer_checked = descriptor.is_file() and outer.is_file()
    if outer_checked:
        receipt = json.loads(descriptor.read_text())
        if hashlib.sha256(outer.read_bytes()).hexdigest() != receipt['sha256']:
            raise ValueError('Companion ZIP differs from its descriptor')
    return {'status': 'PASS', 'paper_members': len(manifest['files']),
            'native_members': len(inner['files']), 'outer_zip_checked': outer_checked,
            'meaning': 'Byte identity against retained references; no model/host effect or source-truth attestation.'}


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))
