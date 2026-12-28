"""Recompute public totals from associations, components and observation units."""
from collections import Counter, defaultdict
from height_rows import flattened, aggregate

def compute(read):
    papers = {p['key']:p for p in read('publication_artifact_alignment')}
    art = {a['record_id']:a for a in read('artifact_availability_ledger')}
    group = {r['key']:r['spatial_role'] for r in read('receiver_height_matrix')}
    ids = defaultdict(set)
    for e in read('relationships'):
        ids[e['key']].add(e['record_id'])
    direct = {k:set(filter(None, v['direct_ids'].split(';'))) for k,v in papers.items()}
    listed = {i for i,r in art.items() if r['access'].startswith('public')}
    opened = {i for i,r in art.items() if r['status']=='open'}
    def count(sets, flag):
        return sum(bool(s & flag) for s in sets)
    def breakdown(keys):
        included = [ids[k] for k in keys if ids.get(k)]
        components = sorted(set().union(*included))
        return dict(publications=len(keys), matched=len(included), listed=count(included,listed),
                    scoped=count(included,opened),components=len(components),
                    by_type=Counter(art[i]['artifact_type'] for i in components),
                    by_status=Counter(art[i]['status'] for i in components))
    families = read('benchmark_families')
    tests = {}
    for name in ('trio_listed','trio_scoped_grant','weights_also_listed','all_four_scoped_grant'):
        required={'dataset','code','evaluation-protocol'}
        if name.startswith(('weights','all_four')):required.add('model')
        tests[name]=[]
        for f in families:
            matching={r['artifact_type'] for r in art.values() if r['family']==f['family']
                      and ('grant' not in name or r['status']=='open')}
            if required <= matching:tests[name].append(f['family'])
    rows = flattened(read)
    counts = aggregate(rows)
    by_group = {g:breakdown([k for k in papers if (group[k] if group[k] in ('receiver','planar') else 'other')==g])
                for g in ('planar','receiver','other')}
    scores = [r for r in rows if r['height_m'] and not r['outcome'].startswith('service ')]
    entry={a['canonical_url']for a in art.values()}
    paper={v[t] for v in papers.values() for t in ('canonical_url','registry_record','author_version') if v[t]}
    return dict(works=len(papers),registry=Counter(v['registry']for v in papers.values()),
                paper_link_checks=len(paper),arxiv_records=len(read('version_matches')),
                matched=len(ids),unverified=len(papers)-len(ids),direct=sum(map(bool,direct.values())),
                with_public_listing=count(ids.values(),listed),with_scoped_grant=count(ids.values(),opened),
                directly_listed=count(direct.values(),listed),materials=len(art),entry_urls=len(entry),
                shared_paper_entry_urls=len(entry & paper),unique_entries=len(entry | paper),
                by_type={t:Counter(r['status']for r in art.values() if r['artifact_type']==t)
                         for t in ('dataset','code','model','demo','evaluation-protocol')},
                by_status=Counter(a['status'] for a in art.values()),families=len(families),
                edges=sum(map(len,ids.values())),family_tests=tests,
                protocols=len(read('benchmark_performance_disclosure')),values=len(rows),
                quantitative_studies=len({r['key']for r in rows}),coverage_values=sum(x['coverage_rows']for x in counts),
                outage_values=sum(x['outage_rows'] for x in counts),
                unassigned_values=sum(not r['height_m']for r in rows),
                calibration_diagnostics=len(read('calibration')),height_specific=len(scores),
                height_studies=len({r['key'] for r in scores}),height_outcomes=Counter(r['outcome'] for r in scores),
                height_terms=Counter(r['linked_terms']for r in scores),
                experiment_facets=len(read('height_evidence')),experiment_works=len({r['key']for r in read('height_evidence')}),
                spatial_comparison=by_group)

if __name__=='__main__':
    import json
    from render_index import read
    print(json.dumps(compute(read),indent=2,ensure_ascii=False))
