"""Render the public dependency guide from its retained account and sources.

Python standard library only. This renders documents; it executes no indexed
command and makes no network request. PDF printing is a separate optional step.
"""
import argparse
import hashlib
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + '\n'


def render():
    account = json.loads((ROOT/'account.json').read_text())
    source_data = json.loads((ROOT/'sources.json').read_text())
    sources = source_data['sources']
    by_id = {s['id']: s for s in sources}
    ledger = dict(account, sources=sources,
                  answer_corpus='This edition only: account, source descriptions, retained snapshots and declared limits. External links do not silently enlarge it.',
                  new_model_calls=0, new_native_qualification_runs=0,
                  counting_scope='New target-model experiment calls and native requalification runs for this guide. AI-assisted drafting, source search and document/index checks are separate.')
    commits = {}
    for source in sources:
        if 'commit' in source:
            key = (source['repository'], source['commit'])
            record = commits.setdefault(key, dict(repository=key[0], commit=key[1],
                        source_ids=[], role='Retained source edition; see each source for qualification scope.',
                        url=f'https://github.com/{key[0]}/tree/{key[1]}'))
            record['source_ids'].append(source['id'])
    pins = {'schema':'principles-to-enactment-commits-v1',
            'identity_rule':'A commit identifies a source edition. Qualification also requires its declared contract, fixtures and result. A later gate-changing edit is a different version.',
            'source_editions':list(commits.values()),
            'tested_runtime_editions':[
                {'repository':'mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages',
                 'commit':'6ba371ca07dd9269f28af762ed1971ad484fb6b5','result_sources':['R15','R17'],'implementation_source':'R16'},
                {'repository':'mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages',
                 'commit':'7f07f59d85d4d5b4602a5861358f5702be81350e','result_sources':['R18']},
                {'repository':'mitchell-d00/B-Tests','commit':'97f499c91c2e8787c6661f690cc944726274e43d',
                 'repair_commit':'e0686958f0f53cfd1c08a01279ef0130d2950254','result_sources':['R21','R28']},
                {'repository':'mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages',
                 'commit':'32dd7469a1e3ac1d575b355f604d2b1ec8d92e7a','contract_sources':['R29'],
                 'implementation_sources':['R30','R31'],'result_sources':['R32'],'scope':'Original lab and competing-writer follow-up; in-memory reservation.'},
                {'repository':'mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages',
                 'commit':'0aba797739ec4787cd677397036bc1d27581c529','implementation_sources':['R34'],
                 'result_sources':['R33'],'scope':'Separate lab reservation/restart candidate; not production dispatch.'}
            ]}
    short = lambda s: s[:12]
    def mdrefs(ids):
        return ' · '.join(f'[{i}: {by_id[i]["title"]}](#source-{i.lower()})' for i in ids)
    md = [f'# {account["title"]}', '', account['subtitle'], '',
          f'**{account["author"]} · v{account["edition"]} · prepared {account["prepared_utc_date"]} UTC**', '',
          f'**{account["relation"]}**', '', account['central_claim'], '',
          '[Closed HTML ledger](index.html) · [Printable PDF](From_First_Perspective_to_Pinned_Enactment.pdf) · [Machine ledger](ledger.json) · [Source commits](COMMITS.json) · [Sources and snapshots](sources.json)', '',
          'This edition is identified by its enclosing Git commit and [SHA-256 manifest](SHA256SUMS.json). The HTML embeds the complete machine ledger and retained source snapshots. It needs no network or external memory to read. External links let you inspect originals; they do not add evidence automatically.', '',
          '## Read the relation', '', *sum(([p,''] for p in account['orientation']), []),
          '```mermaid', 'flowchart LR',
          '  S1[Generation] --> S2[Explicit critique] --> S3[External criteria] --> S4[Public records] --> S5[Executable gates] --> S6[Reachable container]',
          '  S2 -. vocabulary critique .-> T[Triad self-critique]',
          '  S3 -. self-application .-> A[Arc pruning]',
          '  S4 -. local branch .-> L[Local Mirror]',
          '  S5 -. retained failure .-> V[Versioned repair]', '```', '',
          'Arrows describe the author’s methodological dependencies. They do not date first publication or assert software imports.', '']
    for step in account['steps']:
        md += [f'## {step["id"][1:]}. {step["title"]}', '', f'**{step["literal_function"]}**', '',
               f'Status: `{step["status"]}`. Depends on: '+(', '.join(step['depends_on']) or 'starting practice')+'.', '',
               '**Carries forward:** '+step['inherits'], '', '**Adds:** '+step['adds'], '', step['account'], '',
               '**Public evidence:** '+step['evidence'], '', '**Failure kept beside this step:** '+step['failure_retained'], '',
               mdrefs(step['source_ids']), '']
        if 'gap' in step:
            md += [f'**{step["gap"]["status"]}:** {step["gap"]["description"]}', '']
    md += ['## Branches and revisions', '']
    for branch in account['branches']:
        md += [f'### {branch["title"]}', '', branch['account'], '', mdrefs(branch['source_ids']), '']
    md += ['## Three responsibilities around a covered change', '', account['safeguard_scope'], '']
    for layer in account['safeguards']:
        md += [f'### {layer["id"]}: {layer["title"]}', '', '**'+layer['literal_function']+'**', '',
               'Authority: `'+layer['authority']+'`.', '', layer['account'], '']
        for key in ['versions','failure_retained']:
            if key in layer:md += [layer[key], '']
        md += [mdrefs(layer['source_ids']), '']
    md += ['## Use it without the author present', '']
    md += [f'{i}. {p}' for i,p in enumerate(account['operating_rules'],1)]
    md += ['', 'For an exact-source inspection, these commands clone and select the inspected edition. They do not run a study or authorize any write outside the new checkout.', '',
           '```sh',
           'git clone https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages combined-mplpb',
           'git -C combined-mplpb switch --detach bd60fc7d460ae9324ef30c137ef037b45264f98f',
           '```', '',
           'Read that edition’s `docs/INSTALLATION.md`, `docs/SPECIALIST_CONTINUITY_API.md` and the chosen component’s help. To reproduce a historical qualification, use its **tested runtime pin**, not this newer inspected edition. [R15](#source-r15), [R17](#source-r17) and [R18](#source-r18) identify those separate pins and prerequisites.', '',
           'For this packet alone, in an extracted copy:', '', '```sh', 'python3 -B VERIFY.py', '```', '',
           'This offline check verifies retained file identity, source references, dependency order, pin syntax and equality of the embedded HTML ledger with `ledger.json`. It does not adjudicate historical truth, rerun a model, or requalify the native runtime. The current guide adds zero target-model calls and zero native qualification runs.', '',
           '## Dates and claims', '', *sum(([p,''] for p in account['date_notes']), []),
           '## Public sources', '',
           'Every GitHub artifact below uses a full commit. Web pages and archive abstracts without captured immutable editions are labeled **UNPINNED**. A hash of a fetched web snapshot identifies that snapshot, not an authenticated historical edition. Some direct archive reads returned HTTP 403; indexed abstracts/history and the earlier pinned source index are identified separately.', '']
    for s in sources:
        md += [f'<a id="source-{s["id"].lower()}"></a>', f'### {s["id"]}. {s["title"]}', '',
               f'[Public original]({s["url"]})', '', s['summary'], '',
               f'Access/evidence: `{s["retrieval_status"]}`.', '']
        if 'commit' in s:
            md += [f'Pinned source: `{s["repository"]}@{s["commit"]}` · `{s["path"]}`.', '']
        else:
            md += [f'Remote edition identity: **{s.get("remote_identity","UNPINNED")}**.', '']
        for key,label in [('tested_runtime_commit','Tested native runtime'),('tested_source_commit','Tested source'),('repair_commit','Repair commit'),('qualification','Qualification role'),('gap','Gap')]:
            if key in s: md += [f'{label}: `{s[key]}`.' if key!='gap' else f'{label}: {s[key]}','']
        if 'snapshot_path' in s:
            md += [f'[Retained snapshot]({s["snapshot_path"]}) · SHA-256 `{s["snapshot_sha256"]}`.', '']
        for key,label in [('history_url','Archive history'),('archive_url','Archive notice'),('alternate_url','Other public edition')]:
            if key in s: md += [f'[{label}]({s[key]})', '']
        if 'related_urls' in s:
            md += ['Live navigation exits: '+ ' · '.join(f'[route {i}]({url})' for i,url in enumerate(s['related_urls'],1)), '']
    md += ['## Attribution and scope', '', account['attribution'], '', account['conclusion'], '']
    markdown='\n'.join(md)

    esc = html.escape
    def para(p): return '<p>'+esc(p)+'</p>'
    def refs(ids): return '<p class="refs">Sources: '+ ' · '.join(f'<a href="#source-{i.lower()}">{i}</a>' for i in ids)+'</p>'
    body = ['<header><p class="eyebrow">PUBLIC DEPENDENCY LEDGER · EDITION 1.0</p>',
            '<h1>'+esc(account['title'])+'</h1>',para(account['subtitle']),
            '<p>'+esc(account['author'])+' · prepared '+account['prepared_utc_date']+' UTC</p>',
            '<p class="thesis">'+esc(account['relation'])+'</p>',para(account['central_claim']),
            '<p>Read offline. The account, source records and retained snapshots are embedded in this file. Links to originals are inspection exits. Missing evidence remains missing.</p></header>',
            '<nav aria-label="Contents"><a href="#relation">Relation</a> · '+ ' · '.join(f'<a href="#{s["id"].lower()}">{s["id"]}</a>' for s in account['steps'])+' · <a href="#branches">Branches</a> · <a href="#operate">Use</a> · <a href="#sources">Sources</a></nav>',
            '<main><section id="relation"><h2>Read the relation</h2>', *[para(p) for p in account['orientation']],
            '<div class="chain" aria-label="Methodological dependency, not publication chronology">'+ ''.join('<span>'+esc(t)+'</span>' for t in ['Generate','Criticize','Externalize','Retain','Enforce','Connect'])+'</div></section>']
    for s in account['steps']:
        body += [f'<section class="step" id="{s["id"].lower()}"><p class="eyebrow">{s["id"]} · {esc(s["status"])}</p>',
                 '<h2>'+esc(s['title'])+'</h2>', '<p class="function">'+esc(s['literal_function'])+'</p>',
                 para('Carries forward: '+s['inherits']),para('Adds: '+s['adds']),para(s['account']),
                 '<h3>Public evidence</h3>',para(s['evidence']),
                 '<div class="retained"><h3>Failure kept beside this step</h3>'+para(s['failure_retained'])+'</div>',refs(s['source_ids'])]
        if 'gap' in s:body += ['<p class="gap"><strong>'+s['gap']['status']+':</strong> '+esc(s['gap']['description'])+'</p>']
        body += ['</section>']
    body += ['<section id="branches"><h2>Branches and revisions</h2>']
    for b in account['branches']:body += ['<h3>'+esc(b['title'])+'</h3>',para(b['account']),refs(b['source_ids'])]
    body += ['</section><section id="safeguards"><h2>Three responsibilities around a covered change</h2>',para(account['safeguard_scope'])]
    for layer in account['safeguards']:
        body += ['<h3>'+esc(layer['id']+': '+layer['title'])+'</h3>',para(layer['literal_function']),
                 para('Authority: '+layer['authority']),para(layer['account'])]
        for key in ['versions','failure_retained']:
            if key in layer:body += [para(layer[key])]
        body += [refs(layer['source_ids'])]
    body += ['</section><section id="operate"><h2>Use it without the author present</h2><ol>',
             *['<li>'+esc(p)+'</li>' for p in account['operating_rules']],'</ol>',
             para('Exact-source inspection (no study is run by these commands):'),
             '<pre>git clone https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages combined-mplpb\ngit -C combined-mplpb switch --detach bd60fc7d460ae9324ef30c137ef037b45264f98f</pre>',
             para('Read that edition’s installation and specialist API guides. Historical qualifications require their own tested native pins in R15, R17 and R18.'),
             '<p>Packet integrity: <code>python3 -B VERIFY.py</code> in the extracted directory. This checks bytes and document structure, not historical truth or native behavior.</p>',
             '<p><a href="README.md">Markdown guide</a> · <a href="ledger.json">Machine ledger</a> · <a href="COMMITS.json">Source commits</a> · <a href="From_First_Perspective_to_Pinned_Enactment.pdf">Printable PDF</a></p></section>',
             '<section><h2>Dates and claim roles</h2>',*[para(p) for p in account['date_notes']],'</section>',
             '<section id="sources"><h2>Public sources and retained snapshots</h2>',
             para('Full Git commits pin code and contract pages. UNPINNED web/archive editions stay labeled. Snapshot hashes identify retained bytes; they do not authenticate authorship or make a document’s assertions true. Direct archive HTTP 403s remain access limits. Open a retained snapshot below to inspect the complete text embedded in this HTML.')]
    for s in sources:
        body += [f'<article class="source" id="source-{s["id"].lower()}"><h3>{s["id"]}. {esc(s["title"])}</h3>',
                 '<p><a href="'+esc(s['url'],quote=True)+'">Public original</a> · '+esc(s['retrieval_status'])+'</p>',para(s['summary'])]
        if 'commit' in s:body += ['<p class="mono">'+esc(s['repository']+'@'+s['commit'])+'<br>'+esc(s['path'])+'</p>']
        else:body += [para('Remote edition identity: '+s.get('remote_identity','UNPINNED'))]
        for k in ['tested_runtime_commit','tested_source_commit','repair_commit','qualification','gap']:
            if k in s:body += [para(k+': '+s[k])]
        if 'snapshot_text' in s:
            body += ['<p class="mono">Snapshot SHA-256: '+s['snapshot_sha256']+'</p>',
                     '<details class="snapshot"><summary>Read retained snapshot ('+str(s['snapshot_bytes'])+' bytes)</summary><pre>'+esc(s['snapshot_text']).replace('\n','&#10;')+'</pre></details>']
        for k in ['history_url','archive_url','alternate_url']:
            if k in s:body += ['<p><a href="'+esc(s[k],quote=True)+'">'+esc(k.replace('_',' '))+'</a></p>']
        body += ['</article>']
    body += ['</section><section><h2>Attribution and scope</h2>',para(account['attribution']),para(account['conclusion']),
             '</section></main><footer>Edition identity: enclosing Git commit and SHA256SUMS.json. No model calls or native qualification runs were added to prepare this guide.</footer>']
    css = '''
    :root{color-scheme:light;--ink:#142d3d;--muted:#52636d;--line:#c9d6dc;--accent:#126b72}
    *{box-sizing:border-box}body{margin:0;background:#f4f6f5;color:var(--ink);font:17px/1.65 system-ui,sans-serif}
    header,main,nav,footer{max-width:1040px;margin:auto;padding:28px 44px}header{padding-top:66px;background:#e4eff0;border-bottom:5px solid var(--accent)}
    h1{font-size:clamp(2.1rem,5vw,3.6rem);line-height:1.12;max-width:850px;margin:12px 0 20px}h2{line-height:1.2;font-size:1.8rem}h3{line-height:1.3}
    a{color:#075b85;text-decoration-thickness:1px;text-underline-offset:3px}nav{background:white;border-bottom:1px solid var(--line)}
    section{padding:18px 0 32px;border-bottom:1px solid var(--line)}.eyebrow{font:700 .76rem/1.4 system-ui,sans-serif;letter-spacing:.1em;color:var(--muted)}
    .thesis{font-size:1.5rem;font-weight:700}.function{font-size:1.16rem;font-weight:600}.refs{font-size:.94rem}.retained{border-left:4px solid #9a5b23;background:#faf1e7;padding:2px 22px;margin:24px 0}.gap{color:#6c421e}
    .chain{display:flex;flex-wrap:wrap;gap:8px;margin:28px 0}.chain span{border:1px solid var(--accent);padding:8px 13px;border-radius:4px;background:white}.chain span:not(:last-child)::after{content:' →';color:var(--accent)}
    .mono,code,pre{font-family:ui-monospace,monospace;font-size:.8rem;overflow-wrap:anywhere}pre{white-space:pre-wrap;background:#e9eeed;padding:18px;line-height:1.5;max-height:650px;overflow:auto}.source{padding:14px 0;border-top:1px solid var(--line)}summary{cursor:pointer;color:var(--accent)}li{margin:.7em 0}footer{font-size:.85rem;color:var(--muted)}
    @media(max-width:640px){header,main,nav,footer{padding:24px}.mono{font-size:.72rem}}
    @media print{@page{size:A4;margin:18mm 17mm}body{font:10pt/1.45 sans-serif;background:white;color:#12232e}header,main,nav,footer{max-width:none;padding:0;background:white}header{border-width:2px;padding-bottom:12pt}h1{font-size:27pt}h2{font-size:17pt}h3{font-size:12pt}section{padding:12pt 0}.step{break-before:page}.source{break-inside:avoid}.snapshot,nav,.chain{display:none}.thesis{font-size:15pt}.mono,code,pre{font-size:7.5pt}pre{max-height:none}.retained{background:#faf8f5}a{color:#174964}footer{margin-top:12pt;font-size:8pt}}
    '''
    embedded=encode(ledger).replace('<','\\u003c')
    document='<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Six sourced steps from exploratory perspective through pruning and public MPLPB to pinned native gates and reusable public records."><title>'+esc(account['title'])+'</title><style>'+css+'</style></head><body>'+''.join(body)+'<script type="application/json" id="closed-ledger">'+embedded+'</script></body></html>\n'
    return {'README.md':markdown,'index.html':document,'ledger.json':encode(ledger),'COMMITS.json':encode(pins)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    stale=[]
    for name,content in render().items():
        path=ROOT/name
        if args.check:
            if not path.exists() or path.read_text()!=content:stale.append(name)
        else:path.write_text(content)
    if stale:parser.exit(1,'Stale guide: '+', '.join(stale)+'\n')
    print('Guide render matches.' if args.check else 'Rendered Markdown, closed HTML, machine ledger and commit index.')


if __name__=='__main__':main()
