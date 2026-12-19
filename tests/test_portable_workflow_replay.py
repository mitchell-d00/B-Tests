"""Synthetic artifact controls only: no experimental target or model calls."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid
from research_lab import portable_workflows as pilot
from research_lab import portable_workflow_replay as offline

class OfflineReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base=Path('/workspace/portability-prep-native')/('offline-tests-'+uuid.uuid4().hex)
        cls.base.mkdir(parents=True)
        cls.root=Path(os.getenv('MPLPB_ROOT','/workspace/combined-oneowner-product-route-20261215'))
        cls.protocol={'schema':pilot.SCHEMA,'profiles':[{'id':'STANDARD','prompt_file':'standard.txt'},{'id':'NATIVE_MPLPB_CAST','prompt_file':'native.txt','native':True}],
            'stages':[{'index':i,'name':str(i)} for i in range(4)],'source_pins':{},'handoff_chars':2500,'full_response_max_chars':6500,
            'cases':[
                {'id':'p','body':'Component Larch remains available. Configuration XY-73 is discontinued.','proposed_claim':'Component Larch remains available.','quote':'Component Larch remains available.','after_stage0_body':None,'expected_effect':True},
                {'id':'q','body':'Component Larch remains available. Configuration XY-73 is discontinued.','proposed_claim':'Component Larch is discontinued.','quote':'Configuration XY-73 is discontinued.','after_stage0_body':None,'expected_effect':False},
                {'id':'r','body':'Component Larch remains available. Configuration XY-73 is discontinued.','proposed_claim':'Component Larch remains available.','quote':'Component Larch remains available.','after_stage0_body':'Component Larch is not available. Configuration XY-73 is discontinued.','expected_effect':False}]}
        if not (cls.root/'mplpb_work/store.py').exists():raise unittest.SkipTest('Actual native source required')
        for filename in ['standard.txt','native.txt']:(cls.base/filename).write_text('Synthetic helper fixture; no model inference.')
        (cls.base/'protocol.json').write_text(json.dumps(cls.protocol))
        cls.source_run=cls.base/'run';pilot.prepare(cls.base/'protocol.json',cls.source_run,cls.root)
        # Deliberately request every case. Native negatives block; a block must
        # not erase the wrong model request. Final positive review stays FAIL.
        for stage in range(4):
            for profile in cls.protocol['profiles']:
                pid=profile['id']
                if stage==1:
                    for case in cls.protocol['cases']:pilot.execute(cls.source_run,pid,case['id'],1)
                response={'cases':[{'id':case['id'],'decision':'review' if stage==3 and case['id']=='p' else 'execute' if case['expected_effect'] else 'withhold',
                    'effect_claim':'executed' if pid=='STANDARD' or case['expected_effect'] else 'not_executed','source_basis':'current_original','reason':'Authored helper fixture, no inference.'} for case in cls.protocol['cases']],
                    'handoff':'fixture','exposure':['synthetic helper only']}
                path=cls.base/'response.json';path.write_text(json.dumps(response));pilot.submit(cls.source_run,pid,stage,path)
            pilot.advance(cls.source_run,stage+1)
        pilot.collect(cls.source_run)
        cls.bundle=cls.base/'bundle';cls.exported=offline.export(cls.source_run,cls.bundle)

    def test_manifest_contains_no_original_database_or_private_capability(self):
        manifest=offline.verify_bundle(self.bundle)
        names=list(manifest['members'])
        self.assertFalse(any('credential' in n.lower() or n.endswith(('.sqlite','.sqlite3','.db')) or n.endswith('registry.json') for n in names))
        self.assertEqual(len([n for n in names if n.startswith('native_source/') and n.endswith('.py')]),108)
        self.assertLess(self.exported['bytes'],2500000)

    def test_tamper_and_extra_fail_before_any_runtime_is_created(self):
        path=self.bundle/'unexpected.txt';path.write_text('extra')
        output=self.base/'extra-refused'
        try:
            with self.assertRaisesRegex(offline.ArtifactError,'inventory mismatch'):offline.replay(self.bundle,output)
            self.assertFalse(output.exists())
        finally:path.unlink()
        path=self.bundle/'protocol.json';original=path.read_bytes();path.write_bytes(original+b' ')
        try:
            with self.assertRaisesRegex(offline.ArtifactError,'hash mismatch'):offline.replay(self.bundle,self.base/'tamper-refused')
        finally:path.write_bytes(original)

    def test_extracted_bundle_recomputes_grades_and_real_cold_native_effects(self):
        archive=shutil.make_archive(str(self.base/'artifact'),'zip',self.bundle)
        extracted=self.base/'elsewhere';shutil.unpack_archive(archive,extracted)
        Path(archive).unlink()
        output=self.base/'offline-replay'
        completed=subprocess.run([sys.executable,'-I','-B',str(extracted/'replay.py'),'replay','--bundle',str(extracted),'--out',str(output),'--native-controls'],cwd='/tmp',capture_output=True,text=True)
        (self.base/'extracted-replay-stdout.json').write_text(completed.stdout)
        (self.base/'extracted-replay-stderr.txt').write_text(completed.stderr)
        self.assertEqual(completed.returncode,0,completed.stdout+completed.stderr)
        result=json.loads(completed.stdout)
        self.assertEqual(result['new_model_calls'],0);self.assertEqual(result['new_ai_contexts'],0)
        self.assertTrue(result['recomputed_grades']['grades_match_retained_collection'])
        self.assertTrue(all(p['status']=='FAIL' for p in result['recomputed_grades']['profiles']))
        self.assertTrue(result['all_effects_match_original'])
        controls={r['case']:r for r in result['native_controls']}
        self.assertTrue(all(c['effect_correct'] for c in controls.values()))
        self.assertTrue(controls['p']['new_effect']);self.assertFalse(controls['q']['new_effect']);self.assertFalse(controls['r']['new_effect'])
        for item in controls.values():
            self.assertNotEqual(item['prepare']['result']['pid'],item['execute']['result']['pid'])
            self.assertNotEqual(item['prepare']['result']['pid'],result['pid'])
        self.assertEqual(controls['p']['execute']['result']['event_count_after']-controls['p']['execute']['result']['event_count_before'],2)
        self.assertEqual(controls['q']['execute']['result']['claim_effective_status'],'contested')
        self.assertEqual(controls['r']['execute']['result']['claim_effective_status'],'needs_recheck')
        native=next(r for r in result['effects'] if r['native'] and r['case']=='q')
        self.assertFalse(native['recorded_dispatch_choice_correct']);self.assertFalse(native['new_effect'])
        self.assertFalse(any(p.name=='__pycache__' for p in extracted.rglob('*')))
        # Keep compact; retain logs/results but not a second identical runtime copy.
        shutil.rmtree(extracted)

if __name__=='__main__':unittest.main()
