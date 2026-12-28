"""Join the paper, protocol and value ledgers; do not treat arbitrary numeric axes as heights."""
import csv,io
from decimal import Decimal as D
from collections import Counter
from pathlib import Path

BANDS=['ground reference','lower','middle','upper']
def band(x,terrestrial=False):
    h=D(str(x))
    if not 0<=h<=600: raise ValueError(x)
    if terrestrial:return 'ground reference'
    return 'lower' if h<120 else 'middle' if h<300 else 'upper'
def flattened(read):
    papers={i['key']:i for i in read('publication_artifact_alignment')}
    experiments=read('height_evidence')
    proto={x['protocol_id']:x for x in read('benchmark_performance_disclosure')}
    components={x['record_id']:x for x in read('artifact_availability_ledger')}
    by={}
    for exp in experiments:
        assert exp['doi']==papers[exp['key']]['doi']
        for k in filter(None,exp['protocols'].split(';')):
            assert k not in by
            by[k]=exp
    rows=[]
    for n,r in enumerate(read('reported_values'),start=1):
        k=r['protocol_id'];b=by.get(k,{})
        level=k in {'SN-H','LAM-ABL','LAM-100','BD','XL-I','XL-R','GZ','MAC','OUT','CN-35'} or (k=='TR' and r['metric']=='PSNR gain')
        group='service outage' if k=='OUT' else 'service coverage' if k=='CN-35' else ('relative PSNR gain' if r['metric']=='PSNR gain' else ('SSIM' if r['metric']=='SSIM' else 'prediction error'))
        h=r['axis'] if level else ''
        if level:
            assert b['key']==r['source'] and h in b['illustrated_levels_m'].split(';')
        category=band(h,k in ('SN-H','LAM-ABL') and h=='1.5') if level else 'not assigned'
        pub=papers[r['source']]
        ids=proto[k]['artifacts']
        matched=[components[x] for x in ids.split(';') if x]
        flags=sorted(set(x['status'] for x in matched))
        # Unmatched describes the protocol join, never a license inferred for a missing file.
        term=flags[0] if len(flags)==1 else 'mixed' if flags else 'unmatched'
        rows.append(dict(value_id='R%03d'%n,experiment=b.get('experiment',''),key=r['source'],doi=pub['doi'],
                 source_status='preprint' if pub['category']=='arXiv record' else 'published',
                 protocol=k,height_m=h,band=category,vertical_datum=b.get('vertical_datum','') if level else '',
                 outcome=group,method=r['method'],task=r['task'],condition=r['condition'],source_axis=r['axis'],
                 metric=r['metric'],units=r['units'],score=r['score'],locator=r['locator'],used_in=r['used_in'],
                 protocol_components=ids,linked_terms=term,
                 scoped_open_components=';'.join(x['record_id']for x in matched if x['status']=='open'),
                 original_score_replayed='no'))
    return rows

def aggregate(rows):
    keep=[r for r in rows if r['height_m']]
    out=[]
    for b in BANDS:
        s=[r for r in keep if r['band']==b]
        c=Counter(r['outcome'] for r in s)
        model=[r for r in s if not r['outcome'].startswith('service ')]
        works=sorted({r['key']for r in model})
        terms=Counter(r['linked_terms']for r in model)
        out.append(dict(band=b,prediction_error_rows=c['prediction error'],ssim_rows=c['SSIM'],
           relative_psnr_rows=c['relative PSNR gain'],service_rows=c['service coverage']+c['service outage'],coverage_rows=c['service coverage'],outage_rows=c['service outage'],estimation_rows=len(model),
           estimation_works=len(works),only_open=terms['open'],only_unclear=terms['unclear-license'],
           only_restricted=terms['restricted'],mixed_terms=terms['mixed'],unmatched=terms['unmatched'],estimation_keys=';'.join(works),
           reported_levels_m=';'.join(sorted({r['height_m']for r in model},key=D))))
    return out

def csvtext(rows):
    f=io.StringIO(newline='')
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader();w.writerows(rows)
    return f.getvalue()
def views(read):
    rows=flattened(read);agg=aggregate(rows)
    ev=read('height_evidence')
    md=['# Receiver height: from flight levels to reported errors',
        '[Study by study](height_tests.md) · [Selected experiments](height_evidence.csv) · [All numeric rows](height_results.csv) · [Count table](height_counts.csv) · [Dataset terms](dataset_terms.csv)',
        'The bands follow the deployment ranges in T/SHV2X 5–2025, Sec. 7.2.3 and Table 8. They serve as reporting intervals, not airspace rules or propagation boundaries. Use local height above ground (AGL) when documented. The ledger preserves simulated, reported, nominal, station-relative and take-off heights separately. A nominal bin is a reading aid, not proof of local AGL. Only explicitly identified terrestrial reference planes are separated from the lower band. The focal range ends at 600 m.',
        '## What was reported separately by height?',
        'Interval | Error | SSIM | PSNR gain | Estimation works | Coverage | Outage',
        '--- | ---: | ---: | ---: | ---: | ---: | ---:']
    for m,n in zip(agg,['Terrestrial reference (1.5 m)','Lower [0, 120) m','Middle [120, 300) m','Upper [300, 600] m']):
        md.append(' | '.join(map(str,[n,m['prediction_error_rows'],m['ssim_rows'],m['relative_psnr_rows'],m['estimation_works'],m['coverage_rows'],m['outage_rows']])))
    md+=['','One row is one transcribed value. A study may supply many rows and appear in several intervals. The work counts cannot be summed. The denominator is a selection of comparisons, not all experiments in the cited literature. The paper-level index covers all cited records.',
        'Of 100 rows, 56 describe height-specific estimation, six give service coverage and two give simulated outage. The other 36 have no separate height assignment here. The 56 include 53 error values, two SSIM values and one relative PSNR gain. The latter is a preprint comparison at nominal 400 m. It is not an absolute prediction error. The two SSIM rows occur at 108 and 200 m.',
        'Only SN-H, LAM-ABL, LAM-100, BD, XL-I, XL-R, GZ, MAC, OUT, CN-35 and the explicit 400 m contrast in TR use a height axis here. For example, the 10 in RD3 denotes a sampling condition, not 10 m.',
        '## What did the aircraft or simulator actually sample?',
        'The following examples were selected to contrast acquisition, fitting, evaluation and communication use. Each line is a distinct experiment or source facet. Missing entries are unconfirmed or inapplicable. Numeric level lists in the CSV are selected discrete levels only; ranges appear in the source-support text. A plotted plane does not establish measured support or a separate score.',
        'Experiment | Receiver support | Test information | Query or observation | Limit',
        '--- | --- | --- | --- | ---']
    for x in ev:
        link='['+x['experiment']+']('+x['version_url']+')'
        md.append(' | '.join([link,x['source_support'],x['test_information'],x['test_or_query'],x['evidence_limit']]))
    md+=['','See [protocol descriptions](benchmark_performance_disclosure.csv), [components](artifact_availability_ledger.csv) and [the replay guide](../tutorials/reproducibility_protocol.md).']
    md += ['','## Which materials are linked to those 56 estimation values?', '',
           'Interval | Values | All linked terms open | All unclear | All restricted | Mixed terms | No match',
           '--- | ---: | ---: | ---: | ---: | ---: | ---:']
    fields=['estimation_rows','only_open','only_unclear','only_restricted','mixed_terms','unmatched']
    for m in agg:
        md.append(' | '.join([m['band']]+[str(m[f]) for f in fields]))
    md+=[' | '.join(['Total']+[str(sum(m[f] for m in agg))for f in fields]),'',
         'The join uses the material IDs of each protocol, not every component in a benchmark family. The 39 SpectrumNet and 10 BDFlow values link only to items whose terms are unclear. Four results from Li et al. have no matched material in this index. The two 120 m Macao errors link to data available by request. The 400 m gain links to two restricted datasets. No status implies that a score was independently reproduced. An unmatched record does not rule out another release. Check the original provider for current terms.',
         '', 'The 56 rows represent six studies. Components and experiments repeat across rows. For example, AIR-IQ has an explicit grant, but the two TransfoREM values here pool test heights and do not contribute to the 56. The 16 signed differences in [Figure 7d](calibration.csv) are calibration diagnostics outside the 100 comparisons. The complete publication and component counts use separate denominators.']
    return {'height_results.csv':csvtext(rows),'height_counts.csv':csvtext(agg),'receiver_bands.md':'\n\n'.join(md[:4])+'\n\n'+'\n'.join(md[4:10])+'\n\n'+'\n\n'.join(md[11:16])+'\n\n'+'\n'.join(md[16:])+'\n'}
