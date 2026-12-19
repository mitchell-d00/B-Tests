"""Synthetic transport controls; no study participants or declared case results."""
from pathlib import Path
import hashlib
import json
import tempfile
import unittest
from unittest.mock import patch

from research_lab import method_distinct_export as archive


class WorkedTransportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='v3-transport-λ-')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.spec = self.root / 'study'
        self.run = self.root / 'run'
        self.out = self.root / 'transport with spaces'
        self.spec.mkdir()
        self.config = {'cases': [{'id': 'QUAL'}], 'arms': [{'code': 'Q', 'prompt': 'method.txt'}]}
        for name, value in [('PROTOCOL.json', self.config), ('CLAIM_MAP.json', {'qualification_only': True}),
                            ('SOURCE_MANIFEST.json', {}), ('FROZEN_INPUTS.json', {'status': 'QUALIFICATION_ONLY', 'files': {}})]:
            archive.write(self.spec / name, value)
        (self.spec / 'method.txt').write_text('Synthetic transport method, no target.')
        probe = """from pathlib import Path
import sys,json
root=Path(sys.argv[sys.argv.index('--root')+1]);ok=(root/'value.txt').read_text()=='qualification'
print(json.dumps({'status':'SCORED','passed':int(ok),'scored':1,'rows':[{'id':'value','pass':ok}]}))
"""
        (self.spec / 'probes.py').write_text(probe)
        self.key = 'QUAL-Q-e0-r0'
        public = self.run / 'assignments/QUAL/Q'
        public.mkdir(parents=True)
        (public / 'method.txt').write_bytes((self.spec / 'method.txt').read_bytes())
        request = public / 'request.json'
        archive.write(request, {'qualification_only': True})
        response = public / 'response.md'
        response.write_text('Synthetic first return.')
        ev = self.run / '_evaluator'
        for folder in ['objects', 'commands', 'assessments', 'first-responses', 'initial-snapshots']:
            (ev / folder).mkdir(parents=True)
        data = b'qualification'
        digest = hashlib.sha256(data).hexdigest()
        (ev / 'objects' / digest).write_bytes(data)
        (ev / 'first-responses' / (self.key + '.md')).write_bytes(response.read_bytes())
        row = {'case': 'QUAL', 'arm': 'Q', 'epoch': 0, 'seat': 0, 'state': 'CLOSED',
               'request': str(request), 'request_sha256': archive.sha(request.read_bytes()),
               'response_sha256': archive.sha(response.read_bytes()), 'after': {'value.txt': digest}}
        archive.write(ev / 'registry.json', {'config': self.config, 'contexts': {self.key: row}})
        archive.write(ev / 'launches.json', {'contexts': [{'context': self.key, 'qualification_only': True}]})
        archive.write(ev / 'assessments/QUAL-Q-e0.json', {'functional': {'status': 'SCORED', 'passed': 1, 'scored': 1, 'rows': [{'id': 'value', 'pass': True}]}})
        patch.object(archive, 'ROOT', self.root).start()
        patch.object(archive, 'SPEC', self.spec).start()
        self.addCleanup(patch.stopall)

    def test_extract_relocation_replays_actual_snapshot_without_inference(self):
        archive.export(self.run, self.out)
        result = archive.replay(self.out, self.root / 'cold relocated output λ')
        self.assertEqual(result['model_calls'], 0)
        self.assertEqual(result['rows'][0]['status'], 'MATCH')
        self.assertEqual((self.out / 'first-responses' / (self.key + '.md')).read_text(), 'Synthetic first return.')

    def test_changed_missing_and_extra_members_are_rejected(self):
        archive.export(self.run, self.out)
        member = self.out / 'first-responses' / (self.key + '.md')
        old = member.read_bytes()
        member.write_text('changed')
        with self.assertRaisesRegex(ValueError, 'inventory'):
            archive.verify(self.out)
        member.unlink()
        with self.assertRaisesRegex(ValueError, 'inventory'):
            archive.verify(self.out)
        member.write_bytes(old)
        hidden = self.out / 'nested/MANIFEST.json'
        hidden.parent.mkdir()
        hidden.write_text('{}')
        with self.assertRaisesRegex(ValueError, 'inventory'):
            archive.verify(self.out)

    def test_incomplete_context_does_not_become_completed_export(self):
        path = self.run / '_evaluator/registry.json'
        value = archive.read(path)
        value['contexts'][self.key]['state'] = 'ISSUED'
        archive.write(path, value)
        with self.assertRaisesRegex(ValueError, 'must close'):
            archive.export(self.run, self.out)

    def test_changed_first_return_cannot_be_exported_as_original(self):
        (self.run / '_evaluator/first-responses' / (self.key + '.md')).write_text('replacement')
        with self.assertRaisesRegex(ValueError, 'First response drift'):
            archive.export(self.run, self.out)

    def test_symbolic_link_is_rejected_before_copy(self):
        (self.run / 'assignments/QUAL/Q/link').symlink_to(self.spec / 'method.txt')
        with self.assertRaisesRegex(ValueError, 'symbolic link'):
            archive.export(self.run, self.out)


if __name__ == '__main__':
    unittest.main()
