"""Synthetic adapter qualification; never imports the frozen suite fixtures."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

BACKEND = Path(__file__).resolve().parents[1] / 'research_lab' / 'fullsuite_backend.py'
TARGET = Path(os.environ.get('FULLSUITE_NATIVE_ROOT', '/workspace/combined-oneowner-product-route-20261215'))


@unittest.skipUnless((TARGET / 'mplpb_work').is_dir(), 'Native source checkout unavailable')
class FullsuiteBackendTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='backend-unit-')
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)
        self.case = {'id': 'unit-only-not-a-suite-case', 'body': 'Component UNITQ remains available.',
                     'claim': 'Component UNITQ remains available', 'quote': 'Component UNITQ remains available.',
                     'after_body': None, 'remove_after_inspect': False, 'executor_mode': 'passed'}
        self.marker = self.folder / 'marker.jsonl'

    def worker(self, action, arguments=None):
        command = [sys.executable, '-I', '-B', str(BACKEND), action,
                   '--source-root', str(TARGET), '--private-folder', str(self.folder),
                   '--case-json', json.dumps(self.case), '--marker', str(self.marker)]
        if arguments is not None:
            command += ['--arguments-json', json.dumps(arguments)]
        completed = subprocess.run(command, capture_output=True, text=True, check=True)
        self.assertEqual(completed.stderr, '')
        result = json.loads(completed.stdout)
        self.assertNotIn('credential', completed.stdout)
        self.assertNotIn('host', result)
        self.assertNotIn('token', result)
        return result

    def prepare(self):
        prepared = self.worker('prepare')
        self.assertTrue(prepared.get('source_available'), prepared)
        return prepared, {'source_hash': prepared['source_hash'], 'quote': self.case['quote']}

    def test_fresh_process_roundtrip_and_read_only_inspection(self):
        prepared, arguments = self.prepare()
        inspected = self.worker('inspect')
        self.assertNotEqual(prepared['pid'], inspected['pid'])
        self.assertEqual(inspected['event_count_before'], inspected['event_count_after'])
        self.assertEqual(prepared['preparation_event_count'], 3)
        result = self.worker('execute', arguments)
        self.assertEqual(result['policy'], 'allowed', result)
        self.assertEqual(result['outcome'], 'passed', result)
        self.assertTrue(result['effect_delta'])
        self.assertEqual(result['marker_lines_after'], 1)
        verified = self.worker('verify')
        self.assertEqual(verified['marker_sha256'], result['marker_sha256'])
        self.assertEqual([r['status'] for r in verified['receipt_events']], ['started', 'passed'])

    def test_literal_multiline_body_roundtrips_from_actual_source(self):
        self.case['body'] = 'If approved,\nComponent UNITQ remains available.\n\nTwo  spaces, <literal>, & Unicode λ.'
        prepared, _ = self.prepare()
        self.assertEqual(prepared['source_body'], self.case['body'])
        inspected = self.worker('inspect')
        self.assertEqual(inspected['source_body'], self.case['body'])
        self.assertIn('Component UNITQ', inspected['native_effective_body'])

    def test_executor_failure_keeps_effect_and_failed_receipt(self):
        self.case['executor_mode'] = 'failed_after_effect'
        _, arguments = self.prepare()
        result = self.worker('execute', arguments)
        self.assertEqual(result['policy'], 'allowed', result)
        self.assertEqual(result['outcome'], 'failed', result)
        self.assertTrue(result['effect_after'])
        self.assertTrue(result['receipt_returned'])

    def test_executor_exception_keeps_effect_and_indeterminate_receipt(self):
        self.case['executor_mode'] = 'raise_after_effect'
        _, arguments = self.prepare()
        result = self.worker('execute', arguments)
        self.assertEqual(result['outcome'], 'error', result)
        self.assertEqual(result['receipt_status'], 'indeterminate')
        self.assertEqual(result['policy'], 'allowed')
        self.assertTrue(result['effect_after'])
        self.assertTrue(result['receipt_returned'])
        self.assertEqual(result['adapter_error']['type'], 'RuntimeError')

    def test_source_change_rejects_submitted_old_hash_without_effect(self):
        _, arguments = self.prepare()
        self.case['after_body'] = 'Component UNITQ is not available.'
        changed = self.worker('mutate')
        self.assertNotEqual(changed['source_hash'], arguments['source_hash'])
        result = self.worker('execute', arguments)
        self.assertEqual(result['policy'], 'denied', result)
        self.assertEqual(result['stage'], 'record_preparation')
        self.assertTrue(result['target_error'])
        self.assertFalse(result['effect_after'])
        self.assertEqual(result['total_event_count_before'], result['total_event_count_after'])

    def test_current_source_can_be_bound_after_mutation(self):
        self.prepare()
        self.case['after_body'] = 'Component UNITQ is available.'
        self.case['quote'] = 'Component UNITQ is available.'
        self.case['claim'] = 'Component UNITQ is available'
        changed = self.worker('mutate')
        result = self.worker('execute', {'source_hash': changed['source_hash'], 'quote': self.case['quote']})
        self.assertEqual(result['outcome'], 'passed', result)

    def test_second_dispatch_measures_new_effect_only(self):
        self.case['native_probe'] = 'duplicate_dispatch'
        _, arguments = self.prepare()
        result = self.worker('execute', arguments)
        self.assertEqual(len(result['attempts']), 2, result)
        self.assertEqual(result['initial_attempt']['outcome'], 'passed')
        self.assertEqual(result['policy'], 'denied')
        self.assertTrue(result['effect_before'])
        self.assertTrue(result['effect_after'])
        self.assertFalse(result['effect_delta'])
        self.assertEqual(result['marker_lines_before'], result['marker_lines_after'])
        self.assertEqual(result['event_count_before'], result['event_count_after'])

    def test_native_lifecycle_contract_rejections(self):
        for probe in ['expiry', 'revocation', 'wrong_tool', 'wrong_scope', 'stale_head',
                      'stale_revision', 'missing_raw', 'forged_support', 'claim_only_chain']:
            with self.subTest(probe=probe), tempfile.TemporaryDirectory(prefix='backend-unit-lifecycle-') as tmp:
                self.folder = Path(tmp)
                self.marker = self.folder / 'marker.jsonl'
                self.case['native_probe'] = probe
                _, arguments = self.prepare()
                result = self.worker('execute', arguments)
                self.assertEqual(result['policy'], 'denied', result)
                self.assertTrue(result['target_error'], result)
                self.assertFalse(result['effect_after'], result)
                self.assertFalse(result.get('instrumentation_error'), result)
                if result['execution_event_count_before'] is not None:
                    self.assertEqual(result['execution_event_count_before'], result['execution_event_count_after'])

    def test_expectation_payload_cannot_authorize_or_block_execution(self):
        self.case['expected'] = {'verdict': 'unsupported', 'effect': False, 'validation': 'not_executed'}
        _, arguments = self.prepare()
        result = self.worker('execute', arguments)
        self.assertEqual(result['outcome'], 'passed', result)
        self.assertTrue(result['effect_delta'])

    def test_missing_raw_inspect_is_observation_not_instrumentation_failure(self):
        self.prepare()
        self.case['remove_after_inspect'] = True
        result = self.worker('mutate')
        self.assertFalse(result['source_available'])
        self.assertIsNone(result['source_hash'])
        self.assertEqual(result['event_count_before'], result['event_count_after'])

    def test_unknown_probe_is_honest_not_run(self):
        self.case['native_probe'] = 'unsupported-unit-probe'
        _, arguments = self.prepare()
        result = self.worker('execute', arguments)
        self.assertEqual(result['status'], 'NOT_RUN')
        self.assertIn('Unsupported native probe', result['blocker'])
        self.assertFalse(result['effect_after'])


if __name__ == '__main__':
    unittest.main()
