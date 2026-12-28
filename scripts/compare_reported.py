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
              'RD3':2,'R2-IN':2,'R2-OUT':2,'GP':4,'BD':10,'TS':3,'TR':5,'MAC':2,'OUT':2,'PARK':1,'TF-A':2,'XL-I':1,'XL-R':2,'HU':3,'CN-35':6,'GZ':1}
    by={p['protocol_id']:p for p in protocols}
    need(set(by)==set(expected) and Counter(r['protocol_id']for r in rows)==expected,'protocol membership')
    need(Counter(r['used_in']for r in rows)=={'Figure 9a':12,'Figure 9b':8,'Figure 10':24,
         'Table IX':12,'Section IV-C':4,'Section IV-E':4,'Section VI-D':13,
         'Figure 7a':6,'Figure 7b':3,'Figure 7c':3,'Section V-B':2,'Section V-C':5,'Section V-D':4},'destination counts')
    for r in rows:
        pid=r['protocol_id']
        source=by[pid]
        need(r['source']==source['key'] and D(r['score']).is_finite(),pid+' source')
        if pid=='SN-T':
            need(r['locator'] in {'Table VII p.895','Table VIII p.896'},pid+' source locator')
        elif pid=='TR' and r['metric'] in ('RMSE','PSNR gain'):
            need(r['locator']=='arXiv:2610.41786v1 Sec. 4.5, paragraph after Table 6','paragraph locator')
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
    need(score('TR',axis='400',metric='PSNR gain')==D('2.44'),'relative gain')
    need(score('XL-I')==D('4.74') and score('GZ')==D('6.26'),'different flights')
    need([score('XL-R',condition=c+', flight 2')for c in ('Updated','Stale')]==[D('5.22'),D('6.38')],'configuration')
    need([score('TF-A',condition=c)for c in ('Free-space fit','Fine-tuned')]==[D('7.49'),D('4.57')],'pooled stages')
    need([score('HU',method=m)for m in ('Ray tracing','Kriging','Spectrum twin')]==[D('6.17'),D('4.67'),D('3.66')],'route study')
    for label,levels in [('Co-channel',['91.98','85.19','76.16']),('Inter-frequency',['97.99','96.12','88.72'])]:
        need([score('CN-35',condition=label,axis=x) for x in ['100','200','300']]==list(map(D,levels)),'trial')
    need([score('MAC',condition=c)for c in ('Group A','Group C')]==[D('1.3400'),D('1.3146')],'120 m holdout')
    need([score('OUT',axis=h)for h in ('120','250')]==[D('23'),D('42')],'outage by height')
    need([score('TR',metric='RMSE',method=m)for m in ('Completion AE','RadioTraj3D')]==[D('4.13'),D('3.75')],'pooled rotations')
    need(score('PARK',axis='pooled')==D('7.24'),'49 profile pairs')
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
    print('100 transcribed values, 22 protocols. Fig. 10(b), 1000 x reduction in MSE')
    print('Condition, no projection, projection')
    for area,x,y in pairs:print(f'{area}, {x:.1f}, {y:.1f}')
    print('Checks internal arithmetic and source joins only. No numerical model replay.')
