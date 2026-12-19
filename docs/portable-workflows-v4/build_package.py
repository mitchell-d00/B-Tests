"""Build the V4 synthesis with byte-preserved study and implementation packets."""
from pathlib import Path
import argparse,hashlib,json,subprocess,zipfile,shutil
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
PINS={
 'Portable_Workflows_v3.0_complete.zip':('papers/portable-workflows-v3-2026-12-19/Portable_Workflows_v3.0_complete.zip','e201d858e971cf45b53060240f4dc7f6e88c3e143f4778e5b8706846c417d417'),
 'argus-component-source.zip':(None,'e41a108b38717809d6281d526be907a8da5dd220c11a4e515e5d7832f3579ea1')}
def sha(data):return hashlib.sha256(data).hexdigest()
def build(out,argus):
    members={}
    for p in sorted(HERE.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts or p.suffix=='.pyc':continue
        if p.is_symlink():raise ValueError('Symlink in paper source')
        members['paper/'+p.relative_to(HERE).as_posix()]=p.read_bytes()
    for name,(path,h) in PINS.items():
        p=(ROOT/path) if path else argus
        if p is None or not p.is_file():raise ValueError('Supply exact published Argus packet with --argus-packet')
        b=p.read_bytes();assert sha(b)==h,name
        members['archives/'+name]=b
    for name in ['LICENSE','LICENSE_SCOPE.md']:members[name]=(ROOT/name).read_bytes()
    members['README.md']=(HERE/'PACKAGE_README.md').read_bytes()
    parent=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    inventory={'schema':'portable-workflows-v4-synthesis-package','edition':'4.0','source_parent_commit':parent,'meaning':'Member hashes define these supplied source bytes; parent is ancestry, not a self-containing final commit.','new_experimental_participant_runs':0,'new_timing_runs':0,'preserved_archive_hashes':{n:h for n,(_,h) in PINS.items()},'members':{n:{'bytes':len(b),'sha256':sha(b)} for n,b in sorted(members.items())}}
    members['MANIFEST.json']=(json.dumps(inventory,indent=2)+'\n').encode()
    out.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for n,b in sorted(members.items()):
            i=zipfile.ZipInfo(n,(2026,12,19,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o100644<<16;z.writestr(i,b)
    with zipfile.ZipFile(out) as z:
        assert set(z.namelist())==set(members) and z.testzip() is None
        for n,r in inventory['members'].items():assert len(z.read(n))==r['bytes'] and sha(z.read(n))==r['sha256'],n
    h=sha(out.read_bytes());out.with_suffix('.zip.sha256').write_text(h+'  '+out.name+'\n')
    result={'archive':str(out),'bytes':out.stat().st_size,'members':len(members),'sha256':h,'integrity':'PASSED','preserved_prior_archives':list(PINS),'new_experimental_runs':0}
    print(json.dumps(result,indent=2));return result
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--argus-packet',type=Path,required=True);p.add_argument('--out',type=Path,default=ROOT/'papers/portable-workflows-v4-2026-12-19/Portable_Workflows_v4.0_complete.zip');a=p.parse_args();build(a.out,a.argus_packet)
