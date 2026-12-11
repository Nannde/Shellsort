"""Bounded non-triangle integer-cone source diagnostics.

Imports no old kernel/verifier/constructor. Reads saved376 support DATA.
Uses one center per actual source, not sum of different extremizers.
No all-input cost upper, no all-period certification of saved supports.
"""
from pathlib import Path
from heapq import heappop, heappush
from math import gcd
import json


def distances(d,E):
    costs={}
    for g in E:
        s=g%d;c=(g-1)//d
        if s:costs[s]=min(costs.get(s,c),c)
    divisor=d
    for s in costs:divisor=gcd(divisor,s)
    if divisor!=1:return None,divisor
    D=[None]*d;D[0]=0;heap=[(0,0)]
    while heap:
        value,r=heappop(heap)
        if D[r]!=value:continue
        for s,c in costs.items():
            k=(r-s)%d;candidate=value+c
            if D[k] is None or candidate<D[k]:
                D[k]=candidate;heappush(heap,(candidate,k))
    assert all(v is not None for v in D)
    for s,c in costs.items():assert all(D[r]-D[(r+s)%d]<=c for r in range(d))
    return D,divisor


def gini(F):
    ordered=sorted(F);d=len(F)
    return sum((2*r-d+1)*v for r,v in enumerate(ordered))


def main():
    data=json.loads(Path('scratch-root-all-threshold-triangle-nonresonant-support-audit.json').read_text())
    rows=[]
    for supportrow in data['supportRows'][:1]:
        S=supportrow['support'];N=256**6
        for d in [256,257,1024,4096,65536,65537,131071,131072,262144]:
            E=[g for g in S if g>=d];F,divisor=distances(d,E)
            if F is None:
                rows.append(dict(d=d,disconnectedGcd=divisor));continue
            G=gini(F);H=max(F)-min(F);q,b=divmod(N,d)
            square=d*sum(v*v for v in F)-sum(F)**2
            signed=sum((d-1-2*r)*v for r,v in enumerate(F))
            boundary=(square-signed)//2
            assert (square-signed)%2==0 and boundary>=0
            lower=max(0,q-H)*G
            if not b:
                assert q>=H
                lower=q*G-boundary
            row=dict(experiment=supportrow['experiment'],N=N,d=d,height=H,
                     source='ONE directed distance-to-zero, not cone optimizer',
                     gini=G,giniOverD2=G/(d*d),boundary=boundary,
                     finiteInversionLower=lower,exactFiniteInversion=b==0,
                     fullWordMoveLower=dict(numerator=lower,denominator=2*d-3),
                     moveLowerPerN=lower/((2*d-3)*N))
            rows.append(row)
            Path('scratch-root-integer-cone-gini-source-lab.json').write_text(json.dumps(
                dict(scope='Non-triangle sources in saved376 support at selected periods only; '
                           'one-center costs, no all-input upper or cone optimum.',rows=rows),
                indent=2),encoding='utf-8')
            print(json.dumps({k:row[k] for k in ['d','height','giniOverD2','moveLowerPerN']}),flush=True)


if __name__=='__main__':main()
