"""Build navigable views of the frozen CSV records. Run --check to detect drift."""
from pathlib import Path
from collections import defaultdict
import argparse, csv, json

ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'resources'
def read(name):
    with (R/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def md(t):
    return str(t).replace('|',r'\|').replace('\n',' ').replace('$^{2}$','²')
def tbl(columns,rows):
    return '\n'.join([' | '.join(columns.split('|')),'|'.join(['---']*len(columns.split('|')))]+[' | '.join(md(v) for v in row)for row in rows])
def link(c,u):return '['+c+']('+u+')'
def aurl(r):return link(r['record_id'],r['canonical_url'])
def short(s):return s[:10] if len(s)==40 else s
def parts(s):return [v for v in s.split(';') if v]
def pretty(vals):return ', '.join(vals) or 'unverified'
def hyperlink_work(k):return link(k,pub[k]['canonical_url'])
def support(r):
    out={k:'unverified' for k in ('dataset','code','pretrained_models','demo_or_app','fixed_splits','license_or_provenance','downstream_scripts')}
    a=r['artifact_type']
    if a in ('dataset','code'):out[a]='partial' if r['access']=='contact' else 'linked'
    if a=='model':out['pretrained_models']='request-based' if r['access']=='contact' else 'partial'
    if a=='demo':out['demo_or_app']='linked'
    if a=='evaluation-protocol':out['downstream_scripts']='partial'
    if r['record_id'] in ('RUN-E','R2-E','RMM-E','RMM-D','UNI-E','UJI-E'):out['fixed_splits']='partial'
    out['license_or_provenance']='strong' if r['status']=='open' else ('unknown' if r['status']=='unclear-license' else 'partial')
    return out

TAGS={
'Agile5G':('agile5g','RSRP','height-aware-3D low-altitude outdoor'),
'MacaoPIFE':('macaopife','RSRP','height-aware-3D low-altitude outdoor'),
'AERPAW':('aerpaw','RSRP spectrum','height-aware-3D low-altitude outdoor'),
'TripleLTE':('triplelte','RSRP pathloss','height-aware-3D low-altitude outdoor'),
'Kite':('kite','spectrum','low-altitude outdoor'),
'Active5G':('active5g','RSS REM','2D outdoor'),
'PMNet':('pmnet','pathloss','2D outdoor'),
'DeepSC':('deepsc','spectrum REM','2D multiband'),
'SpatialSpectral':('spatialspectral','spectrum REM','2D multiband'),
'BeamGeo':('beamgeo','beam CKM','2D outdoor'),
'HDLC':('hdlc','RSS','indoor'),
'UJI':('uji','RSS','2D indoor'),
'UAVSem':('uavsem','pathloss','height-aware-3D outdoor'),
'Mix':('radio3dmix','RSS','volumetric-3D outdoor'),
'Seer':('radiomapseer','pathloss','2D outdoor'),
'DeepAE':('completion','spectrum REM','2D multiband'),
'DeepREM':('deeprem','RSRP REM','2D outdoor'),
'SpectrumNet':('spectrumnet','RSS spectrum','height-aware-3D outdoor multiband'),
'UrbanRadio3D':('urbanradio3d','pathloss delay','height-aware-3D outdoor'),
'R2Net':('3dirm3200','pathloss','volumetric-3D indoor'),
'GridFree':('gridfree','RSS REM','2D'),
'Berlin':('berlin','pathloss','2D outdoor'),
'LACN':('lacn','RSRP SINR','low-altitude outdoor'),
'LAIN':('lain','RSS','height-aware-3D low-altitude'),
'Motion':('radiomapmotion','REM','dynamic'),
'Challenge3D':('challenge3d','pathloss','2D outdoor'),
'BRATLab':('multiband','RSS REM','multiband outdoor'),
'IndoorPL':('indoorpl','pathloss','2D indoor'),
'Shanghai':('shanghai','pathloss','low-altitude outdoor'),
'RF3DGS':('rf3dgs','spectrum angle','height-aware-3D'),
'WRFGS':('wrfgs','spectrum angle','dynamic'),
'AirSite':('airsite','task-utility CKM','low-altitude outdoor')}
def card(r):
    k=r['linked_work']
    f=families[r['family']]
    slug,target,dims=TAGS[r['family']]
    if r['record_id'] in {'R2-ML','R2-MO','MIX-M'}:dims='2D outdoor'
    if r['record_id']=='R2-C':dims='2D outdoor volumetric-3D indoor'
    out={n:r[n] for n in ('record_id','family','linked_work','entry','canonical_url','license','version_or_commit',
                      'last_verified','verification_method','reproduction_scope','verification_note','access','paper_score_replayed','http_checked_utc')}
    out.update(name=r['resource']+' / '+r['entry'],resource_type=[r['artifact_type']],publication_category='preprint' if pub[k]['registry']=='DataCite' else 'published',
        map_target=target.split(),dimensionality=dims.split(),artifact_support=support(r),availability_status=r['status'],
        recommended_use=r['reproduction_scope'],caveat=f['limitation'],http_status=int(r['http_status']),last_human_review=r['last_human_review'] or None)
    return out
pub={r['key']:r for r in read('publication_artifact_alignment')}
art={r['record_id']:r for r in read('artifact_availability_ledger')}
families={r['family']:r for r in read('benchmark_families')}
bytype={'dataset':'datasets','code':'code','model':'models','demo':'demos','evaluation-protocol':'protocols'}
def famlink(f):return link(f,'cards/'+TAGS[f][0]+'.md')
def paths():
    files={}
    def emit(name,s):files[R/name]=s.strip()+'\n'
    for k,v in art.items():emit('cards/json/'+k+'.json',json.dumps(card(v),ensure_ascii=False,indent=2))
    pview=[]
    for k,r in sorted(pub.items(),key=lambda item:(item[1]['role'],item[1]['title'])):
        pview.append([r['role'],link(r['title'],r['canonical_url']),k,link('arXiv',r['author_version']) if r['author_version'] else '—',
                      pretty(aurl(art[i])for i in parts(r['associated_ids'])) if r['associated_ids'] else 'unverified'])
    emit('papers.md','# Publications and preprints\n\n[Receiver height](height_tests.md) · [Version checks](version_matches.csv) · [Download all records](publication_artifact_alignment.csv) · [Association types](relationships.csv)\n\nTitles link to DOI resolvers. An author version can differ from the journal paper. “Unverified” refers only to the search recorded here.\n\n'+tbl('Role|Publication|Key|Version|Associated components',pview))

    listing=[]
    for key,f in families.items():
        slug=TAGS[key][0]
        group=[art[i] for i in parts(f['record_ids'])]
        listing.append([link(f['name'],slug+'.md'),f['support'],len(group),f['test']])
        rows=[]
        for r in group:
            rows.append([aurl(r),r['artifact_type'],hyperlink_work(r['linked_work']),r['entry'],r['status'],r['license'],short(r['version_or_commit']),link('JSON','json/'+r['record_id']+'.json')])
        blocks=['# '+f['name'],'[Browse families](README.md) · [Status definitions](../open_artifact_taxonomy.md)',
            '**Receiver support.** '+f['support']+'.','**Group by.** '+f['group_key']+'.','**Test.** '+f['test']+'.','**Limit.** '+f['limitation'].rstrip('.')+'.',
            tbl('Source|Component|Study|Entry|Status|Terms|Revision|Detail',rows),'## What the records establish']
        for r in group:
            blocks.append('**'+r['record_id']+'** ('+r['access']+'). '+r['reproduction_scope'].rstrip('.')+'. '+r['verification_note'].rstrip('.')+'.')
        blocks.append('Dates are UTC. Source inspection: '+', '.join(sorted({r['last_verified']for r in group}))+'. The JSON entries record human-review dates separately. No paper score has been replayed.')
        emit('cards/'+slug+'.md','\n\n'.join(blocks))
    emit('cards/README.md','# Benchmark families\n\nSelect a family for original entry points and component-specific JSON records. These 32 rows group related tasks. A listed family does not establish a successful rerun.\n\n'+tbl('Family|Support|Entries|Check to perform',listing)+'\n\n[RadioLAM](radiolam.md) · [REM-Net+](remnetplus.md) · [Measured UAV study](urban_3d_gpr_measurement.md)')
    for t,slug in bytype.items():
        group=[r for r in art.values() if r['artifact_type']==t]
        title={'dataset':'Datasets','code':'Code','model':'Models and trained states','demo':'Local demonstrations','evaluation-protocol':'Evaluation procedures'}[t]
        view=[[aurl(r),famlink(r['family']),r['entry'],r['status'],r['license'],r['reproduction_scope'],link('JSON','cards/json/'+r['record_id']+'.json')] for r in group]
        emit(slug+'.md','# '+title+' ('+str(len(group))+')\n\n[Status guide](open_artifact_taxonomy.md) · [Complete ledger](artifact_availability_ledger.csv)\n\nClick the ID for the upstream entry, the family for its context and JSON for the version, review record and limits.\n\n'+tbl('Source|Family|Entry|Status|Terms|Scope|Detail',view))
    v=read('benchmark_performance_disclosure')
    rows=[[r['protocol_id'],hyperlink_work(r['key']),r['locator'],r['observations'],r['scoring'],r['limits']]for r in v]
    emit('benchmark_result_card_ledger.md','# Within-study comparisons\n\n[22 protocols](benchmark_performance_disclosure.csv) · [100 transcribed entries](reported_values.csv) · [Author versions](source_versions.csv)\n\nMatch the source key and table, task and setting. A protocol may cover several rows. Values retain the source scale. These are published or preprint comparisons, not independent model replays. Do not rank across different masks, cities, normalization or route weights.\n\n'+tbl('Protocol|Work|Locator|Inputs|Score|Limit',rows))
    height=read('receiver_height_matrix')
    groups={
        'receiver':'Measurements and estimates at different receiver heights',
        'continuous':'Queries at continuous coordinates',
        'floor':'Transfer between floors',
        'route':'Tracks, flight paths and communication decisions',
        'planar':'Estimation on a receiver plane',
        'indoor':'Indoor maps, localization and room layouts',
        'scene':'Buildings, propagation and environmental features',
        'transmitter':'Changes in the transmitter location or height',
        'directional':'Directions, multipath and radio fields',
        'other-axis':'Other axes such as time and frequency',
        'background':'Surveys, statistics and supporting concepts'}
    entries=['# Where does height enter the study?',
        '[Full matrix](receiver_height_matrix.csv) · [Version checks](version_matches.csv) · [Protocol IDs](benchmark_result_card_ledger.md) · [Data dictionary](artifact_index.md)',
        'Start with the receiver. A new transmitter site, a 3D building model and an unseen receiver height call for different tests. The groups describe the use of each reference in this survey. They are neither a ranking nor a claim about every experiment in the article.',
        'Reference numbers and locations refer to the anonymous v0.4.0 survey. See the [number crosswalk](reference_crosswalk.csv) and [16-paper audit](extension_audit.csv). The key and DOI remain usable if references move. A dash in the protocol column means no tabulated comparison was extracted for this study.']
    for group,title in groups.items():
        group_rows=[r for r in height if r['spatial_role']==group]
        entries.append('## '+title+' ('+str(len(group_rows))+')')
        rows=[]
        for r in group_rows:
            rows.append([link('Ref. '+r['number'],pub[r['key']]['canonical_url']),r['information_role'],
                        r['specific_contribution'],r['support_as_cited'],r['boundary'],r['protocol_ids'].replace(';',', ') or '—'])
        entries.append(tbl('Paper|Input or role|Point used here|Spatial support|Interpretation limit|Protocol',rows))
    emit('height_tests.md','\n\n'.join(entries))
    from height_rows import views
    for name,body in views(read).items():files[R/name]=body
    from summarize import compute
    emit('summary.json',json.dumps(compute(read),indent=2,ensure_ascii=False))
    return files
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--check',action='store_true')
    opt=p.parse_args()
    out=paths()
    if opt.check:
        bad=[p.name for p,s in out.items() if not p.exists() or p.read_text(encoding='utf8')!=s]
        if bad:raise SystemExit('Stale view(s): '+', '.join(bad))
    else:
        for path,s in out.items():
            path.parent.mkdir(exist_ok=True,parents=True)
            path.write_text(s,encoding='utf8',newline='\n')
    print('Current index views:',len(out))
