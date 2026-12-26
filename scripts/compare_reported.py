"""Trace the survey's numerical comparisons to transcribed rows, without fitting a model."""
from collections import Counter
from decimal import Decimal as D
import csv
from pathlib import Path

def read(folder,stem):
    with (folder/(stem+'.csv')).open(encoding='utf-8-sig',newline='')as f:
        return list(csv.DictReader(f))

def validate(rows,protocols):
    def need(check,why):
        if not check:raise ValueError(why)
    expected={'IST':5,'SN-H':12,'SN-T':4,'SN-F':4,'LAM-100':3,'LAM-ABL':24,
              'RD3':2,'R2-IN':2,'R2-OUT':2,'GP':4,'BD':10,'TS':3,'TR':2}
    by={p['protocol_id']:p for p in protocols}
    need(set(by)==set(expected) and Counter(r['protocol_id']for r in rows)==expected,'protocol membership')
    need(Counter(r['used_in']for r in rows)=={'Figure 8a':12,'Figure 8b':8,'Figure 9':24,
         'Table VII':12,'Section IV-C':4,'Section IV-E':4,'Section V-D':13},'destination counts')
    for r in rows:
        pid=r['protocol_id']
        source=by[pid]
        need(r['source']==source['key'] and D(r['score']).is_finite(),pid+' source')
        if pid=='SN-T':
            need(r['locator'] in {'Table VII p.895','Table VIII p.896'},pid+' source locator')
        else:need(r['locator']==source['locator'],pid+' source locator')
    def score(pid,**criteria):
        vals=[D(r['score'])for r in rows if r['protocol_id']==pid and all(r[k]==v for k,v in criteria.items())]
        need(len(vals)==1,'Ambiguous comparison '+pid+' '+str(criteria))
        return vals[0]
    for method in ('UNet','CBAM','Swin-UNet','Interpolation'):
        lo,mid,hi=[score('SN-H',axis=h,method=method)for h in ('1.5','30','200')]
        need(lo>mid>hi,method+' plane comparison')
    bd=[score('BD',axis=str(h),metric='power MAE') for h in (8,28,48,68,88,108,150,200)]
    need(bd[5]<bd[6]<bd[4] and bd[7]>max(bd[:6]),'BD power MAE')
    need(score('BD',axis='108',metric='SSIM')<score('BD',axis='200',metric='SSIM'),'BD SSIM')
    results=[]
    for area,sgn,off,on in (('dense urban',1,'0.8','9.8'),('ordinary urban',1,'0.3','10.6'),
                            ('suburban',-1,'0.9','3.2'),('rural',-1,'2.9','3.2')):
        def mse(h,c='Both'):return score('LAM-ABL',task=area,axis=h,condition=c)
        need((mse('30')-mse('1.5'))*sgn>0 and mse('200')<min(mse('30'),mse('1.5')),area+' plane order')
        without=(mse('30','No projection or election')-mse('30','Election only'))*1000
        with_proj=(mse('30','Projection only')-mse('30'))*1000
        need((without,with_proj)==(D(off),D(on)),area+' ablation')
        results.append((area,without,with_proj))
    return results

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    folder=root/'resources' if (root/'resources').exists() else root/'audit'
    pairs=validate(read(folder,'reported_values'),read(folder,'benchmark_performance_disclosure'))
    print('77 transcribed values, 13 protocols. Fig. 9(b), 1000 x reduction in MSE')
    print('Condition, no projection, projection')
    for area,x,y in pairs:print(f'{area}, {x:.1f}, {y:.1f}')
    print('Checks internal arithmetic and source joins only. No numerical model replay.')
