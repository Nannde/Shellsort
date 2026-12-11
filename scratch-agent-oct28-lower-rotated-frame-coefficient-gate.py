"""Fresh independent ordinary/periodic checks of RC, without old imports."""
from random import Random
from collections import Counter
from pathlib import Path
from itertools import product
import json


def layout(H,B):
    ds=[]; bs=[]; d=1
    while d<H:
        ds.append(d); bs.append(min(B,H//d)); d*=B
    return ds,bs


def field(H,B,c,gamma):
    ds,bs=layout(H,B); inv=pow(c,-1,H)
    return [sum(gamma[j]*(((inv*i)%H//d)%b) for j,(d,b) in enumerate(zip(ds,bs))) for i in range(H)]


def held(F,g):
    H=len(F)
    return all(g-F[(i+g)%H]+F[i]>=0 for i in range(H))


def literal_pass(a,g):
    W=C=0
    for root in range(g,len(a)):
        at=root; key=a[at]
        while at>=g:
            C+=1
            if a[at-g]<key: break
            a[at]=a[at-g]; at-=g; W+=1
        a[at]=key
    return W,C,max(0,len(a)-g)


def finite(H,B,R,cold,gamma,totals,allow_moves=False):
    rho=2*R+3; c=cold*pow(rho-B,-1,H)%H; ds,bs=layout(H,B)
    F=field(H,B,c,gamma); old=[R*H+(cold*d)%(R*H) for d in ds]
    assert all(held(F,g) for g in old)
    N=(2*R+2)*H; raw=[i-F[i%H] for i in range(N)]
    ordering=sorted(range(N),key=lambda i:(raw[i],i)); rank={i:j for j,i in enumerate(ordering)}
    a=[rank[i] for i in range(N)]
    assert all(all(a[i]<a[i+g] for i in range(N-g)) for g in old)
    W=C=S=0; rows=[]
    for g in old+[H]+[H+(c*d)%H for d in ds[::-1]]:
        w,cc,ss=literal_pass(a,g); W+=w; C+=cc; S+=ss
        rows.append(dict(gap=g,moves=w,comparisons=cc,scans=ss))
    if allow_moves: assert W>0
    else: assert W==0
    totals.update(finite_histories=1,finite_moves=W,finite_comparisons=C,finite_scans=S)
    return dict(H=H,B=B,R=R,c_old=cold,c_new=c,gamma=gamma,N=N,passes=rows)


def main():
    rng=Random(281029); totals=Counter(); witnesses=[]; finite_rows=[]
    cases=[(64,8,2),(512,8,2),(32,16,2),(64,16,2),(256,16,2),(256,16,4),(128,32,4)]
    for H,B,R in cases:
        rho=2*R+3; assert rho<B
        ds,bs=layout(H,B)
        for cold in [1,3,2*R+1,4*R+3]:
            cold%=R*H; c=cold*pow(rho-B,-1,H)%H
            old=[R*H+(cold*d)%(R*H) for d in ds]
            for it in range(120):
                scale=max(1,H//(B*len(ds)))
                gamma=[rng.randrange(0,scale+1) if it<60 else rng.randrange(-2*R*H,2*R*H+1) for d in ds]
                F=field(H,B,c,gamma)
                allheld=all(held(F,g) for g in old)
                if not allheld:
                    totals['rejected_raw_sources']+=1
                    continue
                totals['old_held_signed_sources']+=1
                for j in range(len(ds)-1):
                    assert -(B-rho)*gamma[j]<=old[j]
                    assert rho*gamma[j]<=old[j]
                    totals['signed_coefficient_bounds']+=1
                eta=rho%bs[-1]
                assert eta*gamma[-1]<=old[-1]
                assert -(bs[-1]-eta)*gamma[-1]<=old[-1]
                if all(g>=0 for g in gamma):
                    for j in range(len(ds)-1):
                        budget=rho*gamma[j]+sum((bs[k]-1)*gamma[k] for k in range(j+1,len(ds)))
                        assert budget<=old[j]
                        assert gamma[j]<H
                        totals['origin_budgets']+=1
                    if bs[-1]>rho:
                        assert all(g<H for g in gamma)
                        assert all(held(F,H+(c*d)%H) for d in ds)
                        totals['whole_row_inert_sources']+=1
                        if len(finite_rows)<8:
                            finite_rows.append(finite(H,B,R,cold,gamma,totals))
            # Individually sharp exact one-old-gap constraints for every full digit.
            for j in range(len(ds)-1):
                for sign,denom in [(1,rho),(-1,B-rho)]:
                    gamma=[0]*len(ds); gamma[j]=sign*old[j]/denom
                    F=field(H,B,c,gamma)
                    # Use exact integer scaling instead of floating boundary equality.
                    scaled_gamma=[0]*len(ds); scaled_gamma[j]=sign*old[j]
                    Fs=field(H,B,c,scaled_gamma)
                    assert all(denom*old[j]-Fs[(i+old[j])%H]+Fs[i]>=0 for i in range(H))
                    scaled_gamma[j]+=sign
                    Ft=field(H,B,c,scaled_gamma)
                    assert any(denom*old[j]-Ft[(i+old[j])%H]+Ft[i]<0 for i in range(H))
                    totals['sharp_individual_boundaries']+=1
    # A real partial-top exception: the larger top coefficient holds the whole old table.
    finite_rows.append(finite(32,16,4,1,[0,64],totals,allow_moves=True))
    result=dict(scope='RC exact signed coefficient constraints and nonnegative full-radix inertness; finite ordinary once rank-refined sources with all old/current actual fees.',totals=dict(totals),finite_histories=finite_rows)
    Path('scratch-agent-oct28-lower-rotated-frame-coefficient-gate-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),finite_cases=len(finite_rows))))


if __name__=='__main__': main()
