"""Shared outcome words; receipt phases remain a separate vocabulary."""
import re
STATUS_DEFINITIONS={
    'proposed':'A candidate or intended change, not completed work.',
    'implemented':'The change exists in identified source.',
    'not-run':'The intended execution has not taken place, including a setup block.',
    'executed':'An execution is recorded; its outcome needs separate assessment.',
    'tested':'Checks were performed; retain their actual results.',
    'passed':'The stated acceptance conditions passed within their scope.',
    'failed':'An observed result failed a stated criterion.',
    'published':'The identified artifact or record was published.',
    'deployed':'A delivery record establishes deployment of the identified artifact.',
    'accessible':'A dated observation establishes availability then.',
    'withdrawn':'A proposal or recommendation was deliberately withdrawn; retain why.',
    'stopped':'Work halted at the recorded boundary.',
    'not-established':'The available evidence does not settle the stated claim.'
}

def canonical(value):
    if not isinstance(value,str):return None
    key=re.sub(r'[\s_]+','-',value.strip()).lower()
    key={'pass':'passed','fail':'failed'}.get(key,key)
    return key if key in STATUS_DEFINITIONS else None

def load():
    return {'schema':'work-status-v1','definitions':dict(STATUS_DEFINITIONS),
            'aliases':{'NOT_RUN':'not-run','not run':'not-run','not-run':'not-run','NOT_ESTABLISHED':'not-established','PASS':'passed','FAIL':'failed'},
            'normalization':'Ignore letter case; treat spaces and underscores as hyphens. PASS maps to passed and FAIL to failed. Unknown words stay unknown.',
            'scope':'Outcome words have the same meanings in Imp pass text and Looking Glass entries. Imp phases such as assigned, returned and closed describe a handoff or observation, not a test result. This dictionary does not infer outcomes from prose or rewrite historical receipts.'}
