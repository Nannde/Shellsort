"""Independent numeric matching, threshold and conditional COLOR audit.

No old algorithms or verifiers imported. Exact references define Phi by
ranked pairs and execute swaps/insertion directly; no optimizer upper.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations,combinations
from functools import lru_cache
from random import Random
import json


def harmonic(n):return sum((F(1,k) for k in range(1,n+1)),F(0))


def phi(x,P):
    return sum((F(1,max(p,j)) for p,a in enumerate(sorted(x[:P],reverse=True),1)
                for j,b in enumerate(sorted(x[P:]),1) if a>b),F(0))


def pools(x,P):
    return [max(P,n)-sum(a<n for a in x[:P]) for n in range(1,len(x))]


def apply(x,edges):
    y=list(x)
    for i,j in edges:
        assert y[i]>y[j]
        y[i],y[j]=y[j],y[i]
    return tuple(y)


def delta(x,P,e):
    return phi(x,P)-phi(apply(x,[e]),P)


def check_matching(x,P,edges):
    assert len({v for e in edges for v in e})==2*len(edges)
    c=pools(x,P);counts=[]
    for n in range(1,len(x)):
        t=sum(x[j]<n<=x[i] for i,j in edges)
        assert 0<=t<=c[n-1]
        counts.append(t)
    old=phi(x,P);drop=old-phi(apply(x,edges),P)
    direct=sum((delta(x,P,e) for e in edges),F(0))
    formula=sum((harmonic(v)-harmonic(v-t) for v,t in zip(c,counts)),F(0))
    rebate=sum((sum((F(1,v-r)-F(1,v) for r in range(t)),F(0))
                for v,t in zip(c,counts) if t),F(0))
    lower=sum((F(t*(t-1),2*v*v) for v,t in zip(c,counts) if t),F(0))
    assert drop==formula and drop-direct==rebate>=lower>=0
    for i,j in edges:
        assert delta(x,P,(i,j))==sum((F(1,c[n-1]) for n in range(x[j]+1,x[i]+1)),F(0))
    return drop,rebate


def color_data(x,H):
    old=phi(x,H);I=[];J=[];batch=F(0);deficit=F(0);active=[]
    for i in range(H):
        for j in range(H,2*H):
            if x[i]>x[j]:(I if i<=j-H else J).append((i,j))
    for d in range(H):
        S=[(i,H+i+d) for i in range(H-d) if x[i]>x[H+i+d]]
        if S:
            drop,R=check_matching(x,H,S)
            batch+=R;deficit+=len(S)-drop;active.append(d)
    G=sum((delta(x,H,e)-1 for e in J),F(0))-batch
    assert deficit==G
    assert sum((delta(x,H,e) for e in I+J),F(0))==len(I)+len(J)
    return deficit/F(len(active)) if active else F(0),len(active)


def shell_color(x,H,d):
    a=list(x);fee=0;gap=H+d
    for i in range(gap,len(a)):
        key=a[i];j=i
        while j>=gap and a[j-gap]>key:
            a[j]=a[j-gap];j-=gap;fee+=1
        a[j]=key
    return tuple(a),fee


def main():
    thresholdstates=matchings=colordrifts=0
    for P,Q in [(1,1),(1,3),(2,2),(2,3),(3,2),(3,3)]:
        for x in permutations(range(P+Q)):
            c=pools(x,P)
            direct=phi(x,P)
            assert direct==sum((harmonic(v)-harmonic(abs(P-n)) for n,v in enumerate(c,1)),F(0))
            thresholdstates+=1
            E=[(i,j) for i in range(P) for j in range(P,P+Q) if x[i]>x[j]]
            for size in range(1,min(P,Q)+1):
                for S in combinations(E,size):
                    if len({v for e in S for v in e})==2*size:
                        check_matching(x,P,S);matchings+=1
            if P==Q:
                color_data(x,P);colordrifts+=1
    histories=prefixlaws=telescope=0
    for H in [1,2,3]:
        words=list(permutations(range(H)))
        for x in permutations(range(2*H)):
            expectedfee=F(0);terminal=F(0);expecteddebt=F(0)
            for word in words:
                a=tuple(x);fee=0;debt=F(0);processed=set()
                for d in word:
                    D,K=color_data(a,H)
                    # Conditional next effective COLOR uniform among current
                    # eligible colors, not just marker-incident colors.
                    assert all(shell_color(a,H,c)[1]==0 for c in processed)
                    available=[c for c in range(H) if shell_color(a,H,c)[1]]
                    if available:
                        avg=sum((f-phi(a,H)+phi(b,H) for c in available
                                 for b,f in [shell_color(a,H,c)]),F(0))/len(available)
                        assert avg==D;prefixlaws+=1
                    b,cost=shell_color(a,H,d)
                    # Exposed global next color is uniform in ALL unprocessed
                    # colors: effective-law D is weighted by K/remaining.
                    expecteddebt+=D*F(K,H-len(processed))/len(words)
                    a=b;fee+=cost;processed.add(d)
                expectedfee+=F(fee,len(words));terminal+=phi(a,H)/len(words)
                histories+=1
            assert expectedfee==phi(x,H)-terminal+expecteddebt
            telescope+=1
    rng=Random(397);large=0
    for H in [4,5,8,12]:
        for _ in range(20):
            x=list(range(2*H));rng.shuffle(x)
            c=pools(x,H)
            assert phi(x,H)==sum((harmonic(v)-harmonic(abs(H-n)) for n,v in enumerate(c,1)),F(0))
            color_data(tuple(x),H);large+=1
    calibrations=[]
    for H in range(1,31):
        x=tuple(list(range(1,2*H,2))+list(range(0,2*H,2)))
        S=[(i,H+i) for i in range(H)]
        drop,R=check_matching(x,H,S)
        assert R==0
        D,K=color_data(x,H)
        assert K==1 and D==H-drop
        y=tuple(list(range(H,2*H))+list(range(H)))
        drop2,R2=check_matching(y,H,S)
        assert R2>=0
        if H>1:assert R2>0
        if H in [1,2,10,30]:calibrations.append(dict(H=H,pairedDeficit=str(D),pairedRebate=str(R),rotationRebate=str(R2)))
    audit=dict(scope='Exact joint threshold harmonic Phi, matching rebates and signed unavailable-edge COLOR defect; no debt bound',
               leanVerified=False,completeThresholdNumericStates=thresholdstates,
               allSmallSuccessfulMatchings=matchings,currentStateColorDriftIdentities=colordrifts,
               completeSmallNumericColorHistories=histories,conditionalActiveColorLaws=prefixlaws,
               completeInputSignedTelescopeChecks=telescope,largerStateChecks=large,
               pairedAndRotationCalibrationParameters=30,calibrations=calibrations,
               deterministicBatchRebate='nonnegative',
               unresolved='E[sum D-Phi_terminal]=O(H) and full main/secondary objectives')
    Path('scratch-root-joint-threshold-depletion-geometry-defect-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
