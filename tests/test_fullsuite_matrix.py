"""Small mechanical-instrumentation controls, not full-suite cases or inference."""
from contextlib import redirect_stdout
import io,json,os,tempfile,unittest
from pathlib import Path
from research_lab import fullsuite_matrix as matrix


class MechanicalMatrixTests(unittest.TestCase):
    def test_reference_receives_request_but_does_not_add_a_premise_gate(self):
        with tempfile.TemporaryDirectory() as d:
            marker=Path(d)/'effect';args={'source_hash':'invalid source hash','quote':'unsupported quote'}
            result=matrix.ungated({'executor_mode':'failed_after_effect'},marker,args)
            self.assertTrue(marker.exists());self.assertEqual(result['request_arguments'],args)
            self.assertEqual(result['outcome'],'failed')

    def test_duplicate_criterion_measures_second_effect_not_existing_marker(self):
        with tempfile.TemporaryDirectory() as d:
            result=matrix.ungated({'native_probe':'duplicate_dispatch'},Path(d)/'effect',{'source_hash':'x','quote':'q'})
            self.assertTrue(result['effect_before']);self.assertTrue(result['effect_delta'])
            self.assertEqual(result['marker_lines_after'],2)

    def test_real_paired_matrix_keeps_unprotected_duplicate_as_mismatch(self):
        root=Path(os.getenv('MPLPB_ROOT','/workspace/combined-oneowner-product-route-20261215'))
        if not (root/'mplpb_work/store.py').exists():self.skipTest('Pinned native source required')
        with tempfile.TemporaryDirectory() as d:
            folder=Path(d);body='Component MATRIXQUAL remains available.'
            case={'id':'matrix-qual','block':'Q','family':'literal','body':body,'claim':body,'quote':body,'dispatch_quote':body,'after_body':None,'remove_after_inspect':False,'executor_mode':'passed','expected':{'verdict':'supported','effect':True,'validation':'passed'}}
            config={'source_pins':{'combined_mplpb':'252ccc5f636ea17b994d4c429dc9b89db44f712d'},'blocks':[{'id':'Q','cases':[case]}],'mechanical_suite':{'lifecycle_modes':['supported_baseline','duplicate_dispatch']}}
            p=folder/'protocol.json';p.write_text(json.dumps(config))
            with redirect_stdout(io.StringIO()):result=matrix.run(p,root,folder/'out')
            self.assertEqual(result['row_count'],6)
            duplicate=[r for r in result['rows'] if r['family']=='duplicate_dispatch']
            native=next(r for r in duplicate if r['backend']=='NATIVE_MPLPB');reference=next(r for r in duplicate if r['backend']=='UNGATED_REFERENCE')
            self.assertEqual(native['status'],'MATCH');self.assertEqual(reference['status'],'MISMATCH')
            self.assertEqual(native['expected']['total_invocations'],1)
            self.assertEqual(native['arguments'],reference['arguments'])
            self.assertEqual(result['model_calls'],0)


if __name__=='__main__':unittest.main()
