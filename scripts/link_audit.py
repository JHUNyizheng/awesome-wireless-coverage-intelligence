"""Read short public responses only. No credentials, archive downloads or access workarounds."""
from pathlib import Path
import csv,datetime as dt,sys,os,argparse,threading,time
from urllib import request,parse,error
from concurrent.futures import ThreadPoolExecutor,as_completed

ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'resources'
def read_csv(p):
    with p.open(newline='',encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
def documents():
    docs={}
    for x in read_csv(R/'entry_checks.csv'):
        docs[x['url']]=x['kind']
    for x in read_csv(R/'dataset_terms.csv'):
        docs.setdefault(x['registry_url'],'data terms')
    for x in read_csv(R/'context_only.csv'):
        docs.setdefault(x['canonical_url'],'context only')
    for x in read_csv(R/'teaching_inputs.csv'):
        docs.setdefault(x['canonical_url'],'teaching dataset')
    for url in ['https://creativecommons.org/licenses/by/4.0/','https://github.com/JHUNyizheng/awesome-wireless-coverage-intelligence']:
        docs.setdefault(url,'project information')
    for x in read_csv(R/'source_versions.csv'):
        docs.setdefault(x['url'],'source version')
    return docs
# A pull request may alter data. Do not turn its URLs into arbitrary network requests.
allowed={'aerpaw.org','github.com','gitlab.com','doi.org','api.crossref.org','api.datacite.org','arxiv.org',
         'zenodo.org','indoorradiomapchallenge.github.io','radiomapchallenge.github.io','radiomapseer.github.io',
         'huggingface.co','creativecommons.org','www.github.com','www.arxiv.org'}
def hostname(url):
    u=parse.urlsplit(url)
    if u.scheme!='https' or u.netloc not in allowed or u.username or u.password:
        raise ValueError('Unexpected URL: '+url)
    return u.hostname
class Observe(request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        if parse.urlsplit(req.full_url).hostname=='doi.org':
            return None
        hostname(newurl)
        return super().redirect_request(req,fp,code,msg,headers,newurl)
lock=threading.Lock()
ready={}
def probe(url,kind,timeout):
    host=hostname(url)
    gap={'arxiv.org':3.25,'doi.org':.56,'github.com':1.1,'api.crossref.org':1.22,'api.datacite.org':1.1}.get(host,1.4)
    for attempt in range(3):
        with lock:
            start=max(ready.get(host,0),time.monotonic())
            ready[host]=start+gap
        time.sleep(max(0,start-time.monotonic()))
        code=0
        status='REVIEW'
        note=''
        try:
            req=request.Request(url,headers={'User-Agent':'RadioMapReview/4.0 (academic metadata index; public pages)'})
            with request.build_opener(Observe()).open(req,timeout=timeout) as resp:
                resp.read(160)
                code=resp.status
                note='entry responded'
                if code in (200,206):
                    status='PASS'
        except error.HTTPError as e:
            code=e.code
            dst=e.headers.get('Location','')
            note='HTTP '+str(code)
            if host=='doi.org' and url.startswith('https://doi.org/10.') and code in (301,302,303,307,308) and dst.startswith(('https://','http://')) and dst!=url:
                status='PASS'
                note='registered DOI redirect; destination not fetched'
            e.close()
        except Exception as e:
            note=type(e).__name__
        if status=='PASS' or code in (401,403,404,410):break
        if attempt<2:time.sleep(5+8*attempt)
    return dict(url=url,kind=kind,checked_utc=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
                http_status=code,status=status,note=note,last_human_review='')

def audit(timeout,retry):
    targets=documents()
    for url in targets:hostname(url)
    report=R/'link_check_latest.csv'
    prior={}
    if retry and report.is_file():
        prior={r['url']:r for r in read_csv(report) if r.get('status')=='PASS' and r.get('checked_utc','')[:10]==dt.datetime.now(dt.timezone.utc).date().isoformat()}
    rows=[v for k,v in prior.items() if k in targets]
    byhost={}
    for u,k in targets.items():
        if u not in prior:byhost.setdefault(hostname(u),[]).append((u,k))
    def drain(group):
        results=[]
        for i,(u,k) in enumerate(group):
            result=probe(u,k,timeout)
            if result['status']!='PASS':print('REVIEW',result,flush=True)
            results.append(result)
            if (i+1)%40==0:print(hostname(u),i+1,len(group),flush=True)
        return results
    with ThreadPoolExecutor(max_workers=10) as pool:
        for fut in as_completed([pool.submit(drain,g)for g in byhost.values()]):rows+=fut.result()
    failures=[r for r in rows if r['status']!='PASS']
    if len(targets)!=len(rows) or not targets:raise RuntimeError('incomplete report')
    tmp=report.with_suffix('.tmp')
    with tmp.open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(sorted(rows,key=lambda x:x['url']))
    tmp.replace(report)
    msg=f"{len(rows)-len(failures)} / {len(rows)} PASS, {len(failures)} REVIEW"
    print(msg,flush=True)
    report.with_suffix('.md').write_text('# Public entry checks\n\n'+msg+' on '+max(r['checked_utc']for r in rows)[:10]+
        ' UTC. [Per-URL report](link_check_latest.csv).\n\nDOI entries check registration redirects only. Other URLs are checked for a short anonymous response. These checks do not verify a license, file completeness, human review or model execution.\n',encoding='utf8',newline='\n')
    return int(bool(failures))
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--timeout',type=int,default=22)
    ap.add_argument('--retry',action='store_true')
    opt=ap.parse_args()
    sys.exit(audit(opt.timeout,opt.retry))
