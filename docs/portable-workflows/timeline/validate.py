"""Validate only the public timeline data and UI, without running indexed studies."""
from pathlib import Path
from html.parser import HTMLParser
import functools, hashlib, http.server, json, shutil, threading
from playwright.sync_api import sync_playwright

HERE=Path(__file__).resolve().parent
checks=[]; failure=None
class Parse(HTMLParser):
 def __init__(self): super().__init__();self.entries=[];self.times=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='article' and a.get('class')=='entry':self.entries.append(a['id'])
  if tag=='time':self.times.append(a.get('datetime'))
def check(name,condition):
 if not condition:raise AssertionError(name)
 checks.append(name)
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(HERE)))
threading.Thread(target=server.serve_forever,daemon=True).start()
origin='http://127.0.0.1:'+str(server.server_address[1])
try:
 data=json.loads((HERE/'timeline.json').read_text());entries=data['entries'];by_id={e['id']:e for e in entries}
 required={'id','date','date_precision','date_kind','status','title','summary','topics','source_url','source_pin','source_locator','limitations'}
 check('all 36 entries have source/date/scope fields',len(entries)==36 and all(required<=set(e) and e['limitations'] for e in entries))
 check('every primary source is an HTTPS link',all(e['source_url'].startswith('https://') for e in entries))
 check('2024 2025 and 2026 are represented',sorted({int(e['date'][:4]) for e in entries})==[2024,2025,2026])
 check('native repository is dated 2026 rather than inferred from 2024 concepts',by_id['arc-T25']['date'].startswith('2026-10-07') and by_id['arc-T25']['date_kind']=='repository_created')
 check('2024 record retains its actual platform timestamp role',by_id['arc-T01']['date_kind']=='platform_timestamp' and by_id['arc-T01']['date'].startswith('2024-10-13'))
 check('unrun strong reconstruction checks attach to public test records',all('not_run' in by_id[i]['statuses'] for i in ['arc-T22','arc-T23']))
 check('PHA V is not mislabeled as the unrun Google test','not_run' not in by_id['arc-T21']['statuses'])
 check('retained missing-audit result stays failed and not run',by_id['arc-T31']['status']=='failed' and 'not_run' in by_id['arc-T31']['statuses'])
 check('OneOwner review date is not presented as deployment',by_id['recent-oneowner']['date_kind']=='documentation_review' and 'not a deployment' in by_id['recent-oneowner']['limitations'][0])
 check('separate project CI has its own source pin and scope',by_id['recent-emergence']['source_pin']=='d459466f9e8c552369a2bfb765aa7fd7c1f89f4a' and 'another project' in by_id['recent-emergence']['summary'])
 parser=Parse();parser.feed((HERE/'index.html').read_text())
 check('all records and dates exist in crawlable static HTML before JavaScript',len(parser.entries)==36 and set(parser.entries)==set(by_id) and len(parser.times)==36)
 manifest=json.loads((HERE/'source-manifest.json').read_text())
 check('published output hashes match manifest',all(hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest for name,digest in manifest['outputs'].items()))
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=shutil.which('chromium') or shutil.which('google-chrome'),args=['--no-sandbox'])
  for label,width,height in [('desktop',1280,960),('tablet',810,1080),('phone',390,844)]:
   context=browser.new_context(viewport={'width':width,'height':height},has_touch=label!='desktop');page=context.new_page();errors=[]
   page.on('pageerror',lambda e:errors.append(str(e)));page.goto(origin,wait_until='networkidle')
   check(label+': no horizontal overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
   check(label+': source index initially shows all 36 records',page.locator('.entry:visible').count()==36)
   page.get_by_role('combobox',name='Year',exact=True).select_option('2024');check(label+': year filter isolates dated 2024 witness',page.locator('.entry:visible').count()==1 and page.locator('#arc-T01').is_visible())
   check(label+': chosen filter persists in shareable URL','year=2024' in page.url)
   page.get_by_role('button',name='Reset filters',exact=True).click();page.get_by_role('combobox',name='Status',exact=True).select_option('not_run')
   check(label+': NOT_RUN filter keeps three scoped open/failed records visible',page.locator('.entry:visible').count()==3)
   page.get_by_role('combobox',name='Status',exact=True).select_option('failed');check(label+': failed filter exposes original missing-audit case',page.locator('.entry:visible').count()==1 and page.locator('#arc-T31').is_visible())
   page.get_by_role('button',name='Reset filters',exact=True).click();page.get_by_label('Search the timeline',exact=True).fill('failure')
   check(label+': text search finds failure without hiding it as a success',page.locator('#arc-T31').is_visible())
   page.get_by_label('Search the timeline',exact=True).fill('no-matching-phrase-829173');check(label+': empty result is explained',page.locator('#empty').is_visible() and page.locator('.entry:visible').count()==0)
   page.get_by_role('button',name='Reset filters',exact=True).click();check(label+': reset restores all entries and focuses search',page.locator('.entry:visible').count()==36 and page.locator('#q').evaluate('(e)=>e===document.activeElement'))
   page.get_by_role('combobox',name='Date kind',exact=True).select_option('github_merge');check(label+': merge timestamps are separately filterable',page.locator('.entry:visible').count()==2)
   page.get_by_role('button',name='Reset filters',exact=True).click();page.get_by_role('combobox',name='Topic',exact=True).select_option('global prompt framework');check(label+': global prompt framework remains a distinct searchable topic',page.locator('.entry:visible').count()==3)
   page.goto(origin+'/?year=2025&q=index',wait_until='networkidle');check(label+': incoming URL filters are restored',page.locator('#year').input_value()=='2025' and page.locator('#q').input_value()=='index' and page.locator('.entry:visible').count()>=1)
   if label=='tablet':page.screenshot(path=str(HERE/'tablet-index.png'),full_page=False)
   check(label+': no application page errors',not errors);context.close()
  context=browser.new_context(java_script_enabled=False);page=context.new_page();page.goto(origin)
  check('without JavaScript all records remain visible',page.locator('.entry').count()==36 and page.locator('#arc-T01').is_visible())
  check('without JavaScript inactive filter controls are disabled and explained',page.locator('#q').is_disabled() and page.locator('#year').is_disabled() and 'Interactive filters need JavaScript' in page.locator('body').inner_text())
  browser.close()
except Exception as error:
 failure=str(error);raise
finally:
 server.shutdown()
 (HERE/'validation.json').write_text(json.dumps({'passed':len(checks),'checks':checks,'failure':failure,'scope':'Static/data checks and Chromium desktop/tablet/phone touch emulation of this index only. No indexed experiment, physical iPad/Safari or external search-engine indexing test was run.'},indent=2)+'\n')
print(json.dumps({'passed':len(checks),'failure':failure},indent=2))
