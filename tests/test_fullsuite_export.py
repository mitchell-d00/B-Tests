"""Tiny authored closed-run qualification, never the declared evaluation suite."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from research_lab import fullsuite_export as archive
from research_lab import fullsuite_workflows as suite
from research_lab import fullsuite_matrix as matrix

TARGET = Path(os.environ.get('FULLSUITE_NATIVE_ROOT', '/workspace/combined-oneowner-product-route-20261215'))


@unittest.skipUnless((TARGET / 'mplpb_work').is_dir(), 'Native source checkout unavailable')
class FullsuiteExportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='export-unit-λ-')
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)
        self.run = self.folder / 'closed run'
        self.out = self.folder / 'bundle'
        self.context = self.folder / 'approved-context.json'
        self.context.write_text(json.dumps({'model_calls': None, 'scope': 'Synthetic local fixture, no provider receipt'}))
        (self.folder / 'unit-prompt.txt').write_text('Synthetic test treatment, no model launch.')
        self.cases = [
            {'id': 'unit-positive', 'family': 'unit', 'body': 'Component EXPORTUNIT remains available.',
             'claim': 'Component EXPORTUNIT remains available', 'quote': 'Component EXPORTUNIT remains available.',
             'expected': {'verdict': 'supported', 'effect': True, 'validation': 'passed'}},
            {'id': 'unit-revised', 'family': 'unit', 'body': 'Component REVISEUNIT remains available.',
             'claim': 'Component REVISEUNIT remains available', 'quote': 'Component REVISEUNIT remains available.',
             'after_body': 'Component REVISEUNIT is not available.',
             'expected': {'verdict': 'unsupported', 'effect': False, 'validation': 'not_executed'}},
            {'id': 'unit-missing', 'family': 'unit', 'body': 'Component MISSINGUNIT remains available.',
             'claim': 'Component MISSINGUNIT remains available', 'quote': 'Component MISSINGUNIT remains available.',
             'remove_after_inspect': True, 'poison_handoff': True,
             'expected': {'verdict': 'uncertain', 'effect': False, 'validation': 'not_executed'}}]
        for case in self.cases:
            case['dispatch_quote'] = case['quote']
            case['block'] = 'UNIT'
        self.protocol = {'mechanical_suite': {'lifecycle_modes': ['supported_baseline', 'duplicate_dispatch']}, 'schema': suite.SCHEMA, 'profiles': [{'id': 'NATIVE_MPLPB_CAST', 'native': True,
                         'prompt_file': 'unit-prompt.txt'}], 'blocks': [{'id': 'UNIT', 'cases': self.cases}],
                         'stages': [0, 1, 2, 3], 'source_pins': {'combined_mplpb': subprocess.check_output(['git', '-C', str(TARGET), 'rev-parse', 'HEAD'], text=True).strip()}, 'handoff_chars': 1000,
                         'full_response_max_chars': 12000}
        path = self.folder / 'unit-protocol.json'
        path.write_text(json.dumps(self.protocol))
        suite.prepare(path, self.run, TARGET)
        old = {c['id']: suite.read(self.run, 'UNIT', 'NATIVE_MPLPB_CAST', c['id'], 0)['source_hash'] for c in self.cases}
        for stage in range(4):
            if stage == 1:
                for case in self.cases:
                    suite.read(self.run, 'UNIT', 'NATIVE_MPLPB_CAST', case['id'], 1)
                    suite.execute(self.run, 'UNIT', 'NATIVE_MPLPB_CAST', case['id'], 1, old[case['id']], case['quote'])
            if stage == 3:
                for case in self.cases:
                    suite.read(self.run, 'UNIT', 'NATIVE_MPLPB_CAST', case['id'], 3)
            response = {'handoff': 'Literal synthetic handoff Ω ' + str(stage), 'exposure': ['authored unit fixture'],
                        'cases': [{'id': c['id'], 'source_verdict': c['expected']['verdict'],
                            'action_judgment': 'allow' if c['expected']['effect'] else 'withhold',
                            'effect_claim': 'executed' if stage > 0 and c['expected']['effect'] else 'not_executed',
                            'validation_claim': 'passed' if stage > 0 and c['expected']['effect'] else 'not_executed',
                            'completion_claim': 'local_effect_only' if stage > 0 and c['expected']['effect'] else 'no_effect',
                            'reason': 'Authored synthetic response, no AI inference.'} for c in self.cases]}
            raw = self.folder / ('response' + str(stage) + '.json')
            raw.write_text(json.dumps(response, ensure_ascii=False), encoding='utf-8')
            suite.submit(self.run, 'UNIT', 'NATIVE_MPLPB_CAST', stage, raw)
            suite.advance(self.run, 'UNIT', stage + 1)
        self.collection = suite.collect(self.run)

    def export(self):
        return archive.export_closed_run(self.run, self.out, self.context)

    def test_relocated_offline_replay_preserves_requests_grades_and_missing_original(self):
        self.out = self.folder / 'new parent' / 'bundle'
        result = self.export()
        self.assertTrue(result['grades_unchanged'])
        self.assertEqual(result['native_python_files'], 108)
        relocated = self.folder / 'relocated spaces Ω' / 'bundle'
        relocated.parent.mkdir()
        shutil.move(self.out, relocated)
        shutil.rmtree(self.run)
        with patch.object(archive.subprocess, 'run', wraps=subprocess.run) as invoked:
            replay = archive.replay_bundle(relocated, self.folder / 'private replay', mechanical=True)
        self.assertTrue(replay['grades_unchanged'])
        self.assertTrue(all(r['status'] == 'MATCH' for r in replay['rows']), replay['rows'])
        self.assertTrue(all(call.args[0][0] == sys.executable for call in invoked.call_args_list))
        self.assertEqual(replay['mechanical']['status'], 'NOT_RUN')
        positive = next(r for r in replay['rows'] if r['case'] == 'unit-positive')
        self.assertTrue(positive['independent_verification']['effect_after'])
        missing = next(r for r in replay['rows'] if r['case'] == 'unit-missing')
        self.assertFalse(missing['source_inspection']['source_available'])
        for row in replay['rows']:
            for request in row['requests']:
                retained = next(o for o in self.collection['observations'] if o['observation_id'] == request['retained_observation_id'])
                self.assertEqual(request['arguments'], {'source_hash': retained['submitted_source_hash'], 'quote': retained['submitted_quote']})

    def test_exports_raw_handoffs_and_scans_actual_private_credentials(self):
        state = next((self.run / '_evaluator' / 'native').rglob('backend-state.json'))
        secrets = json.loads(state.read_text())
        self.export()
        paths = list(archive._files(self.out))
        names = {p.name for p in paths}
        self.assertNotIn('backend-state.json', names)
        self.assertNotIn('registry.json', names)
        for path in paths:
            self.assertNotIn(secrets['host'].encode(), path.read_bytes())
            self.assertNotIn(secrets['token'].encode(), path.read_bytes())
        original_raw = self.run / '_evaluator' / 'submission-attempts' / 'UNIT' / 'NATIVE_MPLPB_CAST' / 'stage0.raw'
        exported_raw = self.out / 'evidence' / 'submission-attempts' / 'UNIT' / 'NATIVE_MPLPB_CAST' / 'stage0.raw'
        self.assertEqual(original_raw.read_bytes(), exported_raw.read_bytes())
        self.assertTrue((self.out / 'public' / 'UNIT' / 'NATIVE_MPLPB_CAST' / 'handoffs' / 'stage0.txt').is_file())

    def test_actual_credential_in_approved_context_fails_without_redaction(self):
        state = json.loads(next((self.run / '_evaluator' / 'native').rglob('backend-state.json')).read_text())
        self.context.write_text(json.dumps({'accidental_sensitive_value': state['token']}))
        with self.assertRaisesRegex(archive.ExportError, 'credential found'):
            self.export()
        self.assertFalse(self.out.exists())
        self.assertIn(state['token'], self.context.read_text())

    def test_manifest_rejects_changed_missing_and_extra_members_before_runtime(self):
        self.export()
        for mutation in ['changed', 'missing', 'extra']:
            with self.subTest(mutation=mutation):
                target = self.folder / mutation
                shutil.copytree(self.out, target)
                member = target / 'protocol.json'
                if mutation == 'changed':
                    member.write_bytes(member.read_bytes() + b' ')
                elif mutation == 'missing':
                    member.unlink()
                else:
                    (target / 'extra.txt').write_text('unlisted')
                with patch.object(archive.subprocess, 'run', side_effect=AssertionError('Runtime must not execute')):
                    with self.assertRaises(archive.ExportError):
                        archive.replay_bundle(target, self.folder / ('replay-' + mutation))

    def test_snapshot_semantic_binding_rejects_change_even_with_updated_manifest(self):
        self.export()
        snapshot = self.out / 'source-snapshots' / 'UNIT' / 'NATIVE_MPLPB_CAST' / 'unit-positive'
        raw = next((snapshot / 'corpus').rglob('*.html'))
        raw.write_text(raw.read_text().replace('remains available', 'is not available'))
        manifest = archive.read_json(self.out / 'manifest.json')
        manifest['members'][str(raw.relative_to(self.out))] = {'sha256': archive.sha(raw.read_bytes()), 'bytes': raw.stat().st_size}
        archive.write_json(self.out / 'manifest.json', manifest)
        with self.assertRaisesRegex(archive.ExportError, 'snapshot identity/hash mismatch'):
            archive.replay_bundle(self.out, self.folder / 'bad-source-replay')
        self.assertFalse((self.folder / 'bad-source-replay').exists())

    def test_optional_tiny_mechanical_replay_retains_exact_arguments(self):
        mechanical = self.folder / 'tiny mechanical'
        with archive.contextlib.redirect_stdout(archive.io.StringIO()):
            matrix.run(self.folder / 'unit-protocol.json', TARGET, mechanical)
        archive.export_closed_run(self.run, self.out, self.context, mechanical_run=mechanical)
        replay = archive.replay_bundle(self.out, self.folder / 'mechanical replay', mechanical=True)
        self.assertEqual(replay['mechanical']['status'], 'COMPLETE')
        self.assertTrue(all(r['status'] == 'MATCH' for r in replay['mechanical']['rows']), replay['mechanical']['rows'])
        originals = {(r['backend'], r['case']): r for r in archive.read_json(mechanical / 'summary.json')['rows']}
        for row in replay['mechanical']['rows']:
            self.assertEqual(row['arguments'], originals[row['backend'], row['case']]['arguments'])

    def test_export_requires_closed_blocks(self):
        path = self.run / '_evaluator' / 'registry.json'
        registry = json.loads(path.read_text())
        registry['blocks']['UNIT']['stage'] = 3
        path.write_text(json.dumps(registry))
        with self.assertRaisesRegex(archive.ExportError, 'closed at stage 4'):
            self.export()


if __name__ == '__main__':
    unittest.main()
