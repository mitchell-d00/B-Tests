"""Build a static, source-linked retrospective timeline; no old experiment is rerun."""
from pathlib import Path
import argparse, hashlib, html, json, re, subprocess

HERE = Path(__file__).resolve().parent
PIN = '252ccc5f636ea17b994d4c429dc9b89db44f712d'
REPO = 'https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages'
ARC = 'docs/research/arc-2024-2026/'
BTESTS_PIN = '508f369e857fcfb221db51eaf2a9c93472d58db9'

KINDS = {
 'post_created_at_utc':'platform_timestamp','visible_medium_date':'displayed_publication_date',
 'archive_upload_utc':'archive_upload','printed_manuscript_month':'author_manuscript_date',
 'repository_created_at_utc':'repository_created','first_located_git_committer_time':'git_metadata',
 'paper_evidence_cutoff':'study_cutoff','printed_paper_date':'author_manuscript_date',
 'printed_draft_date':'author_manuscript_date','merge_and_release_day':'reported_integration_day',
 'author_clarification_date':'author_statement',
}
KIND_LABELS = {
 'platform_timestamp':'Platform timestamp','displayed_publication_date':'Displayed publication date',
 'archive_upload':'Archive upload','author_manuscript_date':'Author/manuscript date',
 'repository_created':'Repository creation','git_metadata':'Git metadata','study_cutoff':'Study cutoff',
 'reported_integration_day':'Reported integration day','author_statement':'Author statement',
 'github_merge':'GitHub merge','documentation_review':'Documentation review','ci_run_created':'CI run creation',
}
STATUS = {
 'T01':'published','T02':'prototype','T03':'published','T04':'reported','T06':'reported','T07':'reported',
 'T08':'published','T09':'specification','T10':'specification','T11':'reported','T12':'specification',
 'T13':'retrospective','T14':'partial','T15':'prototype','T16':'specification','T17':'published',
 'T18':'reported','T19':'reported','T20':'reported','T21':'reported','T22':'partial','T23':'partial',
 'T24':'implemented','T25':'implemented','T26':'prototype','T27':'published','T28':'tested',
 'T29':'published','T30':'published','T31':'failed','T32':'implemented','T34':'author_statement',
}
STATUS_LABELS = {'published':'Published record','prototype':'Prototype/scaffold','reported':'Reported result',
 'specification':'Specification','retrospective':'Retrospective','partial':'Partial / open checks',
 'implemented':'Implementation','tested':'Retained tested controls','failed':'Failed / incomplete task',
 'not_run':'Not run','author_statement':'Author statement','proposed':'Proposed','withdrawn':'Withdrawn'}

def digest(data): return hashlib.sha256(data).hexdigest()
def blob(path, pin=PIN): return f'{REPO}/blob/{pin}/{path}'
def text_date(value):
 if 'T' in value: return value.replace('T',' ').replace('Z',' UTC')
 return value

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--source',type=Path,help='Optional Combined checkout; otherwise use bundled pinned inputs')
 args=parser.parse_args()
 source=args.source.resolve() if args.source else None; inputs=[]
 frozen=json.loads((HERE/'frozen-inputs/manifest.json').read_text()) if source is None else None
 if frozen is not None and frozen['source_snapshot']!=PIN: raise ValueError('Frozen source pin mismatch')
 def read(path):
  if source is not None:
   data=subprocess.run(['git','-C',str(source),'show',f'{PIN}:{path}'],check=True,capture_output=True).stdout
  else:
   data=(HERE/'frozen-inputs'/path).read_bytes()
   if digest(data)!=frozen['files'][path]: raise ValueError('Frozen input hash mismatch: '+path)
  inputs.append({'path':path,'source_pin':PIN,'source_url':blob(path),'sha256':digest(data),'bytes':len(data)})
  return data.decode('utf-8')
 old=json.loads(read(ARC+'timeline.json')); sources=json.loads(read(ARC+'sources.json'))
 read(ARC+'DATES_AND_LIMITS.md'); oneowner=read('docs/ONEOWNER.md')
 by_id={s['id']:s for s in sources}; entries=[]
 for i,event in enumerate(old):
  selected=[by_id[sid] for sid in event['source_ids']]; primary=selected[0]
  urls=[]
  for s in selected:
   url=s['url'] if s['url'].startswith('https://') else blob(ARC+s['url'])
   urls.append({'id':s['id'],'title':s['title'],'url':url,'inventory_url':blob(ARC+'SOURCES.md')+'#'+s['id'].lower(),
    'original_pin':s.get('commit'),'source_kind':s['kind'],'source_observed_on':s['observed_on'],
    'source_dates':s.get('dates',[]),'summary':s['summary']})
  status=STATUS[event['id']]; facets=[status]
  limitations=['This is a retrospective source-index entry, not a new execution or an independent replication.']
  kind=KINDS[event['date_role']]
  if kind=='repository_created': limitations.append('Repository creation does not date every file, idea, feature or test in its present tree.')
  if kind in ['author_manuscript_date','author_statement']: limitations.append('This date is supplied by the document or author; it is separate from a verified first-publication timestamp.')
  if kind=='git_metadata': limitations.append('Git times are recorded metadata, not independent proof of authorship, first exposure or execution.')
  if kind in ['archive_upload','displayed_publication_date']: limitations.append('Publication/hosting metadata records an appearance; it does not validate the claims inside the work.')
  if event['id']=='T01': limitations.append('The retained forum metadata supports a public October 2024 named-file/index discussion; it does not date the later native ledger to 2024.')
  if event['id']=='T22':
   facets.append('not_run'); limitations.append('Five author-run Google observations support weak identity/surface recovery; framework-mechanics and longitudinal checks remained unrun. One terminology drift was unresolved, and the signed-in observation had a weaker evidence class.')
  if event['id']=='T23':
   facets.append('not_run'); limitations.append('Reported multi-apparatus reconstruction and partial longitudinal synthesis keep their source scope. This index does not turn open tests into passes.')
  if event['id']=='T31':
   facets.append('not_run'); limitations.append('The retained continuation recovered sources but did not run the requested audit or produce its required deliverable. Its absence remains visible.')
  entries.append({'id':'arc-'+event['id'],'date':event['date'],'date_precision':event['precision'],'date_kind':kind,
   'date_role':event['date_role'],'status':status,'statuses':facets,'title':event['title'],'summary':event['meaning'],
   'topics':topics(event),'source_url':urls[0]['url'],'source_pin':PIN,
   'source_locator':ARC+f'timeline.json#/{i}','sources':urls,'limitations':limitations})
 remote=json.loads((HERE/'remote-records.json').read_text())
 records={r['id']:r for r in remote['records']}
 native=records['native34_merge']; mit=records['mit_grant_merge']; lab=records['emergence_ci']
 entries.extend([
  {'id':'recent-native34','date':native['merged_at'],'date_precision':'second','date_kind':'github_merge','date_role':'merged_at_utc',
   'status':'implemented','statuses':['implemented','tested'],'title':'Native34 acceptance set integrated',
   'summary':'PR #287 integrated the standalone native acceptance set, compatibility repairs and links to the original test families. Later qualification reports retain their own exact runtime pins and 34/34 results.',
   'topics':['native code','constraints','testing','portability'],'source_url':native['html_url'],'source_pin':native['merge_commit_sha'],
   'source_locator':'GitHub pull request 287: merged_at and merge_commit_sha',
   'sources':[{'id':'PR287','title':native['title'],'url':native['html_url'],'inventory_url':f'https://github.com/mitchell-d00/B-Tests/blob/38647a7b5315effa1349457dfbd198bcc44f6807/research/MPLPB_NABU_NATIVE_34.md'}],
   'limitations':['The date records integration of the set. The later runtime qualification is separately pinned; merge time is not substituted for test execution time. Native contracts do not close the original human, device or independent-judge studies.']},
  {'id':'recent-mit','date':mit['merged_at'],'date_precision':'second','date_kind':'github_merge','date_role':'merged_at_utc',
   'status':'published','statuses':['published'],'title':'MIT grant published with prior-license history retained',
   'summary':'PR #297 published the original-project MIT grant while preserving license history and third-party terms.',
   'topics':['delivery','licensing','portability'],'source_url':mit['html_url'],'source_pin':mit['merge_commit_sha'],
   'source_locator':'GitHub pull request 297: merged_at and merge_commit_sha','sources':[{'id':'PR297','title':mit['title'],'url':mit['html_url'],'inventory_url':blob('LICENSE_SCOPE.md',mit['merge_commit_sha'])}],
   'limitations':['This is a licensing/publication milestone. It does not change the measured behavior or qualification of every module.']},
  {'id':'recent-oneowner','date':re.search(r'Last reviewed: (\d{4}-\d{2}-\d{2})',oneowner).group(1),'date_precision':'day','date_kind':'documentation_review','date_role':'declared_document_review_date',
   'status':'published','statuses':['published'],'title':'OneOwner everyday-product guide reviewed',
   'summary':'The guide presents OneOwner as the everyday workspace and distinguishes direct UI use, usual-AI guidance, page-local API access, source collections and working notes.',
   'topics':['everyday use','interfaces','cast','portability'],'source_url':blob('docs/ONEOWNER.md'),'source_pin':PIN,
   'source_locator':'docs/ONEOWNER.md: Last reviewed line and product/API/storage sections','sources':[{'id':'ONEOWNER','title':'OneOwner — the everyday product','url':blob('docs/ONEOWNER.md'),'inventory_url':blob('docs/ONEOWNER.md')}],
   'limitations':['This is the guide\'s declared review date, not a deployment timestamp. The guide distinguishes an existing live product from its separately qualified refresh candidate. Browser data is origin/profile-local; ordinary hosted chat gains no private collection access from a URL alone.']},
  {'id':'recent-emergence','date':lab['created_at'],'date_precision':'second','date_kind':'ci_run_created','date_role':'github_workflow_created_at_utc',
   'status':'tested','statuses':['tested'],'title':'Emergence Lab usability and purr follow-up passed CI',
   'summary':'Browser lab checks succeeded for the pinned v1.7.1 follow-up. This is another project applying the working method, rather than a new native MPLPB engine feature.',
   'topics':['method application','touch interfaces','testing','portability'],'source_url':lab['html_url'],'source_pin':lab['head_sha'],
   'source_locator':'GitHub workflow run 50404801878: created_at, head_sha and conclusion',
   'sources':[{'id':'ELAB-CI','title':'Emergence Lab Browser lab checks','url':lab['html_url'],'inventory_url':'https://github.com/mitchell-d00/emergence-lab/blob/'+lab['head_sha']+'/docs/qualification-v1.7.1/README.md'}],
   'limitations':['The date is workflow creation time; its final retained conclusion is success. Browser/software checks are distinct from physical iPad/Safari and subjective listening. This entry does not claim that Emergence Lab executes the MPLPB native ledger.']}
 ])
 entries.sort(key=lambda e:(e['date'],e['id']))
 output={'schema':'mplpb-public-timeline-v1','indexed_on':'2026-12-19','title':'From local prompts to public MPLPB, constraints and code · 2024–2026',
  'scope':'Selected retrospective source index; the public prompt framework continues alongside executable implementations. The new matched pilot is a separate prospective record.',
  'coverage':{'first_date':entries[0]['date'],'last_date':entries[-1]['date'],'entries':len(entries),'years':[2024,2025,2026]},
  'base_source_pin':PIN,'btests_base_pin':BTESTS_PIN,'date_kind_labels':KIND_LABELS,'status_labels':STATUS_LABELS,'entries':entries,
  'date_discrepancies':[{'record':'Mirror Immunity','distinction':'Scholar displays 2024; the located Medium and archive appearances are November 5, 2025. The timeline uses the located archive timestamp, retaining the bibliographic year separately in its source.'},
   {'record':'Critical Self View','distinction':'Archive history lists May 20, 2026; later protocol prose says June. Full archived TXT was unavailable, so the version/content and month discrepancy remain unresolved.'},
   {'record':'PHA/pruning','distinction':'Printed April 2026 manuscript month and July archive appearances are different dated events.'}],
  'limits':['Search works within this index. Static HTML and source links make it crawlable; external search-engine inclusion and ranking are outside this index\'s control.',
   'No original model, physics, judge, blind or held study is rerun or regraded by generating this index.','The index is selected evidence, not a day-by-day work log or an earliest-worldwide-priority claim.']}
 (HERE/'timeline.json').write_text(json.dumps(output,indent=2,ensure_ascii=False)+'\n')
 cards='\n'.join(card(e) for e in entries)
 template=(HERE/'index.template.html').read_text()
 template=template.replace('<!--ENTRIES-->',cards).replace('<!--COUNT-->',str(len(entries)))
 data=json.dumps({'@context':'https://schema.org','@type':'CollectionPage','name':output['title'],'description':output['scope'],
  'hasPart':[{'@type':'CreativeWork','name':e['title'],'url':e['source_url'],'description':e['summary']} for e in entries]},ensure_ascii=False).replace('</','<\\/')
 template=template.replace('<!--STRUCTURED_DATA-->',data)
 template=template.replace('<!--YEAR_OPTIONS-->',''.join(f'<option value="{y}">{y}</option>' for y in output['coverage']['years']))
 template=template.replace('<!--KIND_OPTIONS-->',''.join(f'<option value="{k}">{html.escape(KIND_LABELS[k])}</option>' for k in sorted({e['date_kind'] for e in entries},key=lambda k:KIND_LABELS[k])))
 template=template.replace('<!--STATUS_OPTIONS-->',''.join(f'<option value="{k}">{html.escape(STATUS_LABELS[k])}</option>' for k in sorted({s for e in entries for s in e['statuses']},key=lambda k:STATUS_LABELS[k])))
 template=template.replace('<!--TOPIC_OPTIONS-->',''.join(f'<option>{html.escape(t)}</option>' for t in sorted({t for e in entries for t in e['topics']})))
 (HERE/'index.html').write_text(template)
 manifest={'schema':'timeline-source-manifest-v1','built_on':'2026-12-19','generator':'build.py','source_snapshot':PIN,'inputs':inputs,
  'remote_metadata_file':{'path':'remote-records.json','sha256':digest((HERE/'remote-records.json').read_bytes())},
  'outputs':{f:digest((HERE/f).read_bytes()) for f in ['index.html','timeline.json','timeline.js','style.css']}}
 (HERE/'source-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
 print(json.dumps({'entries':len(entries),'years':output['coverage']['years'],'old_source_events':len(old),'new_sourced_milestones':len(entries)-len(old)},indent=2))

def topics(event):
 title=event['title'].lower(); result=[]
 if event['id']=='T01': result.append('local prompts')
 if event['id'] in ['T03','T08','T17']: result.append('global prompt framework')
 if event['id'] in ['T22','T23']: result.append('public reconstruction')
 for pattern,topic in [('public|index|mplpb-test','public framework'),('constraint|prun|collider|dre:','constraints'),('native|runtime|local mirror|readiness|code','native code'),('al, betty|workflow|continuation','cast'),('test|empirical|experiment|controls','testing')]:
  if re.search(pattern,title):result.append(topic)
 if not result:result=['research history']
 if any(x in title for x in ['platform','mirror','portable','mplpb','continuation']):result.append('portability')
 return result

def card(e):
 esc=html.escape
 search=' '.join([('failure missing deliverable' if e['status']=='failed' else ''),e['id'],e['date'],e['title'],e['summary'],e['date_role'],KIND_LABELS[e['date_kind']],*e['topics'],*e['statuses'],*[s['title'] for s in e['sources']],*e['limitations']])
 links=' '.join(f'<a href="{esc(s["url"],quote=True)}">{esc(s["id"])} · original / record</a> <a href="{esc(s["inventory_url"],quote=True)}">source details</a>' for s in e['sources'])
 flags=''.join(f'<span class="badge status-{esc(s)}">{esc(STATUS_LABELS[s])}</span>' for s in e['statuses'])
 limits=''.join('<li>'+esc(x)+'</li>' for x in e['limitations'])
 return f'''<article id="{esc(e['id'])}" class="entry" data-year="{e['date'][:4]}" data-kind="{e['date_kind']}" data-status="{' '.join(e['statuses'])}" data-topics="{esc('|'.join(e['topics']),quote=True)}" data-search="{esc(search,quote=True)}">
+<div class="entry-top"><p class="entry-date"><time datetime="{esc(e['date'],quote=True)}">{esc(text_date(e['date']))}</time><span>{esc(KIND_LABELS[e['date_kind']])} · {esc(e['date_precision'])} precision</span></p><a class="anchor" href="#{esc(e['id'])}" aria-label="Link to {esc(e['title'],quote=True)}">#</a></div>
+<h2>{esc(e['title'])}</h2><p>{esc(e['summary'])}</p><p class="badges">{flags}</p><p class="topics">{' · '.join(esc(x) for x in e['topics'])}</p>
+<div class="source-links">{links}</div><details><summary>Evidence, date role and limits</summary><p><strong>Date role:</strong> <code>{esc(e['date_role'])}</code>. <strong>Source snapshot:</strong> <code>{esc(e['source_pin'])}</code>.</p><p><strong>Locator:</strong> <code>{esc(e['source_locator'])}</code>.</p><ul>{limits}</ul></details></article>'''.replace('\n+','\n')

if __name__=='__main__':main()
