"""Unregistered bounded exact joint numeric COLOR DP versus complete Phi.

Only current inversions matter: processed colors have no current inverted
edge and cannot become active again. No per-rank maxima are combined.
"""
from fractions import Fraction as F
from functools import lru_cache
from random import Random
from time import monotonic
from pathlib import Path
import json


def phi(x,H):
    left=sorted(x[:H],reverse=True);right=sorted(x[H:])
    return sum((F(1,max(p,j)) for p,a in enumerate(left,1)
                for j,b in enumerate(right,1) if a>b),F(0))


def expected(x,limit=30000,seconds=2):
    H=len(x)//2;count=0;start=monotonic()
    class Limit(Exception):pass
    @lru_cache(None)
    def rec(x):
        nonlocal count
        count+=1
        if count>limit or monotonic()-start>seconds:raise Limit()
        total=F(0);active=0
        for d in range(H):
            y=list(x);fee=0
            for i in range(H-d):
                j=H+i+d
                if y[i]>y[j]:y[i],y[j]=y[j],y[i];fee+=1
            if fee:
                active+=1;total+=fee+rec(tuple(y))
        return total/active if active else F(0)
    try:return dict(status='exact',value=str(rec(tuple(x))),states=count)
    except Limit:return dict(status='unknown',states=count)


if __name__=='__main__':
    rng=Random(395)
    reports=[]
    for H in [5,6,7,8,10,12]:
        best=None;unknown=0;completed=0
        for trial in range(120):
            x=list(range(2*H));rng.shuffle(x)
            if trial%3==0:
                x[:H]=sorted(x[:H])
            elif trial%3==1:
                x[H:]=sorted(x[H:])
            r=expected(x,limit=15000,seconds=.3)
            if r['status']=='unknown':unknown+=1;continue
            completed+=1;p=phi(x,H)
            ratio=F(r['value'])/p if p else F(0)
            if best is None or ratio>F(best['ratio']):
                best=dict(input=x,ratio=str(ratio),phi=str(p),**r)
        report=dict(H=H,completed=completed,unknown=unknown,bestAttained=best)
        reports.append(report);print(json.dumps(report),flush=True)
        Path('scratch-root-colored-phi-comparison-probe.json').write_text(
            json.dumps(dict(scope='Finite attaining ratios ONLY, no uniform comparison proof',rows=reports),indent=2),encoding='utf-8')
