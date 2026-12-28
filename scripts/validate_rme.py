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
    s=keyed('screening','key',282)
    matrix=keyed('core_coding_matrix','citation_key',210)
    p=keyed('publication_artifact_alignment','key',182)
    a=keyed('artifact_availability_ledger','record_id',113)
    sc=keyed('reproducibility_scorecard','work',52)
    fam=keyed('benchmark_families','family',32)
    protocol=keyed('benchmark_performance_disclosure','protocol_id',22)
    versions=keyed('source_versions','key',19)
    teach=keyed('teaching_inputs','figure',3)
    base=keyed('entry_checks','url',490)
    context=keyed('context_only','canonical_url',5)
    check(not set(context)&set(base) and all(r['key'] in p and r['reason_excluded'] and r['license'] and r['last_verified'] for r in context.values()),'context only')
    summary=json.loads((R/'summary.json').read_text(encoding='utf8'))
    check(set(matrix)=={k for k,r in s.items()if r['origin']=='baseline'},'baseline')
    check(Counter(r['decision']for r in s.values())=={'retain':110,'supplement':72,'exclude':100},'selection')
    check(set(p)=={k for k,r in s.items()if r['decision']!='exclude'},'selection and bibliography')
    check(all(s[k]['decision']==v['decision'] and s[k]['doi']==v['registered_doi'] for k,v in matrix.items()),'baseline join')
    check(len({r['doi'].lower()for r in p.values()})==182,'duplicate DOI')
    check(all(k in p and p[k]['doi']==v['doi']and v['url'].endswith(v['version']) for k,v in versions.items()),'preprint versions')
    height=keyed('receiver_height_matrix','key',182)
    pairs=keyed('version_matches','key',68)
    perf=protocol.values()
    check(set(height)==set(p) and [int(x['number']) for x in height.values()]==list(range(1,183)),'height matrix order or keys')
    check(set(pairs)=={k for k,v in p.items() if v['author_version']},'arXiv pair keys')
    check([sum(int(x[k])for x in height.values())for k in ('local_pdf_link_scan','arxiv_html_link_scan','openalex_abstract_returned')]==[61,54,141],'discovery counts')
    check(sum(int(r['local_pdf_link_scan'])*int(r['arxiv_html_link_scan'])for r in height.values())==13,'discovery overlap')
    check(Counter((q['same_normalized_title'],q['same_normalized_family_sequence'])for q in pairs.values())==
          {('yes','yes'):57,('yes','no'):7,('no','yes'):3,('no','no'):1},'version comparisons')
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
    check(sum(map(len,assoc.values()))==143 and set(sc)==set(assoc),'associations')
    check({k for ids in assoc.values() for k in ids}==set(a),'unused components')
    for key,v in p.items():
        check(v['canonical_url']=='https://doi.org/'+v['doi'] and v['doi']==s[key]['doi'] and v['title']==s[key]['title'],key)
        check(vals(v['associated_ids'])==assoc[key],key+' association')
        check(vals(v['direct_ids'])<=assoc[key],key+' primary links')
        check((v['match']=='matched')==(key in sc),key+' match')
        if key in sc:check(vals(sc[key]['material_ids'])==assoc[key]and sc[key]['result_replayed']=='no',key+' scorecard')
        if v['last_human_review']:date.fromisoformat(v['last_human_review'])
    check(sum(bool(x['direct_ids'])for x in p.values())==44,'primary')
    check(sum(any(a[i]['status']=='open' for i in ids)for ids in assoc.values())==23,'papers with a scoped grant')
    check(sum(any(a[i]['access'].startswith('public') for i in ids)for ids in assoc.values())==50,'papers listing public components')
    check(sum(bool(v['author_version'])for v in p.values())==68,'author versions')
    check(Counter(r['registry']for r in p.values())=={'Crossref':171,'DataCite':6,'ISTIC':1,'Handle':4},'registries')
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
    check(len({v['canonical_url']for v in a.values()})==59,'unique release pages')
    counts=Counter(v['status']for v in a.values())
    check(counts==summary['by_status']=={'open':41,'restricted':12,'unclear-license':60},'reuse counts')
    for t,n in {'dataset':39,'code':33,'model':12,'demo':6,'evaluation-protocol':23}.items():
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
    check([len(summary['family_tests'][k])for k in ['trio_listed','trio_scoped_grant','weights_also_listed','all_four_scoped_grant']]==[17,5,6,2],'family totals')
    for r in protocol.values():
        k=r['key']
        check(k in p and r['doi']==p[k]['doi'] and vals(r['artifacts'])<=assoc[k],k+' protocol')
    values=read('reported_values')
    from compare_reported import validate
    validate(values,list(protocol.values()))
    check(len(values)==len({tuple(x.values())for x in values})==100,'values')
    check({r['source']for r in values}=={v['key']for v in protocol.values()},'reported works')
    check(set(teach)=={'4','6','11'}and teach['11']['status']=='restricted'and teach['6']['source']=='supplementary teaching data','example scope')
    from height_rows import aggregate,flattened,band
    all_rows=flattened(read)
    ranges=aggregate(all_rows)
    scored=[r for r in all_rows if r['height_m'] and not r['outcome'].startswith('service ')]
    check(len(scored)==56 and len({r['key'] for r in scored})==6,'height-specific estimates')
    check(Counter(r['linked_terms'] for r in scored)=={'unclear-license':49,'unmatched':4,'restricted':3},'estimate-linked terms')
    check([(r['only_unclear'],r['only_restricted'],r['unmatched']) for r in ranges]==[(8,0,0),(30,0,0),(11,2,4),(0,1,0)],'interval by terms')
    for r in all_rows:
        m=vals(protocol[r['protocol']]['artifacts'])
        check(vals(r['protocol_components'])==m and vals(r['scoped_open_components'])=={k for k in m if a[k]['status']=='open'},'row to materials')
        check(r['original_score_replayed']=='no','score scope')
    check([band(x)for x in [0,119.99,120,299.99,300,600]]==['lower','lower','middle','middle','upper','upper'],'endpoints')
    check([(i['prediction_error_rows'],i['ssim_rows'],i['relative_psnr_rows'],i['service_rows'],i['estimation_works'])for i in ranges]==
          [(8,0,0,0,2),(29,1,0,2,3),(16,1,0,4,5),(0,0,1,2,1)],'bands')
    check(summary['protocols']==len(protocol) and summary['values']==len(values) and summary['coverage_values']==6,'scope counts')
    check(summary['works']==len(p) and summary['matched']==len(sc) and summary['materials']==len(a) and summary['families']==len(fam),'summary')
    for n,expected in {'planar':(25,8,8,3,21),'receiver':(48,15,13,7,24),'other':(109,29,29,13,75)}.items():
        members={k for k,r in height.items()if (r['spatial_role'] if r['spatial_role']in ('planar','receiver') else 'other')==n}
        matched=members&set(sc)
        ids={i for k in matched for i in assoc[k]}
        actual=len(members),len(matched),sum(any(a[i]['access'].startswith('public')for i in assoc[k])for k in matched),sum(bool(sc[k]['scoped_grant_ids'])for k in matched),len(ids)
        g=summary['spatial_comparison'][n]
        check(actual==expected==tuple(g[j]for j in ('publications','matched','listed','scoped','components')),'group '+n)
        check(Counter(a[i]['status']for i in ids)==g['by_status']and Counter(a[i]['artifact_type']for i in ids)==g['by_type'],'components '+n)
    test=keyed('height_evidence','experiment',42)
    check(len({r['key']for r in test.values()})==36,'study facets')
    for x in test.values():
        k=x['key']
        check(x['doi']==p[k]['doi'] and vals(x['component_ids'])<=assoc[k] and x['evidence_limit'],'evidence links '+k)
        check(all(protocol[i]['key']==k for i in vals(x['protocols'])),'protocol join '+k)
        check(x['vertical_datum'] in {'AGL','take-off','nominal','reported','simulated','station-relative'},'height label '+k)
        check(x['version_url'] in documents(),'source link '+k)
    for k,r in keyed('dataset_terms','record_id',11).items():
        check(r['rights']==a[k]['license'] and a[k]['canonical_url']=='https://doi.org/'+r['dataset_doi'] and r['registry_url'].endswith(r['dataset_doi']),'dataset terms '+k)
    extra=keyed('extension_audit','key',16)
    xwalk=keyed('reference_crosswalk','key',182)
    check(set(xwalk)==set(p) and {k for k,r in xwalk.items() if not r['v030_number']}==set(extra),'reference batches')
    check({int(r['v030_number']) for r in xwalk.values() if r['v030_number']}==set(range(1,167)),'old references')
    for k,x in xwalk.items():
        check((x['reference'],x['place'],x['doi'].casefold())==(height[k]['number'],height[k]['locations'],p[k]['doi'].casefold()),'reference '+k)
    for k,r in extra.items():
        check(r['reference']==xwalk[k]['reference'] and r['doi']==p[k]['doi'] and r['evidence_url'] in documents(),k+' evidence')
        check(all(r[t]==(p[k][t] or 'unverified')for t in ('dataset','code','model','demo','evaluation-protocol')),k+' material assignment')
    check(set(extra)&set(sc)=={'PIFE','Agile','AirAntenna'},'new associations')
    check(a['PIFE-D']['access']=='contact' and a['AGILE-D']['status']=='open' and
          all(a[i]['status']=='unclear-license' for i in ['AIR-PC','AIR-IQC']),'data vs software terms')
    cal=read('calibration')
    check(len(cal)==16 and all(x['key']=='TowerSINR' and x['doi']==p['TowerSINR']['doi'] and x['used_in']=='Figure 7d'for x in cal),'calibration provenance')
    check([(int(x['height_m']),int(x['radius_m']))for x in cal]==[(h,r) for h in (100,200,300,500)for r in (100,500,800,1200)],'exclude disputed radius')
    check([x['signed_difference_dB']for x in cal]=='-3.40 -3.40 0.40 -0.05 -0.09 3.90 -3.00 -0.10 1.50 -0.70 0.10 -0.40 0.30 1.00 0.09 -0.90'.split(),'signed Table 2 values')
    check(summary['directly_listed']==42 and summary['outage_values']==2 and summary['unassigned_values']==36,'scope')
    check(all(r['last_verified'] and r['assessment']for r in extra.values()),'audit details')
    for path,s in paths().items():
        check(path.read_text(encoding='utf8')==s,'outdated view '+path.name)
    targets=documents()
    for u in targets:hostname(u)
    links=keyed('link_check_latest','url',len(targets))
    check(set(targets)==set(links) and all(q['status']=='PASS'for q in links.values()),'public check missing or failed')
    print('182 publications, 143 associations, 113 components, 32 families, 22 protocols, 100 values, 113 valid JSON cards')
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
