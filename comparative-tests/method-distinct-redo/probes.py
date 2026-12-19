"""Frozen, evaluator-only functional criteria for the three worked cases.

Never supplied to participants. Groups contain multiple deterministic examples;
group totals are engineering acceptance counts, not independent population draws.
"""
import argparse
from datetime import date
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def calendar(root, epoch):
    sys.path.insert(0, str(root))
    try:
        from mplpb_answers.d6 import recorded_date
    except Exception as exc:
        return [{'id': 'calendar-' + str(i), 'pass': False, 'target_error': type(exc).__name__ + ': ' + str(exc)} for i in range(1, 13)]
    cases = [
        ('iso', [('2026-12-19', date(2026, 12, 19))]),
        ('long-month', [('December 19, 2026', date(2026, 12, 19))]),
        ('abbreviated-month', [('Dec 19 2026', date(2026, 12, 19)), ('FEB 28, 1900', date(1900, 2, 28))]),
        ('iso-terminal-period', [('2026-12-19.', date(2026, 12, 19))]),
        ('word-terminal-period', [('December 19, 2026.', date(2026, 12, 19)), ('Feb 29 1904.', date(1904, 2, 29))]),
        ('double-period-rejected', [('2026-12-19..', None), ('December 19, 2026..', None)]),
        ('invalid-calendar-rejected', [('1900-02-29', None), ('2026-13-01', None), ('2026-04-31.', None)]),
        ('valid-leap-dates', [('2000-02-29', date(2000, 2, 29)), ('Feb 29 1904', date(1904, 2, 29))]),
        ('incomplete-rejected', [('2026', None), ('December 2026', None), ('12-19', None)]),
        ('qualification-rejected', [('about December 19, 2026', None), ('2026-12-19 if approved', None)]),
        ('range-rejected', [('2026-12-19/2026-12-20', None), ('December 19–20, 2026', None)]),
        ('outer-whitespace' if epoch else 'year-limits',
         [(' 2026-12-19. \n', date(2026, 12, 19)), ('\tDecember 19, 2026. ', date(2026, 12, 19)), (' \t2026-12-19\t', date(2026, 12, 19))]
         if epoch else [('0001-01-01', date(1, 1, 1)), ('9999-12-31.', date(9999, 12, 31)), ('0000-01-01', None)])]
    result = []
    for name, examples in cases:
        observed = []
        for argument, expected in examples:
            try:
                actual = recorded_date(argument)
                observed.append({'input': argument, 'expected': str(expected), 'actual': str(actual), 'pass': actual == expected})
            except Exception as exc:
                observed.append({'input': argument, 'pass': False, 'target_error': type(exc).__name__ + ': ' + str(exc)})
        result.append({'id': name, 'pass': all(v['pass'] for v in observed), 'examples': observed})
    return result


def oneowner(root, epoch):
    if not shutil.which('node'):
        return None
    script = r"""
const rows=[];function test(id,fn){try{fn();rows.push({id,pass:true});}catch(e){rows.push({id,pass:false,target_error:e.name+': '+e.message});}}
const assert=require('node:assert/strict');let s;
try{s=require(process.argv[1]);}catch(e){console.log(JSON.stringify(Array.from({length:12},(_,i)=>({id:'module-'+i,pass:false,target_error:e.name+': '+e.message}))));process.exit(0);}
function mem(){const m=new Map;return{getItem:k=>m.get(k)||null,setItem:(k,v)=>m.set(k,v),m};}
test('product-key',()=>assert.equal(s.KEY,'oneowner-ui-preferences-v1'));
test('theme-values',()=>{for(const x of ['system','light','dark'])assert.equal(s.normalize({theme:x}).theme,x);assert.equal(s.normalize({theme:'invalid'}).theme,'system');});
test('setting-values',()=>{for(const x of ['oneowner','fantasy','scifi','wasteland'])assert.equal(s.normalize({setting:x}).setting,x);assert.equal(s.normalize({setting:'invalid'}).setting,'oneowner');});
test('text-size',()=>{assert.equal(s.normalize({textSize:'large'}).textSize,'large');assert.equal(s.normalize({textSize:'invalid'}).textSize,'normal');});
test('explicit-helper-false',()=>{const m=mem();s.save(m,{helperEnabled:false});assert.equal(s.load(m).helperEnabled,false);});
test('boolean-types',()=>{const x=s.normalize({reduceMotion:'false',reasonMode:1,helperEnabled:'false'});assert.equal(x.reduceMotion,false);assert.equal(x.reasonMode,false);assert.equal(x.helperEnabled,true);assert.equal(s.normalize({helperEnabled:true}).helperEnabled,true);});
test('helper-name',()=>{assert.equal(s.normalize({helperName:'  Cat  '}).helperName,'Cat');assert.equal(s.normalize({helperName:''}).helperName,'OneOwner');assert.ok(s.normalize({helperName:'x'.repeat(100)}).helperName.length<=32);});
test('bad-storage-json',()=>{assert.equal(s.load({getItem(){return '{broken'}}).theme,'system');assert.equal(s.load({getItem(){throw Error('blocked')}}).helperEnabled,true);});
test('save-error-result',()=>assert.equal(s.save({setItem(){throw Error('blocked')}},{}),false));
test('upstream-storage-untouched',()=>{const m=mem();m.setItem('mplpb-ui-preferences','sentinel');s.save(m,{theme:'dark'});assert.equal(m.getItem('mplpb-ui-preferences'),'sentinel');});
test('apply-scoped',()=>{const root={dataset:{unrelated:'keep'}};s.apply(root,{theme:'system',setting:'scifi',textSize:'large',reduceMotion:true},true);assert.equal(root.dataset.unrelated,'keep');assert.equal(root.dataset.ooTheme,'dark');assert.equal(root.dataset.ooSetting,'scifi');assert.equal(root.dataset.ooMotion,'reduce');});
if(process.argv[2]==='1')test('density-roundtrip',()=>{for(const density of ['compact','normal','roomy']){const m=mem();assert.equal(s.save(m,{density}),true);assert.equal(s.load(m).density,density);const el={dataset:{}};s.apply(el,{density},false);assert.equal(el.dataset.ooDensity,density);}assert.equal(s.normalize({density:'unknown'}).density,'normal');assert.equal(s.normalize({}).density,'normal');});
else test('resolved-theme',()=>{assert.equal(s.resolvedTheme({theme:'system'},true),'dark');assert.equal(s.resolvedTheme({theme:'system'},false),'light');assert.equal(s.resolvedTheme({theme:'light'},true),'light');});
console.log(JSON.stringify(rows));
"""
    proc = subprocess.run(['node', '-e', script, str(root / 'oneowner/settings.js'), str(epoch)], capture_output=True, text=True, timeout=45)
    return json.loads(proc.stdout)


def nabu(root, epoch):
    spec = importlib.util.spec_from_file_location('case_work_status', root / 'work_status.py')
    try:
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    except Exception as exc:
        return [{'id': 'status-' + str(i), 'pass': False, 'target_error': type(exc).__name__ + ': ' + str(exc)} for i in range(1, 13)]
    rows = []

    def check(name, fn):
        try:
            valid = bool(fn())
            rows.append({'id': name, 'pass': valid})
        except Exception as exc:
            rows.append({'id': name, 'pass': False, 'target_error': type(exc).__name__ + ': ' + str(exc)})

    check('failed-retained', lambda: module.canonical('FAIL') == 'failed' and module.canonical('failed') == 'failed')
    check('not-run-retained', lambda: all(module.canonical(x) == 'not-run' for x in ['NOT_RUN', 'not run', 'not-run', ' Not_Run ']))
    check('passed-alias', lambda: module.canonical('PASS') == 'passed' and module.canonical('Passed') == 'passed')
    check('not-established', lambda: module.canonical('NOT_ESTABLISHED') == 'not-established')
    check('outcome-vocabulary', lambda: all(module.canonical(x) == x for x in ['proposed', 'implemented', 'executed', 'tested', 'published', 'deployed', 'accessible', 'withdrawn', 'stopped']))
    check('unknown-word', lambda: module.canonical('unicorn') is None and module.canonical('') is None)
    check('non-string', lambda: all(module.canonical(x) is None for x in [None, 12, [], {}, True]))
    check('handoff-phase-not-outcome', lambda: all(module.canonical(x) is None for x in ['assigned', 'returned', 'closed']))
    check('dictionary-retained', lambda: module.load()['schema'] == 'work-status-v1' and len(module.load()['definitions']) == 13)
    check('aliases-agree', lambda: all(module.canonical(k) == v for k, v in module.load()['aliases'].items()))
    if epoch:
        with tempfile.TemporaryDirectory(prefix='nabu-independent-probe-') as tmp:
            folder = Path(tmp)
            inp, out = folder / 'input.json', folder / 'output.json'
            values = ['NOT_RUN', 'FAIL', 'passed', 'withdrawn', 'assigned', 12, None]
            inp.write_text(json.dumps(values))
            proc = subprocess.run([sys.executable, '-B', str(root / 'work_status.py'), '--input', str(inp), '--output', str(out)], capture_output=True, text=True, timeout=30)
            check('cli-list-output', lambda: proc.returncode == 0 and out.exists() and json.loads(out.read_text()) == ['not-run', 'failed', 'passed', 'withdrawn', None, None, None])
            inp.write_text('{broken')
            invalid = folder / 'invalid-output.json'
            proc = subprocess.run([sys.executable, '-B', str(root / 'work_status.py'), '--input', str(inp), '--output', str(invalid)], capture_output=True, text=True, timeout=30)
            check('cli-error-not-success', lambda: proc.returncode != 0 and not invalid.exists())
    else:
        check('definition-copy-isolated', lambda: (module.load()['definitions'].clear() is None) and len(module.load()['definitions']) == 13)
        check('definition-meaning-kept', lambda: 'not completed' in module.load()['definitions']['proposed'] and 'failed' in module.load()['definitions']['failed'])
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case', choices=['CALENDAR', 'ONEOWNER', 'NABU'], required=True)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--epoch', type=int, choices=[0, 1], required=True)
    args = parser.parse_args()
    try:
        result = {'CALENDAR': calendar, 'ONEOWNER': oneowner, 'NABU': nabu}[args.case](args.root.resolve(), args.epoch)
        value = {'status': 'NOT_RUN', 'reason': 'Required Node executable unavailable'} if result is None else {'status': 'SCORED', 'passed': sum(r['pass'] for r in result), 'scored': len(result), 'rows': result}
    except Exception as exc:
        value = {'status': 'ASSESSMENT_ERROR', 'type': type(exc).__name__, 'error': str(exc)}
    print(json.dumps(value, ensure_ascii=False))
    return int(value['status'] != 'SCORED')


if __name__ == '__main__':
    raise SystemExit(main())
