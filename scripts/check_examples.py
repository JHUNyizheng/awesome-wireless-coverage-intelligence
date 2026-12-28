"""Cross-check manuscript summaries using original files obtained separately by the reader.

This script has no network or file-writing operations. Use NumPy 2.3.5. The
original providers, versions and restrictions are listed in teaching_inputs.csv.
Run each example separately if access is limited. These are not model reruns.
"""
import argparse
import hashlib
import zipfile
from pathlib import Path
from collections import defaultdict
import numpy as np

def require(ok,what):
    if not ok:raise ValueError(what)

def verify(path,expected):
    with path.open('rb') as f:
        digest=hashlib.file_digest(f,'sha256').hexdigest()
    require(digest==expected,'Different input revision. Check teaching_inputs.csv.')

def close(observed,expected,tolerance=0.005001):
    np.testing.assert_allclose(observed,expected,rtol=0,atol=tolerance)

def planar(path):
    verify(path,'b5ba589913a0cb17a7ed0a4669b22ac107cdda528a145b93a5c4ca00d3479b9a')
    with zipfile.ZipFile(path) as z:
        a=np.loadtxt(z.open('TestRSRPDataset/Barranquilla/00000.csv'),delimiter=',')
    require(a.shape==(256,256)and np.sum(a==-9999)==2,'DeepREM shape or missing convention')
    valid=np.flatnonzero(a!=-9999)
    y,x=np.indices(a.shape)
    inside=((x>=80)&(x<176)&(y>=80)&(y<176)).ravel()
    out=[]
    for seed in range(20):
        perm=np.random.default_rng(seed).permutation(valid)
        obs=np.stack([perm[:512],perm[~inside[perm]][:512]])
        if seed==0:require(inside[obs[0]].sum()==79,'interior support')
        test=np.setdiff1d(valid,obs.ravel())
        result=[]
        for idx in obs:
            # Score only common unmeasured targets. Inverse squared grid distance in dBm.
            v=a.flat[idx]
            error=[]
            for pos in range(0,len(test),1024):
                q=test[pos:pos+1024,None]
                w=1./((q//256-idx//256)**2+(q%256-idx%256)**2)
                weights=w/w.sum(axis=1,keepdims=True)
                error.extend(np.einsum('ij,j->i',weights,v)-a.ravel()[q[:,0]])
            sq=np.square(error)
            result.append([np.sqrt(r.mean())for r in (sq[inside[test]],sq[~inside[test]],sq)])
        out.append(result)
    med=np.median(out,axis=0)
    close(med,[[8.87,9.80,9.61],[11.51,9.49,9.80]])
    print('Fig. 4: scattered, gap; median interior/exterior/overall RMSE in dB',med.round(2).tolist())

def vertical(path):
    verify(path,'8ae3bea95000319f15f5eea570431c1f8151cfcd1a440dcc0651452fed008a79')
    with np.load(path,allow_pickle=False) as f:
        terrain=f['heights'];fields=f['target_db'];z=f['altitude'];site=f['scene_idx']
        stations=f['station_pos'];labels=f['scene_names']
    schema=[15,30,45,60]
    require(len(set(labels))==135 and fields.shape==(1620,128,128),'AIRWISE dimensions')
    for k in (1,2):
        stats=[]
        n=bad=0
        for i in range(0,len(z),4):
            require((z[i:i+4]==schema).all()and(site[i:i+4]==site[i]).all()
                    and(stations[i:i+4]==stations[i]).all(),'misaligned receiver levels')
            surface=terrain[site[i]].astype(float)
            targets=surface<schema[k]-.5
            keep=surface<schema[k-1]-.5
            n+=int(targets.sum());bad+=int((targets&~keep).sum())
            if i==360 and k==1:
                require(str(labels[site[i]])=='downtown_0135' and targets.sum()==15710 and keep.sum()==13381,'illustrated station')
            lo,target,hi=fields[i+k-1:i+k+2].astype(float)
            mid=np.abs(.5*(lo+hi)-target)
            outside=(target<np.minimum(lo,hi))|(target>np.maximum(lo,hi))
            stats.append([mid[keep].mean(),np.abs(target-lo)[keep].mean(),np.abs(target-hi)[keep].mean(),
                          mid[surface<14.5].mean(),mid[keep&(np.minimum(np.minimum(lo,hi),target)>-149.99999)].mean(),
                          100*outside[keep].mean()])
        require((n,bad)==[(6378624,793239),(6588504,209880)][k-1],'target counts')
        med=np.median(stats,axis=0)
        close(med[:5],[[5.,8.37,5.21,5.,4.60],[3.03,5.50,3.47,2.90,2.89]][k-1])
        close(med[-1],[38.4,33.2][k-1],.050001)
        print('Fig. 6:',schema[k],'m; missing lower / eligible',bad,n,'median MAE',round(med[0],2),'dB')
        print('  lower, upper, common, above floor (dB); outside endpoints (%)',med[1:].round(3).tolist())

def flight(path):
    # Academic noncommercial use, aggregate output only. Do not upload the input.
    verify(path,'826b59e1e1651d6856a7b05262050ab94c97c1a60434910d4145bddfc44cb8b5')
    a=np.loadtxt(path,delimiter=',',skiprows=1,usecols=(0,1,2,4,5),encoding='utf-8-sig')
    h=[75,230,400,500]
    require(a.shape==(4184,5)and np.isfinite(a).all(),'flight data')
    groups={v:a[a[:,2]==v] for v in h}
    require([len(g)for g in groups.values()]==[676,1223,1196,1089],'flight counts')
    raw=np.array([np.median(g[:,3:],axis=0)for g in groups.values()])
    close(raw,[[-90.38,10.75],[-87.,9.38],[-87.63,7.75],[-88.88,6.63]])
    for width,offset,count in ((5,0,0),(10,0,22),(20,0,74),(40,0,56),(20,.5,74)):
        bins={v:defaultdict(list)for v in h}
        for x,y,level,p,s in a:
            bins[level][(np.floor(x/width+offset),np.floor(y/width))].append((p,s))
        shared=set.intersection(*(set(g)for g in bins.values()))
        require(len(shared)==count,'grid support')
        if width!=20:continue
        keys=sorted(shared)
        grid=np.array([[np.median(g[key],axis=0) for key in keys] for g in bins.values()])
        balanced=np.median(grid,axis=1)
        if offset:
            close(balanced[1,0]-balanced[0,0],-.1875,1e-6)
            print('Half-bin x offset: 74 bins, difference between medians -0.1875 dB')
            continue
        # Fig. 11(c,d): difference of within-bin medians, 500 m minus 400 m.
        upper=set(bins[400]) & set(bins[500])
        for support,n,opposite,median in [(upper,701,180,[-.75,-1.25]),(shared,74,15,[-1,-2.5])]:
            d=np.array([np.median(bins[500][k],axis=0)-np.median(bins[400][k],axis=0) for k in sorted(support)])
            close(np.median(d,axis=0),median,1e-6)
            contrary=int(np.sum(np.prod(d.round(8),axis=1)<0))
            require((len(d),contrary)==(n,opposite),'change signs by footprint')
            print('Fig. 11(c,d):',n,'common bins;',contrary,'opposite changes; medians (dB)',median)
        same_area=[[p for key in keys for p,s in bins[level][key]] for level in h[:2]]
        require(list(map(len,same_area))==[108,106],'common support sample counts')
        close([np.median(col) for col in same_area],[-89.5,-90.625],1e-6)
        close(balanced,[[-89.5025,12.6575],[-90.815,6.9075],[-88.125,9.1875],[-89.72,5.47]],1e-6)
        print("Upper levels, common-bin SS-RSRP and SS-SINR at 400 and 500 m:",balanced[2:].tolist())
        diff=grid[1,:,0]-grid[0,:,0]
        close(np.median(diff),.0325,1e-6)
        require(((diff>0).sum(),(diff<0).sum(),(diff==0).sum())==(37,36,1),'paired signs')
        print('Shared area, per reading: 108 / 106 readings; -89.500 / -90.625 dBm')
        print('Paired bins: 37 increases, 36 decreases, 1 tie; median change +0.0325 dB')
        close(balanced[:2,0],[-89.50,-90.82])
        print('Fig. 11: 75 and 230 m, all observations / median across 74 common bins (dBm)',
              raw[:2,0].round(2).tolist(),balanced[:2,0].round(2).tolist())
    print('Common count at widths of 5, 10, 20 and 40 m: 0, 22, 74, 56')

    # Require a unique nearest neighbour in both directions, even across ties.
    lo,hi=groups[400],groups[500]
    for pos in (lo,hi):close(pos[:,:2]*100,np.rint(pos[:,:2]*100),1e-5)
    x,y=(np.rint(z[:,:2]*100).astype(np.int64) for z in (lo,hi))
    d2=((x[:,None,:]-y[None,:,:])**2).sum(axis=2)
    mutual=(d2==d2.min(0)) & (d2==d2.min(1)[:,None])
    unique=(d2==d2.min(0)).sum(0)==1
    unique_by_row=(d2==d2.min(1)[:,None]).sum(1)==1
    i,j=np.where(mutual & unique & unique_by_row[:,None] & (d2<=500**2))
    delta=(hi[j,3:]-lo[i,3:]).round(8)
    require(len(i)==593 and int(np.sum(delta.prod(axis=1)<0))==147,'mutual pairs within 5 m')
    close(np.median(delta,axis=0),[-1,-1],1e-6)
    print('Within 5 m: 593 unique mutual pairs, 147 opposite changes; medians -1 / -1 dB')

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--deeprem',type=Path,help='Original TestRSRPDataset.zip, CC BY 4.0')
    ap.add_argument('--airwise',type=Path,help='Original v2.0 test.npz, CC BY 4.0')
    ap.add_argument('--lacn',type=Path,help='Original Before.csv; academic noncommercial users with access only')
    args=ap.parse_args()
    if not any(vars(args).values()):ap.error('Select at least one authorized input; see teaching_inputs.csv')
    if args.deeprem:planar(args.deeprem)
    if args.airwise:vertical(args.airwise)
    if args.lacn:flight(args.lacn)
    print('Selected descriptive checks passed. No model was fitted.')

if __name__=='__main__':main()
