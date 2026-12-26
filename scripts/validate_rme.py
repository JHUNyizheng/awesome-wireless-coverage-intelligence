"""Check identity, schema, referential integrity, denominators, corrected scopes and local links."""
from collections import Counter,defaultdict
from datetime import datetime,date,timezone
import csv,sys,re,json,hashlib
from pathlib import Path
import jsonschema,yaml
from render_index import ROOT,R,read,paths
from link_audit import documents,hostname
TITLE="Radio Map Estimation from 2D to 3D: A Survey of Methods, Benchmarks, and Open Resources"
SUFFIX={'.md','.json','.csv','.py','.ps1','.yml','.cff','.txt','.gitattributes'}
ROOT_ITEMS={'README.md','README_zh.md','CITATION.cff','LICENSE','PUBLISHING.md','CONTRIBUTING.md','ROADMAP.md',
    '.gitignore','requirements.txt','RELEASE_BUNDLE_README.md','.gitattributes'}
def check(cond,name):
    if not cond:raise ValueError(name)
def keyed(name,col,n):
    items=read(name)
    check(items and all(None not in x and None not in x.values()for x in items),'malformed '+name)
    by={x[col]:x for x in items}
    check('' not in by and len(items)==len(by)==n,name+' unexpected count or duplicate')
    return by
def vals(l):return set(l.split(';')) if l else set()
def eligible(p):
    rel=p.relative_to(ROOT)
    if any(part in ('.git','dist','__pycache__','.DS_Store','.pytest_cache') for part in rel.parts):
        return False
    if len(rel.parts)==1 and p.name in ('RELEASE_BUNDLE_SUMMARY.json','RELEASE_BUNDLE_MANIFEST.csv'):return False
    return True
def files():
    out=[]
    for p in ROOT.rglob('*'):
        if not eligible(p):continue
        check(not p.is_symlink(),'symlink: '+p.name)
        if not p.is_file():continue
        part=p.relative_to(ROOT).parts
        check((len(part)==1 and p.name in ROOT_ITEMS) or (part[0]in ('resources','scripts','tutorials','schemas','.github') and p.suffix in SUFFIX),'out of scope: '+p.name)
        check(not set(part)&{'data','datasets','weights','models','checkpoints','third_party','private','archives'},'forbidden path')
        check(p.stat().st_size<1024*1024,'oversize '+p.name)
        out.append(p)
    return sorted(out)
def checks():
    cff=yaml.safe_load((ROOT/'CITATION.cff').read_text(encoding='utf8'))
    check(cff['title']==TITLE and cff['type']=='dataset' and 'doi' not in cff,'citation metadata')
    for name in ('README.md','README_zh.md'):
        check(TITLE in (ROOT/name).read_text(encoding='utf8'),'title '+name)
    s=keyed('screening','key',252)
    matrix=keyed('core_coding_matrix','citation_key',210)
    p=keyed('publication_artifact_alignment','key',152)
    a=keyed('artifact_availability_ledger','record_id',94)
    sc=keyed('reproducibility_scorecard','work',42)
    fam=keyed('benchmark_families','family',27)
    protocol=keyed('benchmark_performance_disclosure','protocol_id',13)
    versions=keyed('source_versions','key',4)
    teach=keyed('teaching_inputs','figure',3)
    base=keyed('entry_checks','url',401)
    context=keyed('context_only','canonical_url',5)
    check(not set(context)&set(base) and all(r['key'] in p and r['reason_excluded'] and r['license'] and r['last_verified'] for r in context.values()),'context only')
    summary=json.loads((R/'summary.json').read_text(encoding='utf8'))
    check(set(matrix)=={k for k,r in s.items()if r['origin']=='baseline'},'baseline')
    check(Counter(r['decision']for r in s.values())=={'retain':110,'supplement':42,'exclude':100},'selection')
    check(set(p)=={k for k,r in s.items()if r['decision']!='exclude'},'selection and bibliography')
    check(all(s[k]['decision']==v['decision'] and s[k]['doi']==v['registered_doi'] for k,v in matrix.items()),'baseline join')
    check(len({r['doi'].lower()for r in p.values()})==152,'duplicate DOI')
    check(all(k in p and p[k]['doi']==v['doi']and v['url'].endswith(v['version']) for k,v in versions.items()),'preprint versions')
    height=keyed('receiver_height_matrix','key',152)
    pairs=keyed('version_matches','key',54)
    perf=protocol.values()
    check(set(height)==set(p) and [int(x['number']) for x in height.values()]==list(range(1,153)),'height matrix order or keys')
    check(set(pairs)=={k for k,v in p.items() if v['author_version']},'arXiv pair keys')
    check([sum(int(x[k])for x in height.values())for k in ('local_pdf_link_scan','arxiv_html_link_scan','openalex_abstract_returned')]==[42,54,141],'discovery counts')
    check(sum(int(r['local_pdf_link_scan'])*int(r['arxiv_html_link_scan'])for r in height.values())==13,'discovery overlap')
    check(Counter((q['same_normalized_title'],q['same_normalized_family_sequence'])for q in pairs.values())==
          {('yes','yes'):46,('yes','no'):4,('no','yes'):3,('no','no'):1},'version comparisons')
    for k,r in height.items():
        w=p[k]
        check(r['doi']==w['doi'] and r['material_match']==w['match'] and r['component_ids']==w['associated_ids'],k+' height join')
        check(all(r[j]for j in ('spatial_role','information_role','survey_use','specific_contribution','support_as_cited','boundary','locations')),k+' empty inference')
        check(set(filter(None,r['protocol_ids'].split(';')))=={i['protocol_id']for i in perf if i['key']==k},k+' protocol coverage')
        if k in pairs:
            pair=pairs[k]
            check(pair['arxiv_url']==w['author_version'] and pair['cited_doi']==w['doi'] and pair['cited_registered_title']==w['title'],k+' version join')
            check(pair['arxiv_doi']=='10.48550/arXiv.'+w['author_version'].split('/')[-1] and pair['scope']==r['arxiv_match'],k+' version identifier')
    assoc=defaultdict(set)
    for e in read('relationships'):
        k,i=e['key'],e['record_id']
        check(k in p and i in a and i not in assoc[k] and e['evidence'],'relationship')
        assoc[k].add(i)
    check(sum(map(len,assoc.values()))==108 and set(sc)==set(assoc),'associations')
    check({k for ids in assoc.values() for k in ids}==set(a),'unused components')
    for key,v in p.items():
        check(v['canonical_url']=='https://doi.org/'+v['doi'] and v['doi']==s[key]['doi'] and v['title']==s[key]['title'],key)
        check(vals(v['associated_ids'])==assoc[key],key+' association')
        check(vals(v['direct_ids'])<=assoc[key],key+' primary links')
        check((v['match']=='matched')==(key in sc),key+' match')
        if key in sc:check(vals(sc[key]['material_ids'])==assoc[key]and sc[key]['result_replayed']=='no',key+' scorecard')
        if v['last_human_review']:date.fromisoformat(v['last_human_review'])
    check(sum(bool(x['direct_ids'])for x in p.values())==37,'primary')
    check(sum(any(a[i]['status']=='open' for i in ids)for ids in assoc.values())==14,'papers with a scoped grant')
    check(sum(any(a[i]['access'].startswith('public') for i in ids)for ids in assoc.values())==41,'papers listing public components')
    check(sum(bool(v['author_version'])for v in p.values())==54,'author versions')
    check(Counter(r['registry']for r in p.values())=={'Crossref':148,'DataCite':4},'registries')
    check({v['canonical_url']for v in a.values()}|{v[t]for v in p.values()for t in ['canonical_url','registry_record','author_version']if v[t]}==set(base),'frozen link coverage')

    check(all(b['result']in ('reachable','registered redirect')for b in base.values()),'frozen URL status')
    schema=json.loads((ROOT/'schemas/resource_card.schema.json').read_text(encoding='utf8'))
    jsonschema.Draft202012Validator.check_schema(schema)
    validator=jsonschema.Draft202012Validator(schema,format_checker=jsonschema.FormatChecker())
    check(len(list((R/'cards/json').glob('*.json')))==len(a),'card count')
    for k,v in a.items():
        check(v['family']in fam and v['linked_work']in p and v['paper_score_replayed']=='no',k)
        check(all(v[t]for t in ('canonical_url','version_or_commit','license','reproduction_scope','last_verified','verification_note','entry')),k)
        date.fromisoformat(v['last_verified'])
        if v['last_human_review']:date.fromisoformat(v['last_human_review'])
        record=json.loads((R/'cards/json'/(k+'.json')).read_text(encoding='utf8'))
        validator.validate(record)
        check(record['availability_status']==v['status'] and record['license']==v['license'],'card terms')
    check(len({v['canonical_url']for v in a.values()})==43,'unique release pages')
    counts=Counter(v['status']for v in a.values())
    check(counts==summary['by_status']=={'open':27,'restricted':10,'unclear-license':57},'reuse counts')
    for t,n in {'dataset':26,'code':29,'model':11,'demo':6,'evaluation-protocol':22}.items():
        sub=[r for r in a.values() if r['artifact_type']==t]
        check(len(sub)==n and Counter(v['status']for v in sub)==summary['by_type'][t],t)
        for k,v in p.items():
            check(vals(v[t])=={i for i in assoc[k] if a[i]['artifact_type']==t},t+' '+k)
    for k,r in fam.items():
        ids={i for i,v in a.items() if v['family']==k}
        check(ids==vals(r['record_ids']),k+' members')
        for field in ('trio_listed','trio_scoped_grant','weights_also_listed','all_four_scoped_grant'):
            required={'dataset','code','evaluation-protocol'}
            if field.startswith(('weights','all_four')):required.add('model')
            found={a[i]['artifact_type'] for i in ids if 'grant'not in field or a[i]['status']=='open'}
            check(str(required<=found)==r[field]and (required<=found)==(k in summary['family_tests'][field]),k+' '+field)
    check([len(summary['family_tests'][k])for k in ['trio_listed','trio_scoped_grant','weights_also_listed','all_four_scoped_grant']]==[16,4,6,2],'family totals')
    for r in protocol.values():
        k=r['key']
        check(k in p and r['doi']==p[k]['doi'] and vals(r['artifacts'])<=assoc[k],k+' protocol')
    values=read('reported_values')
    from compare_reported import validate
    validate(values,list(protocol.values()))
    check(len(values)==len({tuple(x.values())for x in values})==77,'values')
    check({r['source']for r in values}=={v['key']for v in protocol.values()},'reported works')
    check(set(teach)=={'4','6','10'}and teach['10']['status']=='restricted'and teach['6']['source']=='supplementary teaching data','example scope')
    for path,s in paths().items():
        check(path.read_text(encoding='utf8')==s,'outdated view '+path.name)
    targets=documents()
    for u in targets:hostname(u)
    links=keyed('link_check_latest','url',len(targets))
    check(set(targets)==set(links) and all(q['status']=='PASS'for q in links.values()),'public check missing or failed')
    print('152 publications, 108 associations, 94 components, 27 families, 13 protocols, 77 values, 94 valid JSON cards')
    return targets

def hygiene(targets):
    docs=files()
    refs=0
    for p in docs:
        s=p.read_text(encoding='utf-8-sig')
        check(not re.search(r'[\x00\x07\ufffd]|(?:/Users|/home|/private/tmp)/[^/ \n]+/|(?:ghp_|github_pat_)[A-Za-z0-9_]{20,}|BEGIN [A-Z ]*PRIVATE KEY|[a-z0-9_.%+-]+[@][a-z0-9.-]+\.[a-z]{2,}',s,re.I),'nonpublic content '+p.name)
        if p.suffix=='.csv':
            with p.open(newline='',encoding='utf-8-sig') as f:
                for row in csv.reader(f):
                    check(not any(x.lstrip().startswith(('=','+','@'))for x in row),'formula-like cell '+p.name)
        if p.suffix=='.md':
            for dest in re.findall(r'\]\(([^)]+)\)',s):
                if dest.startswith('https://'):
                    check(dest in targets,'uncatalogued '+dest)
                else:
                    dp=(p.parent/dest.split('#')[0]).resolve()
                    check(dp.is_relative_to(ROOT)and dp.is_file(),'broken local link: '+p.name+' → '+dest)
                refs+=1
    print('PASS:',len(docs),'text files;',refs,'Markdown links;',len(targets),'public endpoints')
if __name__=='__main__':
    hygiene(checks())
