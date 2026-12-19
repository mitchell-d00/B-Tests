"""Check the whitelist website and its three responsive reading paths."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import argparse
import functools
import http.server
import json
import threading
import shutil


class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.ids=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        if tag=='a' and 'href' in a:self.links.append(a['href'])


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--site',type=Path,required=True);parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();site=args.site.resolve();checks=[]
    def check(ok,label):
        checks.append({'name':label,'passed':bool(ok)})
        if not ok:raise AssertionError(label)
    for rel in ['index.html','paper/index.html','timeline/index.html']:
        path=site/rel;page=Links();page.feed(path.read_text())
        for href in page.links:
            u=urlsplit(href)
            if u.scheme or u.netloc:continue
            target=path.parent/unquote(u.path) if u.path else path
            if target.is_dir():target=target/'index.html'
            check(target.is_file(),rel+' link '+href)
            if u.fragment and target.suffix=='.html':
                doc=Links();doc.feed(target.read_text());check(u.fragment in doc.ids,rel+' fragment '+href)
    check((site/'robots.txt').is_file() and (site/'sitemap.xml').is_file(),'Crawler metadata exists')
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*args):pass
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(site)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url='http://127.0.0.1:'+str(server.server_port)
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser=p.chromium.launch(headless=True,executable_path=shutil.which('chromium') or shutil.which('google-chrome'),args=['--no-sandbox'])
            for name,w,h,touch in [('desktop',1440,1000,False),('tablet',820,1180,True),('phone',390,844,True)]:
                context=browser.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch)
                page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
                for path in ['/','/paper/','/timeline/']:
                    response=page.goto(url+path);page.wait_for_load_state('networkidle')
                    check(response.status==200,name+path+' response')
                    check(page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'),name+path+' fits viewport')
                    check(page.locator('main').count()==1,name+path+' main landmark')
                page.get_by_role('combobox',name='Year',exact=True).select_option('2024')
                check(page.locator('article.entry:visible').count()>0,name+' 2024 search results')
                page.get_by_role('button',name='Reset filters').click()
                page.get_by_role('combobox',name='Status',exact=True).select_option('failed')
                check(page.locator('article.entry:visible').count()>0,name+' failure remains findable')
                page.reload();check('status=failed' in page.url,name+' shareable query')
                page.get_by_role('button',name='Reset filters').click()
                check(page.locator('article.entry:visible').count()==36,name+' reset restores all records')
                page.goto(url+'/');page.get_by_role('link',name='Read the paper',exact=True).click()
                check(page.locator('h1').inner_text()=='Portable by Design',name+' home to paper')
                page.get_by_role('link',name='Search the 2024–2026 timeline').click()
                check(page.locator('article.entry').count()==36,name+' paper to timeline')
                check(not errors,name+' no browser exceptions');context.close()
            browser.close()
    finally:server.shutdown()
    result={'scope':'Static internal navigation and Chromium responsive/touch emulation; not physical iPad/Safari or external search indexing.','checks':checks,'passed':len(checks),'failed':0}
    args.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'passed':len(checks),'failed':0}))


if __name__=='__main__':main()
