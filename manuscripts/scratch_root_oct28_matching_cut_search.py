"""Bounded integer cut search; solver status is NOT an exact proof certificate.

Every returned successful word is checked by the exact saturation oracle.
Numerical MIP lower bounds are reported as exploratory, never as certified
optimality. A later independent integer certificate is required for that.
"""
import argparse
import json
from pathlib import Path
import time
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint


def oracle(n,A):
    S=1;mask=(1<<n)-1;word=[]
    held=lambda t:t>=n or bool(S>>t&1)
    while True:
        ready=[g for g in A if not held(g) and held(2*g) and held(3*g)]
        if not ready:break
        g=min(ready);S=(S|S<<g)&mask;word.append(g)
    F=[g for g in range(1,n) if not held(g) and held(2*g) and held(3*g)]
    return S,word,F


def pratt(n):
    A=set();a=1
    while a<n:
        b=a
        while b<n:A.add(b);b*=3
        a*=2
    return sorted(A,reverse=True)


def minimize_cut(n,F,S):
    # Removing forbidden gaps enlarges the allowed support. An unsuccessful
    # saturation proves a smaller, stronger globally necessary hitting cut.
    F=set(F)
    for g in sorted(F):
        if g not in F:continue
        proposed=F-{g}
        T,_,cut=oracle(n,[h for h in range(1,n) if h not in proposed])
        if not T&2:
            F=set(cut);S=T
    assert F and all(g not in F or not (S>>g&1) for g in range(1,n))
    return sorted(F),S


def search(n,seconds=30,max_rounds=250):
    started=time.monotonic();deadline=started+seconds
    baseline=pratt(n);baseprice=sum(n-g for g in baseline)
    cuts=[([g],None) for g in (1,2,3,4,6) if g<n]
    known={tuple(F) for F,S in cuts}
    history=[];solution=None
    for turn in range(max_rounds):
        remain=deadline-time.monotonic()
        if remain<=0:break
        mat=np.zeros((len(cuts),n-1))
        for r,(F,_) in enumerate(cuts):
            mat[r,np.array(F)-1]=1
        result=milp(np.arange(n-1,0,-1,dtype=float),integrality=np.ones(n-1),
                    bounds=Bounds(0,1),constraints=LinearConstraint(mat,1,np.inf),
                    options=dict(time_limit=min(5,remain),mip_rel_gap=0))
        if result.x is None:break
        A=[g for g in range(1,n) if result.x[g-1]>.5]
        assert all(any(g in A for g in F) for F,_ in cuts)
        S,word,F=oracle(n,A)
        row=dict(round=turn,selected_price=sum(n-g for g in A),cuts=len(cuts),
                 solver_status=int(result.status),candidate_passes=len(A),
                 residual_holes=n-S.bit_count())
        history.append(row)
        if S&2:
            solution=dict(word=word,scans=sum(n-g for g in word),
                          status='VERIFIED_UPPER_ONLY',solver_reported_optimal=result.status==0)
            break
        F,S=minimize_cut(n,F,S)
        assert F and tuple(F) not in known and not set(F)&set(A)
        cuts.append((F,S));known.add(tuple(F))
    return dict(n=n,seconds=time.monotonic()-started,pratt_scans=baseprice,
                solution=solution,rounds=history,cuts=[dict(gaps=F,state=S) for F,S in cuts],
                scope='Any optimum claim requires a separate exact lower certificate')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('sizes',type=int,nargs='+');p.add_argument('--seconds',type=float,default=30)
    args=p.parse_args();rows=[]
    for n in args.sizes:
        row=search(n,args.seconds);rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ('cuts','rounds')},default=int),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2,default=int)+'\n')
