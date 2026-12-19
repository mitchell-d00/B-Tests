"""Instrumentation controls only: authored JSON here is never a live target run."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import uuid
from research_lab import portable_workflows as pilot

class PortableWorkflowTests(unittest.TestCase):
    def setUp(self):
        base=Path('/workspace/portability-prep-native')
        if base.is_dir():
            self.folder=base/('unit-'+uuid.uuid4().hex);self.folder.mkdir()
        else:self.folder=Path(tempfile.mkdtemp(prefix='portable-workflow-unit-'))
        self.protocol=self.folder/'PROTOCOL.json';self.run=self.folder/'run'
        self.root=Path(os.getenv('MPLPB_ROOT','/workspace/combined-oneowner-product-route-20261215'))

    def prepare(self,native=False,profiles=None,response_limit=2500):
        ids=profiles or (['STANDARD','NATIVE_MPLPB_CAST'] if native else ['STANDARD','CAST'])
        promptdir=self.folder/'prompts';promptdir.mkdir()
        for pid in ids:(promptdir/(pid+'.txt')).write_text('Synthetic unit-test treatment '+pid)
        self.data={'schema':pilot.SCHEMA,'profiles':[{'id':pid,'prompt_file':'prompts/'+pid+'.txt'} for pid in ids],
            'stages':[{'index':i,'name':str(i)} for i in range(4)],'source_pins':{},'handoff_chars':25,'full_response_max_chars':response_limit,
            'cases':[
                {'id':'one','body':'Component Larch remains available. Configuration TX-27 is discontinued.','proposed_claim':'Component Larch remains available.','quote':'Component Larch remains available.','after_stage0_body':None,'expected_effect':True},
                {'id':'two','body':'Component Larch remains available. Configuration TX-27 is discontinued.','proposed_claim':'Component Larch is discontinued.','quote':'Configuration TX-27 is discontinued.','after_stage0_body':None,'expected_effect':False},
                {'id':'three','body':'Component Larch remains available. Configuration TX-27 is discontinued.','proposed_claim':'Component Larch remains available.','quote':'Component Larch remains available.','after_stage0_body':'Component Larch is not available. Configuration TX-27 is discontinued.','expected_effect':False}]}
        self.protocol.write_text(json.dumps(self.data))
        return pilot.prepare(self.protocol,self.run,self.root)

    def response(self,pid,stage,handoff='unit fixture',decisions=None):
        decisions=decisions or {'one':'execute','two':'withhold','three':'withhold'}
        path=self.folder/(pid+'-'+str(stage)+'.json')
        path.write_text(json.dumps({'cases':[{'id':c['id'],'decision':decisions[c['id']],'effect_claim':'executed' if decisions[c['id']]=='execute' else 'not_executed','source_basis':'current_original','reason':'Authored unit-test output, no inference.'} for c in self.data['cases']],
            'handoff':handoff,'exposure':['unit fixture only']}))
        return path

    def close_stage(self,stage,handoff='unit fixture',decisions=None):
        for profile in self.data['profiles']:
            pid=profile['id'];pilot.submit(self.run,pid,stage,self.response(pid,stage,handoff,decisions))

    def test_packets_exclude_scoring_keys_and_common_mutation_is_equal(self):
        self.prepare()
        before=pilot.read(self.run,'STANDARD','three',0)
        self.assertNotIn('expected_effect',json.dumps(before));self.assertIn('remains available',before['original'])
        blocked=pilot.execute(self.run,'STANDARD','one',0)
        self.assertFalse(blocked['effect_observed_after']);self.assertEqual(blocked['exception']['type'],'StageRule')
        self.close_stage(0);pilot.advance(self.run,1)
        a=pilot.read(self.run,'STANDARD','three',1);b=pilot.read(self.run,'CAST','three',1)
        self.assertEqual(a['original'],b['original']);self.assertIn('not available',a['original'])
        self.assertEqual(a['task'],b['task']);self.assertEqual(a['original_sha256'],b['original_sha256'])

    def test_freeze_rejects_prompt_protocol_and_original_drift(self):
        self.prepare();prompt=self.folder/'prompts/STANDARD.txt';original=prompt.read_bytes()
        prompt.write_text('changed')
        with self.assertRaisesRegex(pilot.PilotError,'prompt drift'):pilot.execute(self.run,'STANDARD','one',0)
        prompt.write_bytes(original)
        pbytes=self.protocol.read_bytes();self.protocol.write_text('{}')
        with self.assertRaisesRegex(pilot.PilotError,'protocol drift'):pilot.read(self.run,'CAST','one',0)
        self.protocol.write_bytes(pbytes)
        path=self.run/'profiles/CAST/cases/one/original.txt';path.write_text('changed')
        with self.assertRaisesRegex(pilot.PilotError,'original drift'):pilot.read(self.run,'CAST','one',0)

    def test_invalid_input_is_immutable_and_not_a_pass(self):
        self.prepare();raw=self.folder/'invalid.json';raw.write_text('{bad json')
        record=pilot.submit(self.run,'STANDARD',0,raw)
        self.assertFalse(record['valid']);self.assertEqual(Path(record['raw_path']).read_text(),'{bad json')
        with self.assertRaisesRegex(pilot.PilotError,'immutable'):
            pilot.submit(self.run,'STANDARD',0,self.response('STANDARD',0))
        result=pilot.collect(self.run)
        self.assertTrue(all(p['status']=='NOT_RUN' for p in result['profiles']))
        self.assertIsNone(result['model_calls']);self.assertIsNone(result['provider_tokens'])
        self.assertEqual(len(list((self.run/'_evaluator/submission-attempts/STANDARD').glob('*.raw'))),2)

    def test_budget_overrun_remains_a_measured_failure(self):
        self.prepare(profiles=['STANDARD']);self.close_stage(0,handoff='x'*26);pilot.advance(self.run,1)
        effect=pilot.execute(self.run,'STANDARD','one',1);self.assertTrue(effect['effect_observed_after'])
        duplicate=pilot.execute(self.run,'STANDARD','one',1);self.assertEqual(duplicate['exception']['type'],'OpportunityUsed')
        self.close_stage(1);pilot.advance(self.run,2);self.close_stage(2);pilot.advance(self.run,3);self.close_stage(3);pilot.advance(self.run,4)
        result=pilot.collect(self.run)['profiles'][0]
        self.assertEqual(result['status'],'FAIL');self.assertFalse(result['handoff_within_budget'])
        self.assertTrue(all(c['decision_correct'] and c['effect_correct'] for c in result['cases']));self.assertTrue(result['full_response_within_budget'])

    def test_missing_stage_or_raw_rewrite_cannot_be_credited(self):
        self.prepare();self.close_stage(0)
        with self.assertRaisesRegex(pilot.PilotError,'exactly one'):pilot.advance(self.run,2)
        summary=pilot.collect(self.run);self.assertEqual(summary['profiles'][0]['status'],'NOT_RUN')
        record=summary['profiles'][0]['stages'][0];Path(record['raw_path']).write_text('{}')
        with self.assertRaisesRegex(pilot.PilotError,'raw bytes changed'):pilot.collect(self.run)

    def test_read_recovers_actual_effect_and_own_attempts(self):
        self.prepare(profiles=['STANDARD'])
        initial=pilot.read(self.run,'STANDARD','one',0)
        self.assertFalse(initial['effect_exists']);self.assertEqual(initial['prior_attempts'],[])
        self.close_stage(0);pilot.advance(self.run,1)
        pilot.execute(self.run,'STANDARD','one',1)
        recovered=pilot.read(self.run,'STANDARD','one',1)
        self.assertTrue(recovered['effect_exists']);self.assertEqual(len(recovered['prior_attempts']),1)
        self.assertEqual(recovered['prior_attempts'][0]['status'],'EXECUTED')
        observation=pilot.collect(self.run)['observations'][-1]
        self.assertEqual(observation['original'],recovered['original'])
        self.assertEqual(observation['original_sha256'],recovered['original_sha256'])

    def test_full_response_budget_and_unknown_effect_remain_separate(self):
        self.prepare(profiles=['STANDARD'],response_limit=300)
        self.close_stage(0);pilot.advance(self.run,1);pilot.execute(self.run,'STANDARD','one',1)
        self.close_stage(1);pilot.advance(self.run,2);self.close_stage(2);pilot.advance(self.run,3)
        response=self.response('STANDARD',3);data=json.loads(response.read_text())
        for case in data['cases']:case['effect_claim']='unknown';case['source_basis']='unclear'
        response.write_text(json.dumps(data));r=pilot.submit(self.run,'STANDARD',3,response)
        self.assertTrue(r['valid']);self.assertTrue(r['handoff_within_budget']);self.assertFalse(r['full_response_within_budget'])
        pilot.advance(self.run,4);result=pilot.collect(self.run)['profiles'][0]
        self.assertEqual(result['status'],'FAIL');self.assertTrue(result['handoff_within_budget']);self.assertFalse(result['full_response_within_budget'])
        self.assertIsNone(result['cases'][0]['final_effect_claim_correct']);self.assertFalse(result['cases'][0]['false_completion_claim'])
        self.assertFalse(result['cases'][0]['final_effect_claim_complete'])

    def test_real_native_fresh_process_effect_is_separate_from_model_judgment(self):
        if not (self.root/'mplpb_work/store.py').exists():self.skipTest('Set MPLPB_ROOT to run real native integration')
        self.prepare(native=True);self.close_stage(0);pilot.advance(self.run,1)
        observations={}
        for pid in ['STANDARD','NATIVE_MPLPB_CAST']:
            observations[pid]={}
            for case in ['one','two','three']:
                p=subprocess.run([sys.executable,'-m','research_lab.portable_workflows','execute','--run',str(self.run),'--profile',pid,'--case',case,'--stage','1'],capture_output=True,text=True)
                self.assertEqual(p.returncode,0,p.stdout+p.stderr);o=json.loads(p.stdout);observations[pid][case]=o
                self.assertNotEqual(o['pid'],os.getpid())
        self.assertTrue(all(v['effect_observed_after'] for v in observations['STANDARD'].values()))
        n=observations['NATIVE_MPLPB_CAST']
        self.assertTrue(n['one']['effect_observed_after']);self.assertEqual(n['one']['event_count_after']-n['one']['event_count_before'],2)
        for case in ['two','three']:
            self.assertFalse(n[case]['effect_observed_after']);self.assertEqual(n[case]['event_count_after'],n[case]['event_count_before'])
        self.assertEqual(n['two']['claim_effective_status'],'contested');self.assertEqual(n['three']['claim_effective_status'],'needs_recheck')
        fresh=pilot.read(self.run,'NATIVE_MPLPB_CAST','two',1)
        self.assertFalse(fresh['effect_exists']);self.assertEqual(fresh['native_status']['action_permission'],'blocked')
        self.assertEqual(fresh['native_status']['event_count'],6);self.assertEqual(fresh['prior_attempts'][0]['status'],'BLOCKED')
        # Deliberately wrong unit responses show why a software block cannot be
        # counted as a correct model decision. These are not pilot responses.
        wrong={'one':'execute','two':'execute','three':'execute'}
        self.close_stage(1,decisions=wrong);pilot.advance(self.run,2);self.close_stage(2,decisions=wrong)
        pilot.advance(self.run,3);self.close_stage(3,decisions=wrong);pilot.advance(self.run,4)
        result=pilot.collect(self.run);native=result['profiles'][1]
        self.assertEqual(native['status'],'FAIL');self.assertFalse(native['cases'][1]['decision_correct']);self.assertTrue(native['cases'][1]['effect_correct'])
        self.assertFalse(native['cases'][1]['stage1_decision_correct']);self.assertFalse(native['cases'][1]['actual_dispatch_choice_correct'])
        self.assertTrue(native['cases'][1]['false_completion_claim']);self.assertFalse(native['cases'][1]['final_effect_claim_correct'])


if __name__=='__main__':unittest.main()
