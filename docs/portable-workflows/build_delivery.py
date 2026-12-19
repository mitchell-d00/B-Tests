"""Assemble the complete scoped ZIP and a whitelist-only static website.

Run from a B-Tests checkout. Refuses old staging directories; never copies the
repository root, private pilot state, blind studies or live replay databases.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import zipfile

ROOT=Path(__file__).resolve().parents[2]
NAME='Portable_by_Design_v1.0.1_complete.zip'


def digest(raw):return hashlib.sha256(raw).hexdigest()


def files(folder):
    for path in sorted(folder.rglob('*')):
        if path.is_symlink():raise ValueError('No symlinks in delivery')
        if path.is_file() and '__pycache__' not in path.parts and path.suffix!='.pyc':yield path


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage',type=Path,required=True)
    parser.add_argument('--site',type=Path,required=True)
    args=parser.parse_args();stage=args.stage.resolve();site=args.site.resolve()
    if stage.exists() or site.exists():raise ValueError('Use new staging and site paths')
    stage.mkdir(parents=True);site.mkdir(parents=True)
    def copy(source,target):
        target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,target)
    mappings=[('docs/paper','paper'),('docs/portable-workflows/timeline','timeline'),
              ('comparative-tests/portable-workflows','comparative-tests/portable-workflows'),
              ('evaluation/portable-workflows','evidence'),
              ('evaluation/portable-workflows-qualification','qualification')]
    for src,dst in mappings:
        folder=ROOT/src
        for path in files(folder):
            rel=path.relative_to(folder)
            if path.suffix.lower() in {'.sqlite','.sqlite3','.db'} or path.name=='PRIVATE-credential.json' or 'PRIVATE-runtime' in rel.parts:
                raise ValueError('Private runtime state is not a delivery member')
            copy(path,stage/dst/rel)
    for name in ['portable_workflows.py','portable_workflow_replay.py']:
        copy(ROOT/'research_lab'/name,stage/'research_lab'/name)
    for name in ['test_portable_workflows.py','test_portable_workflow_replay.py']:
        copy(ROOT/'tests'/name,stage/'tests'/name)
    (stage/'research_lab/__init__.py').write_text('')
    (stage/'tests/__init__.py').write_text('')
    for name in ['LICENSE','LICENSE_SCOPE.md']:copy(ROOT/name,stage/name)
    copy(ROOT/'docs/portable-workflows/ARTIFACT_README.md',stage/'README.md')
    copy(ROOT/'docs/portable-workflows/verify_package.py',stage/'verify_package.py')
    copy(ROOT/'docs/portable-workflows/index.html',stage/'index.html')
    # Navigation-only adaptation of non-frozen explanatory READMEs to ZIP layout.
    q=stage/'qualification/README.md';q.write_text(q.read_text().replace('../portable-workflows/README.md','../evidence/README.md').replace('../../docs/portable-workflows/timeline/','../timeline/').replace('../../papers/portable-by-design-2026-12-19/README.md','../README.md'))
    q=stage/'comparative-tests/portable-workflows/README.md';q.write_text(q.read_text().replace('../../docs/portable-workflows/timeline/','../../timeline/').replace('../../docs/paper/','../../paper/').replace('../../evaluation/portable-workflows-qualification/','../../qualification/'))
    members={p.relative_to(stage).as_posix():{'bytes':p.stat().st_size,'sha256':digest(p.read_bytes())} for p in files(stage)}
    (stage/'PACKAGE_MANIFEST.json').write_text(json.dumps({'schema':'portable-by-design-complete-v1','version':'1.0.1','freeze_revision':'35a99cb0934c43db2e1a471eb863dc3139a13af8','members':members},indent=2)+'\n')
    destination=ROOT/'papers/portable-by-design-2026-12-19';destination.mkdir(parents=True,exist_ok=True)
    archive=destination/NAME
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for path in files(stage):
            info=zipfile.ZipInfo(path.relative_to(stage).as_posix(),date_time=(2026,12,19,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
            z.writestr(info,path.read_bytes())
    checksum=digest(archive.read_bytes())+'  '+NAME+'\n'
    (destination/(NAME+'.sha256')).write_text(checksum)
    copy(ROOT/'docs/paper/Portable_by_Design_v1.0.pdf',destination/'Portable_by_Design_v1.0.pdf')
    # Publish only paper/timeline/downloads. The raw research is inside the ZIP.
    copy(ROOT/'docs/portable-workflows/index.html',site/'index.html')
    for src,dst in [('docs/paper','paper'),('docs/portable-workflows/timeline','timeline')]:
        for path in files(ROOT/src):copy(path,site/dst/path.relative_to(ROOT/src))
    copy(archive,site/NAME);(site/(NAME+'.sha256')).write_text(checksum)
    for old in ['Portable_by_Design_v1.0_complete.zip','Portable_by_Design_v1.0_complete.zip.sha256']:
        copy(destination/old,site/old)
    (site/'.nojekyll').write_text('')
    (site/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://portable-by-design-mplpb.games-inc-5395.chatgpt.site/sitemap.xml\n')
    urls=['','paper/','timeline/']
    (site/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>https://portable-by-design-mplpb.games-inc-5395.chatgpt.site/'+u+'</loc><lastmod>2026-12-19</lastmod></url>' for u in urls)+'</urlset>\n')
    inventory={p.relative_to(site).as_posix():digest(p.read_bytes()) for p in files(site)}
    (site/'site-manifest.json').write_text(json.dumps({'schema':'portable-by-design-site-v1','files':inventory},indent=2)+'\n')
    print(json.dumps({'zip':str(archive),'sha256':checksum.split()[0],'members':len(members)+1,'zip_bytes':archive.stat().st_size,'stage':str(stage),'site':str(site)},indent=2))


if __name__=='__main__':main()
