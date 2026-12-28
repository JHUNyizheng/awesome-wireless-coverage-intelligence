"""Package reviewed, versioned text only. Compare every byte of the actual ZIP against the working tree."""
from pathlib import Path
import csv,hashlib,io,json,zipfile,sys,argparse,tempfile,os
from validate_rme import ROOT,check,checks,hygiene,files
D=ROOT/'dist'
NAME='awesome-wireless-coverage-intelligence-release'
MAN='RELEASE_BUNDLE_MANIFEST.csv'
SUM='RELEASE_BUNDLE_SUMMARY.json'
def digest(data):return hashlib.sha256(data).hexdigest()
def contents():
    hygiene(checks())
    out={p.relative_to(ROOT).as_posix():p.read_bytes() for p in files()}
    check(all(b'\r\n'not in x for x in out.values()),'use the checked-in LF policy before building')
    f=io.StringIO(newline='')
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['path','bytes','sha256'])
    for name,data in sorted(out.items()):
        writer.writerow([name,len(data),digest(data)])
    size=len(out)
    out[MAN]=f.getvalue().encode()
    out[SUM]=(json.dumps(dict(version='0.4.0',scope='text-only companion metadata and original review tools',
            snapshot='2026-12-28',copied_files=size,missing_files=0,
            manifest_sha256=digest(out[MAN]),manifest_excludes=[MAN,SUM]),indent=2)+'\n').encode()
    return out
def archive(zpath,files):
    D.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=D,delete=False,suffix='.tmp')as f:tmp=Path(f.name)
    with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_DEFLATED)as z:
        for k,b in sorted(files.items()):
            info=zipfile.ZipInfo(k,date_time=(2026,12,28,0,0,0))
            info.create_system=3
            info.external_attr=0o100644<<16
            info.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(info,b)
    verify(tmp,files)
    tmp.replace(zpath)
def verify(zpath,payload):
    with zipfile.ZipFile(zpath)as z:
        check(len(z.namelist())==len(payload) and set(z.namelist())==set(payload),'ZIP inventory or duplicate')
        check(z.testzip() is None,'corrupt ZIP')
        for e in z.infolist():
            path=Path(e.filename)
            check('..'not in path.parts and not path.is_absolute() and '\\' not in e.filename,'unsafe archive path')
            check((e.external_attr>>16)&0o170000==0o100000,'unsafe archive member')
            check(e.file_size==len(payload[e.filename])and z.read(e)==payload[e.filename],e.filename+' mismatch')
        entries=list(csv.DictReader(io.StringIO(z.read(MAN).decode('utf8'))))
        check(len(entries)==len(payload)-2 and len(entries)==json.loads(z.read(SUM))['copied_files'],'manifest length')
        for q in entries:check(digest(z.read(q['path']))==q['sha256'],'hash mismatch')
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('mode',choices=['manifest','check-manifest','build','check'])
    op=ap.parse_args()
    data=contents()
    if op.mode=='check-manifest':
        for name in (MAN,SUM):check((ROOT/name).read_bytes()==data[name],'stale committed '+name)
        print('Frozen manifest matches all',len(data)-2,'payload files.')
        return
    if op.mode in ('manifest','build'):
        for name in (MAN,SUM):(ROOT/name).write_bytes(data[name])
        if op.mode=='manifest':return
    zpath=D/(NAME+'.zip')
    if op.mode=='build':archive(zpath,data)
    verify(zpath,data)
    for name in (MAN,SUM):check((ROOT/name).read_bytes()==data[name],'stale working copy '+name)
    sha=digest(zpath.read_bytes())
    report={'status':'PASS','files':len(data),'manifest_members':len(data)-2,'sha256':sha,
            'archive':zpath.name,'checks':['schema','denominators','links','allowlist','ZIP membership','byte identity','member hashes']}
    (D/'release_bundle_validation_latest.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
    (D/'release_bundle_validation_latest.md').write_text('# Release check\n\nPASS. '+str(len(data))+' verified ZIP entries. SHA-256: '+sha+'.\n',encoding='utf8')
    (D/(NAME+'.sha256')).write_text(sha+'  '+zpath.name+'\n',encoding='ascii')
    print(report)
if __name__=='__main__':main()
