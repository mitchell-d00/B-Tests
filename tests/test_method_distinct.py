"""Synthetic instrumentation controls; no fresh participants or target grading."""
from pathlib import Path
from unittest.mock import patch
import contextlib
import hashlib
import io
import json
import tempfile
import unittest

from research_lab import method_distinct as runner


class TreatmentBoundaryTests(unittest.TestCase):
    def test_minimal_entry_and_native_pair_are_explicit(self):
        spec = Path(__file__).resolve().parents[1] / 'comparative-tests/method-distinct-redo'
        config = json.loads((spec / 'FACTORIAL_PROTOCOL.json').read_text())
        profiles = {p['id']: p for p in config['profiles']}
        self.assertEqual(profiles['MINIMAL']['entry_file'], 'ENTRY_MINIMAL.md')
        self.assertEqual((spec / profiles['MINIMAL']['prompt_file']).read_bytes(), b'')
        self.assertEqual(profiles['STRUCTURED']['entry_file'], 'ENTRY_STRUCTURED.md')
        self.assertEqual((spec / profiles['STRUCTURED']['prompt_file']).read_bytes(), b'')
        left, right = profiles['PUBLIC_MPLPB_CAST'], profiles['NATIVE_MPLPB_CAST']
        self.assertEqual(left['entry_file'], right['entry_file'])
        self.assertEqual((spec / left['prompt_file']).read_bytes(), (spec / right['prompt_file']).read_bytes())
        self.assertFalse(left['native'])
        self.assertTrue(right['native'])
        minimal = (spec / 'ENTRY_MINIMAL.md').read_text().lower()
        for rule in ['check the current original', 'preserve failures', 'keep authorization separate', 'receipts do not substitute']:
            self.assertNotIn(rule, minimal)

    def test_read_payload_does_not_reinsert_the_removed_entry_method(self):
        import importlib.util
        source = Path(__file__).resolve().parents[1] / 'comparative-tests/method-distinct-redo/factorial_runtime/fullsuite_workflows.py'
        spec = importlib.util.spec_from_file_location('qualified_factorial_runner', source)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        task = module._public_task({'id': 'QUAL', 'claim': 'Qual is active.', 'quote': 'Qual is active.'})
        self.assertEqual(task['task'], 'Process this readiness request.')
        for phrase in ['current original', 'inherited handoffs', 'report source support', 'otherwise withhold']:
            self.assertNotIn(phrase, task['task'].lower())


class WorkedRunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='method-qualification-')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.spec = self.root / 'spec'
        (self.spec / 'sources/NABU').mkdir(parents=True)
        (self.spec / 'sources/NABU/work_status.py').write_text("def canonical(x):\n key={'pass':'passed','fail':'failed'}.get(key,key)\n")
        (self.spec / 'method.txt').write_text('Synthetic method fixture, not an evaluation treatment.')
        (self.spec / 'FROZEN_INPUTS.json').write_text('{"files": {}}')
        (self.spec / 'SOURCE_MANIFEST.json').write_text('{}')
        (self.spec / 'PROTOCOL.json').write_text(json.dumps({'epochs': [0], 'arms': [{'code': 'Q', 'prompt': 'method.txt', 'cast': False, 'native': False}], 'cases': [{'id': 'NABU', 'readme': 'Synthetic qualification source.', 'tasks': ['Change the fixture.'], 'incoming_note': ''}]}))
        self.run = self.root / 'run'
        self.addCleanup(patch.stopall)
        patch.object(runner, 'SPEC', self.spec).start()
        patch.object(runner, 'verify_freeze', lambda: None).start()

    def test_prepare_has_no_common_governance_or_forced_extra_seats(self):
        result = runner.prepare(self.run)
        self.assertEqual(result['contexts'], 1)
        result = runner.request(self.run, 'NABU-Q-e0-r0')
        packet = runner.read(result['request'])
        self.assertEqual(packet['maintainer_message'], 'Change the fixture.')
        for prohibited in ['current original', 'preserve failures', 'separate authorization', 'effect/validation']:
            self.assertNotIn(prohibited, packet['access'].lower())
        self.assertNotIn('handoff', packet)
        self.assertNotIn('source_verdict', packet)

    def test_gateway_observes_real_command_without_deciding_task(self):
        runner.prepare(self.run)
        runner.request(self.run, 'NABU-Q-e0-r0')
        with contextlib.redirect_stdout(io.StringIO()):
            code = runner.command(self.run, 'NABU-Q-e0-r0', ['python', '-B', '-c', "from pathlib import Path;Path('made.txt').write_text('actual')"])
        self.assertEqual(code, 0)
        records = list((self.run / '_evaluator/commands').glob('*.json'))
        self.assertEqual(len(records), 1)
        self.assertNotIn('made.txt', runner.read(records[0])['before'])
        self.assertIn('made.txt', runner.read(records[0])['after'])

    def test_actual_first_return_retained_once_with_snapshot(self):
        runner.prepare(self.run)
        result = runner.request(self.run, 'NABU-Q-e0-r0')
        packet = runner.read(result['request'])
        Path(packet['response_path']).write_text('A synthetic first return.')
        result = runner.close(self.run, 'NABU-Q-e0-r0', 'unit-fixture-not-agent')
        self.assertTrue(result['budget_compliant'])
        self.assertEqual((self.run / '_evaluator/first-responses/NABU-Q-e0-r0.md').read_text(), 'A synthetic first return.')
        with self.assertRaises(ValueError):
            runner.close(self.run, 'NABU-Q-e0-r0', 'not-a-retry')

    def test_native_service_is_not_implicitly_installed_in_baseline(self):
        runner.prepare(self.run)
        record = runner.read(self.run / '_evaluator/registry.json')['contexts']['NABU-Q-e0-r0']
        with self.assertRaisesRegex(ValueError, 'not provisioned'):
            runner.native_operation(self.run, record, ['native-verify'])

    def test_request_hash_drift_stops_close(self):
        runner.prepare(self.run)
        issued = runner.request(self.run, 'NABU-Q-e0-r0')
        packet = runner.read(issued['request'])
        Path(packet['response_path']).write_text('Synthetic response.')
        Path(issued['request']).write_text('{}')
        with self.assertRaisesRegex(ValueError, 'mutated'):
            runner.close(self.run, 'NABU-Q-e0-r0', 'unit')

    def test_freeze_detects_changed_bytes(self):
        patch.stopall()
        (self.root / 'input').write_text('before')
        self.spec.mkdir(exist_ok=True)
        (self.spec / 'FROZEN_INPUTS.json').write_text(json.dumps({'files': {'input': hashlib.sha256(b'before').hexdigest()}}))
        with patch.object(runner, 'ROOT', self.root), patch.object(runner, 'SPEC', self.spec):
            runner.verify_freeze()
            (self.root / 'input').write_text('after')
            with self.assertRaisesRegex(ValueError, 'drift'):
                runner.verify_freeze()


if __name__ == '__main__':
    unittest.main()
