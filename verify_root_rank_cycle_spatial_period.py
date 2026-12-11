"""Independent periodic-source, finite-boundary and lcm-scope audit.

No old verifier drivers. Graph geometry/cycle candidate from430 safe
module; ALL edge prices are independently numeric-remeasured. Periodic
floor count independently checked by bounded physical pair enumeration.
"""
from collections import Counter
from fractions import Fraction
from math import lcm
from pathlib import Path
from random import Random
import json

from scratch_root_anchored_rank_transfer import build_anchored_rank_transfer,certify_cycle_price
from scratch_root_rank_cycle_spatial_period import (
    cycle_spatial_source,periodic_complete_pass,periodic_word,
    finite_restriction,finite_cycle_rank_source)

ROOT=Path(__file__).resolve().parent


def run(x,word,charges=False):
    a=list(x);W=C=0;fees=Counter();stages=[]
    for g in word:
        w=0
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1;w+=1
                if charges:fees[key]+=1
            a[j]=key
        stages.append((tuple(a),w))
    return tuple(a),W,C,fees,stages


def held(x,gens):
    return all(x[i]<x[i+g] for g in gens for i in range(len(x)-g))


def value(window,i):
    p=len(window);t,r=divmod(i,p)
    return window[r]+t*p


def numeric_edge(a,r,word):
    q=len(a);N=q*(max(a)+1)
    B=sorted(s+q*j for s in range(q) for j in range(a[s]));z=r+q*a[r]
    x=[None]*N
    for key,i in enumerate(B):x[i]=key
    marker=len(B);x[z]=marker;key=marker+1
    for i in range(N):
        if x[i] is None:x[i]=key;key+=1
    return run(x,word,charges=True)[3][marker]


def direct_period_fee(window,g):
    p=len(window);D=max(abs(window[i]-i) for i in range(p))
    return sum(value(window,i)>value(window,i+k*g)
               for i in range(p) for k in range(1,(2*D)//g+1))


def source_checks(graph,eis,counts,full_finite=True):
    s=cycle_spatial_source(graph,eis);q=graph['q'];p=s['period']
    window=s['window'];short=s['primitiveWindow'];P=s['primitivePeriod']
    T=max(s['originalStartCounts']);A=sum(s['originalStartCounts'])
    word=graph['word'];price=Fraction(s['cycleFee'],p)
    assert P<=p and p%P==0
    for i in range(-2*p,3*p):
        assert value(window,i)==value(short,i)
        for g in graph['generators']:
            assert value(window,i)<value(window,i+g)
        counts['completeSpatialRetainedSiteChecks']+=1
    a=tuple(short);fee=0
    for g in word:
        b,w=periodic_complete_pass(a,g)
        assert w==direct_period_fee(a,g)
        assert all(value(b,i)<value(b,i+g) for i in range(P))
        a=b;fee+=w
        for old in graph['generators']:
            assert all(value(a,i)<value(a,i+old) for i in range(P))
        counts['independentPhysicalPeriodicPairCounts']+=1
    assert Fraction(fee,P)==price
    result=periodic_word(short,word)
    assert result['totalMovesPerPeriod']==fee
    counts['wholeWordSpatialCycleDensityIdentities']+=1
    # Large enough finite RAW window agrees in a protected core with
    # each infinite checkpoint, but the boundary theorem below does not
    # rely on assuming that all restrictions are actual checkpoints.
    if word:
        D=max(abs(short[i]-i) for i in range(P));B=4*len(word)*D+3*P
        N=2*B+4*P;raw=tuple(value(short,i) for i in range(N))
        _,_,_,_,stages=run(raw,word)
        for j,((finite,_),periodic) in enumerate(zip(stages,result['stages']),1):
            pw=periodic['outputWindow']
            for i in range(B,N-B):assert finite[i]==value(pw,i)
            counts['literalFiniteRawProtectedCheckpointSites']+=N-2*B
    bound=2*(q*T+p)*(q*T+p-1)//2+price*(q*T+p)
    Ns=range(0,min(q*T+3*p+5,240)+1) if full_finite else [q*T+p+1,q*T+3*p+2]
    for N in Ns:
        x=finite_restriction(window,N)
        assert held(x,graph['generators'])
        _,W,C,_,_=run(x,word)
        assert abs(W-price*N)<=bound
        assert abs(C-(price+len(word))*N)<=bound+sum(lcm(q,g) for g in word)
        counts['allLengthActualPeriodicRestrictionBounds']+=1
        if N<q*T:continue
        z=finite_cycle_rank_source(s,N);assert z['status']=='exact'
        assert held(z['input'],graph['generators'])
        lo,hi=z['middleRankInterval']
        assert all(x[i]==v for i,v in enumerate(z['input']) if lo<=v<hi)
        assert all((v<lo)==(x[i]<lo) and (v>=hi)==(x[i]>=hi)
                   for i,v in enumerate(z['input']))
        _,Wz,_,_,_=run(z['input'],word)
        t=z['cycleRepeats'];baseN=N-t*p
        base=finite_cycle_rank_source(s,baseN);assert base['status']=='exact'
        _,W0,_,_,_=run(base['input'],word)
        assert Wz==t*s['cycleFee']+W0
        assert abs(W-Wz)<=z['adjacentLabelDistanceBound']
        counts['exactFiniteCyclePlusBoundaryIdentities']+=1
    return dict(source=s,word=word,price=str(price),periodicHistory=result,
                explicitMoveBoundaryBound=str(bound))


def main():
    counts=Counter();rng=Random(439);rows=[]
    cases=[((2,3),(1,)),((3,4),(2,1)),((3,4),(1,)),
           ((4,5),(3,2,1)),((4,5),(6,3,1)),((4,5),(7,6,3,1)),
           ((4,5),(3,6,1)),((5,6),(4,3,2,1)),((6,7),(5,4,3,2,1)),
           ((3,5,7),(2,1)),((4,6,9),(3,2,1)),((1,),(2,1,1)),((3,4),(2,))]
    for gens,word in cases:
        g=build_anchored_rank_transfer(gens,word)
        assert g['status']=='exact'
        # Price candidates are certified on independently remeasured
        # numeric whole-word edges rather than trusting their old costs.
        edges=[]
        for u,v,r,w in g['edges']:
            fee=numeric_edge(g['states'][u],r,word)
            assert fee==w;edges.append((u,v,r,fee))
            counts['independentNumericGraphEdgePrices']+=1
        g['edges']=edges;c=certify_cycle_price(g);assert c['status']=='exact'
        row=source_checks(g,c['cycleEdges'],counts)
        assert row['price']==c['mean']
        row.update(generators=gens,cycleCertificate=c)
        rows.append(row)
        # Noncritical, repeated and rotated closed walks test the general
        # construction independently of maximum-cycle simplicity.
        outgoing={u:[] for u in range(len(g['states']))}
        lookup={}
        for ei,(u,v,r,w) in enumerate(edges):outgoing[u].append(ei);lookup[(u,r)]=ei
        for _ in range(3):
            u=g['start'];raw=[0]*g['q'];walk=[]
            for _ in range(12):
                ei=rng.choice(outgoing[u]);a,b,r,w=edges[ei]
                walk.append(ei);raw[r]+=1;u=b
            q=g['q'];T=max(raw)
            holes=sorted(r+q*j for r in range(q) for j in range(raw[r],T))
            for site in holes:
                r=site%q;ei=lookup[(u,r)];walk.append(ei);u=edges[ei][1]
            assert u==g['start'] and walk
            k=rng.randrange(len(walk));walk=walk[k:]+walk[:k]
            source_checks(g,walk,counts,full_finite=False)
            counts['rotatedNoncriticalClosedWalkSpatialSources']+=1
    example=next(z for z in rows if z['generators']==(4,5) and z['word']==(7,6,3,1))
    assert example['price']=='13/9'
    s=example['source'];assert s['primitivePeriod']==9 and s['cycleLength']==36
    assert s['primitiveWindow']==[5,1,-3,2,7,8,3,4,9]
    assert [t['movesPerPeriod'] for t in example['periodicHistory']['stages']]==[2,2,3,6]
    L=lcm(*example['generators'],*example['word']);assert L==420
    rho=Fraction(example['price']);restricted=(L*rho).__floor__()/Fraction(L)
    assert restricted==Fraction(101,70) and rho-restricted==Fraction(1,630)
    for P in range(1,L+1):
        if L%P:continue
        ceiling=(P*rho).__floor__()/Fraction(P)
        assert ceiling<=restricted<rho
        counts['allGapLcmDivisorPeriodQuantizationBounds']+=1
    e5=next(z for z in rows if z['generators']==(4,5) and z['word']==(3,2,1))
    assert e5['source']['primitivePeriod']==5 and e5['source']['cycleLength']==20
    assert e5['source']['primitiveWindow']==[2,5,-2,1,4]
    # Limits/invalid input have no invented source or price.
    limited=finite_cycle_rank_source(s,1000000,max_length=10)
    assert limited['status']=='UNKNOWN' and 'input' not in limited
    counts['explicitFiniteLengthLimitChecks']+=1
    audit=dict(section=439,leanVerified=False,
               scope='Conditional complete affine periodic witnesses with finite rank-boundary transfer; gap-lcm period restriction strictly incomplete',
               reusedTheorems=['430 actual rank cycles','307 adjacent numerical label whole-word Lipschitz','332 general affine pass representation'],
               counts=dict(counts),criticalSources=rows,
               gapLcmCounterexample=dict(gapLcm=L,fullPrice=str(rho),restrictedUpper=str(restricted),gap='1/630'))
    (ROOT/'scratch-root-rank-cycle-spatial-period-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=439,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__':main()
