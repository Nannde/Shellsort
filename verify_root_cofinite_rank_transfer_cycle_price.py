"""Independent finite-entry, numeric-rank and cycle/dual transfer audit.

Only the NEW safe module is imported. Earlier frozen drivers and JSONs
are never run or rewritten. Full-vector recurrence is a certificate,
not an extrapolation from terminal samples.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from math import comb, gcd, lcm
from pathlib import Path
import json

from scratch_root_anchored_rank_transfer import (
    build_anchored_rank_transfer, certify_cycle_price,
    comparison_transfer, finite_length_maximum)

ROOT=Path(__file__).resolve().parent


def held(x,gens):
    return all(x[i]<x[i+g] for g in gens for i in range(len(x)-g))


def insertion(x,word,marker=None):
    a=list(x); W=C=wm=cm=0
    for g in word:
        for i in range(g,len(a)):
            key=a[i]; j=i; marked=key==marker
            while j>=g:
                C+=1; cm+=marked
                if a[j-g]<key: break
                a[j]=a[j-g]; j-=g; W+=1; wm+=marked
            a[j]=key
    return tuple(a),W,C,wm,cm


def numeric_rank_entry(B,z,N):
    a=[None]*N
    for key,i in enumerate(sorted(B)): a[i]=key
    marker=len(B); a[z]=marker; key=marker+1
    for i in range(N):
        if a[i] is None: a[i]=key; key+=1
    return tuple(a),marker


def raw_rank_max(N,gens,word):
    """Finite raw counts, physical predecessor test, literal numeric fees.

    No normalized states, graph edges, or marked binary update imported.
    Both objectives are separately optimized on complete rank paths.
    """
    q=min(gens)
    cap=tuple(len(range(r,N,q)) for r in range(q))
    @lru_cache(None)
    def f(a):
        if a==cap: return 0,0
        B={r+q*k for r in range(q) for k in range(a[r])}
        bestW=bestC=-1
        for r in range(q):
            if a[r]==cap[r]: continue
            z=r+q*a[r]
            if any(z-g>=0 and z-g not in B for g in gens): continue
            x,marker=numeric_rank_entry(B,z,N)
            assert held(x,gens)
            _,_,_,wm,cm=insertion(x,word,marker)
            nxt=list(a); nxt[r]+=1; w,c=f(tuple(nxt))
            bestW=max(bestW,wm+w); bestC=max(bestC,cm+c)
        assert bestW>=0
        return bestW,bestC
    out=f((0,)*q)
    return out,f.cache_info().currsize


def vectors(g, upto):
    v=[None]*len(g['states']);v[g['start']]=0; out=[v]
    for _ in range(upto):
        nxt=[None]*len(v)
        for u,z,r,w in g['edges']:
            if v[u] is None: continue
            fee=v[u]+w
            if nxt[z] is None or fee>nxt[z]: nxt[z]=fee
        v=nxt;out.append(v)
    return out


def terminal(g,N):
    q=g['q']
    if 'offsetCap' in g:
        return g['terminalByCappedMinimumAndResidue'][min(N//q,g['offsetCap'])][N%q]
    return g['terminalByLengthResidue'][N%q]


def main():
    counts=Counter(); certificates=[]; graph_cases=[]
    cases=[((1,),(3,1,1)),((2,3),(1,)),((2,5),(4,1,2,1,9)),
           ((3,4),(2,1)),((3,4),(1,)),((3,5,7),(2,1)),
           ((4,5),(3,2,1)),((4,5),(2,3,1)),((4,5,7),(3,2,1)),
           ((4,6,9),(3,1,2,1)),((6,10,15),(3,2,1)),((2,3),())]
    cases += [((5,6),(4,3,2,1)),((6,7),(5,4,3,2,1))]
    for gens,word in cases:
        g=build_anchored_rank_transfer(gens,word,max_states=2000)
        assert g['status']=='exact'
        q=g['q']; H=g['heightBound']; V=len(g['states'])
        counts['cofiniteGraphs']+=1;counts['normalizedStates']+=V
        counts['normalizedEdges']+=len(g['edges'])
        # Independent exhaustive integer boxes check full normalized-state
        # coverage, not just states reached by the implementation's BFS.
        if (H+1)**q<=150000:
            expected=set()
            for a in product(range(H+1),repeat=q):
                if min(a)!=0: continue
                B={r+q*k for r in range(q) for k in range(a[r])}
                if all(i-h<0 or i-h in B for i in B for h in gens): expected.add(a)
            assert expected==set(g['states'])
            counts['completeNormalizedBoxEnumerations']+=1
        # Numeric marked-rank charges at every edge of moderate graphs,
        # and all edges of the no-coprime-pair example at two offsets.
        cap=(max(word,default=0)+q-1)//q
        shifts=sorted({0,1,cap,cap+2}) if V<100 else [0,1]
        for ei,(u,v,r,w) in enumerate(g['edges']):
            a=g['states'][u];raw=list(a);raw[r]+=1;delta=min(raw)
            assert tuple(t-delta for t in raw)==g['states'][v]
            assert (sum(g['states'][v])-sum(a)-1)%q==0
            for shift in shifts:
                aa=tuple(t+shift for t in a)
                B={s+q*k for s in range(q) for k in range(aa[s])}
                z=r+q*aa[r];N=q*(max(aa)+1)
                x,marker=numeric_rank_entry(B,z,N)
                assert held(x,gens)
                y,_,_,wm,cm=insertion(x,word,marker)
                assert held(y,gens) and wm==w
                if shift>=cap: assert cm==w+len(word)
                counts['literalNumericEdgeChargesAndTranslations']+=1
        c=certify_cycle_price(g)
        if c['status']=='exact':
            rho=Fraction(c['mean']);den=c['denominator'];num=c['numerator']
            P=c['potentialScaled'];cyc=[g['edges'][ei] for ei in c['cycleEdges']]
            assert all(den*w<=num+P[v]-P[u] for u,v,r,w in g['edges'])
            assert all(cyc[i][1]==cyc[(i+1)%len(cyc)][0] for i in range(len(cyc)))
            assert sum(e[3] for e in cyc)*den==num*len(cyc)
            counts['exactCycleAndAllEdgeDualCertificates']+=1
            # Lift complete repeated cycles to ONE finite ordinary input.
            a=g['states'][cyc[0][0]];T=max(a)
            prefix=sorted(r+q*k for r in range(q) for k in range(a[r]))
            for repeats in (1,2,3,7):
                colors=[i%q for i in prefix]+[e[2] for _ in range(repeats) for e in cyc]
                hh=repeats*len(cyc)//q;N=q*(T+hh)
                assigned=[None]*N;used=[0]*q
                for key,r in enumerate(colors):
                    site=r+q*used[r];assert assigned[site] is None
                    assigned[site]=key;used[r]+=1
                key=len(colors)
                for site in range(N):
                    if assigned[site] is None: assigned[site]=key;key+=1
                assert held(assigned,gens)
                _,W,C,_,_=insertion(assigned,word)
                assert W>=repeats*c['cycleFee']
                assert W*den<=num*N  # normalized finite endpoint is0
                assert W+len(word)*N-sum(lcm(q,h) for h in word)<=C<=W+len(word)*N
                counts['finiteRepeatedActualCycleInputs']+=1
            certificates.append(dict(generators=gens,word=word,states=V,edges=len(g['edges']),
                                     price=c))
        else:
            assert V*len(g['edges'])>5000000 or V*(V+1)>1500000
            counts['honestCyclePriceLimits']+=1
        cc=comparison_transfer(g,max_states=20000,max_edge_work=10000000)
        assert cc['status']=='exact'
        vs=vectors(g,60);cs=vectors(cc,60)
        # Unnormalized finite path oracle is based on literal numeric
        # insertion, not on the new binary edge simulator.
        lengths=range(0,15) if V>100 else list(range(0,21))+[24,31,40,48,60]
        for N in lengths:
            (W,C),states=raw_rank_max(N,gens,word)
            assert W==vs[N][terminal(g,N)]
            assert C==cs[N][terminal(cc,N)]
            counts['independentRawFiniteRankMaxima']+=1
            counts['independentRawFiniteRankStates']+=states
            if c['status']=='exact':
                assert Fraction(W)<=Fraction(c['mean'])*q*((N+q-1)//q)
                assert C<=W+len(word)*N
                assert C>=W+len(word)*N-sum(lcm(q,h) for h in word)
                counts['uniformPhaseAndRecordEnvelopeChecks']+=1
            if V<=56 and len(cc['states'])<=120:
                assert finite_length_maximum(g,N,max_operations=50000000)['value']==W
                assert finite_length_maximum(cc,N,max_operations=50000000)['value']==C
                counts['independentTropicalPowerChecks']+=2
        graph_cases.append((gens,word,g,cc,vs,cs))
    # Direct ordinary inputs provide independent BOTH-objective global
    # maxima, including vacuous passes, repeats and nonterminal prefixes.
    for gens,word,g,cc,vs,cs in graph_cases:
        if min(gens)>4 and gens!=(6,10,15): continue
        for N in range(0,9):
            maxW=maxC=0;entries=0
            for x in permutations(range(N)):
                if not held(x,gens): continue
                _,W,C,_,_=insertion(x,word)
                maxW=max(maxW,W);maxC=max(maxC,C);entries+=1
            assert maxW==vs[N][terminal(g,N)]
            assert maxC==cs[N][terminal(cc,N)]
            counts['completeOrdinaryEntryGlobalMaxima']+=1
            counts['completeOrdinaryInputs']+=entries
    # Full-vector equality is a finite inductive proof of every later
    # length; no slope fitting or periodic-source surrogate.
    maincase=next(z for z in graph_cases if z[0]==(4,5) and z[1]==(3,2,1))
    _,_,g,cc,vs,cs=maincase
    max_unit=-1
    for start in range(len(g['states'])):
        z={start:0}
        for _ in range(4):
            nxt={}
            for u,v,r,w in g['edges']:
                if u in z: nxt[v]=max(nxt.get(v,-1),z[u]+w)
            z=nxt
        max_unit=max(max_unit,z.get(start,-1))
        counts['completeUnitCirculationStartStates']+=1
    assert max_unit==5 and Fraction(max_unit,4)<Fraction(7,5)
    for name,series,inc in [('moves',vs,28),('comparisons',cs,88)]:
        assert all((a is None and b is None) or
                   (a is not None and b==a+inc) for a,b in zip(series[10],series[30]))
        counts['fullVectorPeriodicityCertificates']+=1
    Wbase=(12,13,14,16,18);Cbase=(32,37,42,46,50)
    for N in range(10,61):
        a,b=divmod(N-10,5)
        assert vs[N][terminal(g,N)]==7*a+Wbase[b]
        assert cs[N][terminal(cc,N)]==22*a+Cbase[b]
        counts['exactConditionalFormulaChecks']+=2
    for N in (10**6,10**12+1,10**12+4):
        a,b=divmod(N-10,5)
        assert finite_length_maximum(g,N,max_operations=100000000)['value']==7*a+Wbase[b]
        assert finite_length_maximum(cc,N,max_operations=100000000)['value']==22*a+Cbase[b]
        counts['largeLengthExactPowerChecks']+=2
    # Limits return no candidate value or cycle price.
    limits=[build_anchored_rank_transfer((4,5),(3,2,1),max_states=1),
            build_anchored_rank_transfer((4,5),(3,2,1),max_window=1),
            build_anchored_rank_transfer((4,5),(3,2,1),max_edge_work=1),
            certify_cycle_price(g,max_cycle_work=1),
            comparison_transfer(g,max_states=1),
            comparison_transfer(g,max_window=1),
            finite_length_maximum(g,100,max_operations=1)]
    for out in limits:
        assert out['status']=='UNKNOWN' and 'value' not in out and 'mean' not in out
        counts['honestExplicitResourceLimits']+=1
    for gens,word in [((4,6),(1,)),((),(1,)),((2,3),(0,))]:
        try: build_anchored_rank_transfer(gens,word)
        except ValueError: counts['invalidModelRejections']+=1
        else: raise AssertionError('invalid model accepted')
    result=dict(section=430,leanVerified=False,
        scope='Exact whole-suffix conditional finite-N rank transfer and cycle prices; acquisition and growing-parameter boundary not free',
        counts=dict(counts),cycleCertificates=certificates,
        exactExample=dict(generators=[4,5],word=[3,2,1],startLength=10,period=20,
                          moveIncrement=28,comparisonIncrement=88,
                          moveVector10=vs[10],moveVector30=vs[30],
                          comparisonVector10=cs[10],comparisonVector30=cs[30],
                          scalarPeriod=5,moveBase=Wbase,comparisonBase=Cbase,
                          maximumClosedFourStepFee=max_unit))
    (ROOT/'scratch-root-cofinite-rank-transfer-cycle-price-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=430,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__': main()
