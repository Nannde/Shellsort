"""Exploratory actual one-pass entropy/ordinary fee ratios, no bound asserted."""
from math import log
from itertools import permutations
from scratch_root_rank_window_entropy import statistics,actual_pass,held


def chip_bank(x,q):
    p=[0]*len(x)
    for i,v in enumerate(x):p[v]=i
    a=[0]*q;value=0.0
    for site in p:
        z=(2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,q))
        assert min(z)>=0
        value+=sum(v*log(v) for v in z if v)/q
        a[site%q]+=1
    return value


def run(top=8):
    count=0;best=(0,None);zero=None;best_spatial=(0,None)
    for n in range(3,top+1):
        for x in permutations(range(n)):
            for q in range(2,n):
                if not (held(x,q) and held(x,q+1)):continue
                B=chip_bank(x,q);P=statistics(x,q)['entropy']
                for g in range(q,n):
                    if not(held(x,2*g) and held(x,3*g)):continue
                    y,W=actual_pass(x,g)
                    if not W:continue
                    dB=B-chip_bank(y,q);dP=P-statistics(y,q)['entropy']
                    assert min(dB,dP)>-1e-8
                    count+=1
                    if dB+dP<1e-10:
                        zero=(n,q,g,x,W,dB,dP);break
                    ratio=W*W/(n*(dB+dP))
                    if ratio>best[0]:best=(ratio,(n,q,g,x,W,dB,dP))
                    rs=W*W/(n*dB) if dB>1e-10 else float('inf')
                    if rs>best_spatial[0]:best_spatial=(rs,(n,q,g,x,W,dB,dP))
                if zero:break
            if zero:break
        print(dict(n=n,nonzero_actual_passes=count,max_ratio_found=best,
                   spatial_ratio_found=best_spatial,zero_witness=zero,
                   scope='complete finite search only, no uniform inequality'),flush=True)
        if zero:break


if __name__=='__main__':
    import sys
    run(int(sys.argv[1]) if len(sys.argv)>1 else 8)
