"""Independent all-edge reduced-cost, finite input and cycle-pumping audit.

Writes458 audit/certificate only. Raw physical LOW-mask DP independently
optimizes ALL ordinary cutoff6 entries, not normalized graph maxplus.
All-size statements use checked distance labels + pumpable paths.
"""
from fractions import Fraction as F
from itertools import permutations
from collections import Counter
from pathlib import Path
from functools import lru_cache
import json
from scratch_root_anchored_rank_transfer import build_anchored_rank_transfer,certify_cycle_price
from scratch_root_finite_boundary_deficit import (
    finite_boundary_deficits,pumpable_boundary_witnesses,rank_path_ordinary_input,
    pumped_ordinary_source,cutoff6_two_pass_exact_maximum,cutoff6_finite_window_density)

ROOT=Path(__file__).resolve().parent;counts=Counter()

def standard(x,word):
    a=list(x);W=C=0;log=[]
    for g in word:
        for i in range(g,len(a)):
            j=i
            while j>=g:
                C+=1
                if a[j-g]<=a[j]:break
                hi,lo=a[j-g],a[j];log.append((j-g,j,hi,lo));a[j-g],a[j]=lo,hi;j-=g;W+=1
    return tuple(a),W,C,tuple(log)

def held(x,A):return all(x[i]<x[i+g] for g in A for i in range(max(0,len(x)-g)))

def actual_records(x,g):
    count=0
    for r in range(min(g,len(x))):
        smallest=None
        for i in range(r,len(x),g):
            if smallest is None or x[i]<smallest:smallest=x[i];count+=1
    return count

def cutoff6_comparison_transfer(x):
    N=len(x);r4=actual_records(x,4);mid,w4,c4,log=standard(x,(4,))
    r1=actual_records(mid,1);out,w1,c1,log=standard(mid,(1,))
    assert r4<=8 and r1<=4
    assert c4==w4+N-r4 and c1==w1+N-r1
    assert w4+w1+2*N-12<=c4+c1<=w4+w1+2*N
    prefix=tuple(g for g in range(6,12) if g<N)
    entered,pw,pc,log=standard(x,prefix)
    assert entered==tuple(x) and pw==0 and pc==sum(N-g for g in prefix)
    final,W,C,log=standard(x,prefix+(4,1))
    assert final==out and W==w4+w1 and C==pc+c4+c1
    assert C>=pc+W+2*N-12
    counts['actualRecordCutoffsAndWholePrefixComparisonTransfers']+=1

def independent_edge_numeric(G,ei):
    u,v,r,w=G['edges'][ei];a=G['states'][u];q=G['q']
    B={s+q*j for s in range(q) for j in range(a[s])};z=r+q*a[r]
    N=max(G['frontierWindow'],z+1,max(B,default=-1)+1)+q
    keys=[None]*N
    for rank,i in enumerate(sorted(B)):keys[i]=rank
    marker=len(B);keys[z]=marker;nextkey=marker+1
    for i in range(N):
        if keys[i] is None:keys[i]=nextkey;nextkey+=1
    assert held(keys,G['generators'])
    out,W,C,log=standard(keys,G['word'])
    fee=sum(lo==marker for i,j,hi,lo in log)
    assert fee==w
    counts['literalNumericSmallerRankEdgeFeeChecks']+=1

def check_distance_certificate(G,C,D,P):
    den=C['denominator'];num=C['numerator'];H=C['potentialScaled'];edges=G['edges'];s=G['start'];q=G['q']
    reduced=[num+H[v]-H[u]-den*w for u,v,r,w in edges]
    assert all(w>=0 for w in reduced)
    d=D['nonemptyDistanceScaled']
    for ei,(u,v,r,w) in enumerate(edges):
        assert d[v]<=d[u]+reduced[ei]
        if u==s:assert d[v]<=reduced[ei]
        counts['nonemptyDistanceAllEdgeLowerPotentialChecks']+=1
    for row in D['deficits']:
        path=row['witnessEdges'];u=s;cost=0
        for ei in path:
            a,b,r,w=edges[ei];assert a==u;u=b;cost+=reduced[ei]
        assert u==G['terminalByLengthResidue'][row['lengthResidue']]
        assert cost==d[u]==row['reducedPathCost']
        witness=rank_path_ordinary_input(G,path)
        assert witness['status']=='exact_ordinary_input' and held(witness['values'],G['generators'])
        out,W,cc,log=standard(witness['values'],G['word'])
        assert W==row['witnessMoves'] and F(num*len(path),den)-W==row['deficit']
        counts['literalOrdinaryGlobalDeficitAttainmentWitnesses']+=1
    # Check ALL reachable states of the product distance certificate;
    # inequalities prove target lower bounds, actual paths attain them.
    labels={tuple(row[:4]):(row[4],row[5]) for row in P['distanceLabels']}
    cycle=tuple(C['cycleEdges']);critical={edges[e][0] for e in cycle};p=len(cycle)
    root=(s,0,False,s in critical);assert labels[root]==(0,0)
    for (u,phase,used,seen),(cost,length) in labels.items():
        for ei,(a,b,r,w) in enumerate(edges):
            if a!=u:continue
            dest=(b,(phase+1)%p,True,seen or b in critical)
            assert dest in labels and labels[dest][0]<=cost+reduced[ei]
            counts['pumpPhaseVisitedAllEdgeDistanceInequalities']+=1
    for row in P['phases']:
        base=tuple(row['baseEdges']);rotated=tuple(row['cycleEdges']);at=row['insertionEdgeIndex']
        assert len(rotated)==p and sum(reduced[e] for e in rotated)==0
        for t in (0,1,2,5):
            source=pumped_ordinary_source(G,row,t)
            assert source['status']=='exact_ordinary_input' and held(source['values'],G['generators'])
            assert source['length']==row['baseLength']+t*p
            out,W,cc,log=standard(source['values'],G['word'])
            assert W==source['actualWholeWordMoves'] and F(num*source['length'],den)-W==row['deficit']
            if G['word'] and G['word'][-1]==1:assert out==tuple(range(source['length']))
            prefix=tuple(g for g in G['generators'] if g<source['length'])
            before,pw,pc,plog=standard(source['values'],prefix)
            assert before==source['values'] and pw==0 and pc==sum(source['length']-g for g in prefix)
            final,fw,fc,flog=standard(source['values'],prefix+G['word'])
            assert final==out and fw==W and fc==pc+cc
            counts['ordinaryPumpedPrefixWholeSuffixHistories']+=1

def raw_cutoff_maximum(N,q,word):
    ALL=(1<<N)-1
    @lru_cache(None)
    def solve(mask):
        if mask==ALL:return 0,()
        best=-1;path=None
        for z in range(N):
            if mask>>z&1:continue
            # EVERY old gap>=q held: every position <=z-q must be LOW.
            required=(1<<max(0,z-q+1))-1
            if mask&required!=required:continue
            code=[0 if mask>>i&1 else 2 for i in range(N)];code[z]=1
            out,W,C,log=standard(code,word)
            fee=sum(lo==1 and hi==2 for i,j,hi,lo in log)
            tail,rest=solve(mask|1<<z);value=fee+tail
            if value>best:best=value;path=(z,)+rest
            counts['independentRawPhysicalIdealRankEdges']+=1
        assert path is not None
        return best,path
    value,path=solve(0);x=[None]*N
    for rank,z in enumerate(path):x[z]=rank
    assert all(x[i]<x[j] for i in range(N) for j in range(i+q,N))
    out,W,C,log=standard(x,word);assert W==value
    counts['independentRawPhysicalIdealStates']+=solve.cache_info().currsize
    return value,tuple(x)

def encode(value):
    if isinstance(value,F):return str(value)
    if isinstance(value,dict):return {str(k):encode(v) for k,v in value.items()}
    if isinstance(value,(tuple,list)):return [encode(v) for v in value]
    return value

def main():
    cases=[((1,),()),((3,4),(2,1)),((4,5),(6,3,1)),
           (tuple(range(3,6)),(2,1)),(tuple(range(4,8)),(3,1)),
           (tuple(range(5,10)),(4,3,2,1)),(tuple(range(6,12)),(4,1))]
    special=None
    for A,Q in cases:
        G=build_anchored_rank_transfer(A,Q,max_states=3000,max_edge_work=20000000)
        assert G['status']=='exact'
        C=certify_cycle_price(G,max_cycle_work=30000000,max_cells=4000000)
        assert C['status']=='exact'
        D=finite_boundary_deficits(G,C);P=pumpable_boundary_witnesses(G,C)
        check_distance_certificate(G,C,D,P)
        for ei in range(len(G['edges'])):independent_edge_numeric(G,ei)
        counts['genericRetainedGraphsWithCompleteBoundaryCertificates']+=1
        if A==tuple(range(6,12)):special=G,C,D,P
    G,C,D,P=special
    assert F(C['mean'])==F(11,6) and len(G['states'])==192
    delta=(F(1),F(11,6),F(2,3),F(5,2),F(4,3),F(13,6))
    assert tuple(row['deficit'] for row in D['deficits'])==delta
    assert D['minimumPositiveLengthDeficit']==F(2,3) and not D['finiteDensityAttained']
    assert P['period']==6
    assert tuple(row['baseLength'] for row in P['phases'])==tuple(range(6,12))
    assert tuple(row['deficit'] for row in P['phases'])==delta
    # The old cycle-to-spatial helper is pure. Its claimed infinite
    # source is separately checked by real finite numeric restrictions.
    from scratch_root_rank_cycle_spatial_period import cycle_spatial_source,periodic_word
    spatial=cycle_spatial_source(G,C['cycleEdges'])
    assert spatial['primitivePeriod']==spatial['period']==6
    assert spatial['window']==[3,-2,6,5,2,1]
    affine=periodic_word(spatial['window'],(4,1))
    assert affine['totalMovesPerPeriod']==11
    assert affine['outputWindow']==tuple(range(6))
    for N in (24,48,96,192,600):
        raw=[spatial['window'][i%6]+6*(i//6) for i in range(N)]
        ranks={v:k for k,v in enumerate(sorted(raw))};x=tuple(ranks[v] for v in raw)
        assert held(x,G['generators'])
        out,W,Cc,log=standard(x,(4,1))
        assert out==tuple(range(N)) and abs(F(11*N,6)-W)<=12
        cutoff6_comparison_transfer(x)
        counts['actualAffineFiniteRestrictionsAndBoundaryChecks']+=1
    # The 6 base paths + actual tight6cycle attain the global distance
    # upper for ALL N>=6. Independently enumerate every tiny ordinary
    # input for the remaining N, including the one exceptional N2.
    for N in range(1,9):
        maximum=-1
        for x in permutations(range(N)):
            if not all(x[i]<x[j] for i in range(N) for j in range(i+6,N)):continue
            out,W,Cc,log=standard(x,(4,1));maximum=max(maximum,W)
            assert out==tuple(range(N))
            cutoff6_comparison_transfer(x)
            counts['ALLSmallOrdinaryStrongCutoffInputHistories']+=1
        assert maximum==cutoff6_two_pass_exact_maximum(N)['maximumMoves']
        counts['independentCompleteOrdinaryFiniteMaxima']+=1
    for N in range(1,49):
        value,x=raw_cutoff_maximum(N,6,(4,1))
        assert value==cutoff6_two_pass_exact_maximum(N)['maximumMoves']
        assert F(value,N)<F(11,6)
        counts['rawPhysicalRankPathVsALLNClosedMaximum']+=1
    for row in P['phases']:
        for repeats in (7,15,31,100):
            witness=pumped_ordinary_source(G,row,repeats)
            out,W,Cc,log=standard(witness['values'],(4,1))
            assert W==cutoff6_two_pass_exact_maximum(witness['length'])['maximumMoves']
            assert out==tuple(range(witness['length']))
            cutoff6_comparison_transfer(witness['values'])
            counts['largerAllResidueActualExtremalSources']+=1
    for L in range(1,1001):
        cert=cutoff6_finite_window_density(L)
        literal=max(F(cutoff6_two_pass_exact_maximum(n)['maximumMoves'],n) for n in range(1,L+1))
        assert literal==cert['maximumFiniteDensity']<F(11,6)
        assert cert['missedLeadingPrice']>0
        counts['exactFiniteWindowDensityAndStrictGapChecks']+=1
    for N in (10**6,10**12,10**30):
        for r in range(6):
            value=cutoff6_two_pass_exact_maximum(N+r)
            assert F(11*(N+r),6)-value['maximumMoves']==delta[(N+r)%6]
            counts['hugeNAllResidueExactArithmetic']+=1
    for result in (finite_boundary_deficits(G,C,max_product_states=0),
                   pumpable_boundary_witnesses(G,C,max_product_edges=0),
                   pumped_ordinary_source(G,P['phases'][0],100,max_length=0),
                   rank_path_ordinary_input(G,D['deficits'][0]['witnessEdges'],max_length=0)):
        assert result['status']=='UNKNOWN' and 'deficits' not in result and 'values' not in result and 'phases' not in result
        counts['unknownWithoutBoundaryCostOrInput']+=1
    bad=dict(C);bad['potentialScaled']=[0]*len(G['states'])
    try:finite_boundary_deficits(G,bad)
    except ValueError:counts['invalidDualCertificateRejections']+=1
    else:raise AssertionError('Infeasible all-edge dual accepted')
    badG=dict(G);badG['objective']='comparisons'
    try:finite_boundary_deficits(badG,C)
    except ValueError:counts['comparisonBoundaryModelPremiseRejections']+=1
    else:raise AssertionError('Capped comparison graph treated as move graph')
    certificate=dict(graph=G,cyclePrice=C,finiteBoundary=D,pumpableBoundary=P,affineSpatialSource=spatial,
                     exactAllNFormula=dict(price='11/6',deficits=delta,exceptionalLength=2,exceptionalMaximum=1),
                     scope='Full all-edge dual + all-node shortest-distance lower labels + real paths/pump cycles; ALLN max not inferred from finite tests')
    (ROOT/'scratch-root-finite-boundary-deficit-certificate.json').write_text(json.dumps(encode(certificate),ensure_ascii=False,indent=2),encoding='utf-8')
    result=dict(section=458,counts=dict(counts),strongCutoffExample=dict(generators=tuple(range(6,12)),word=(4,1),
                states=len(G['states']),edges=len(G['edges']),price='11/6',minimumFiniteDeficit='2/3',
                deficitByLengthResidue=delta,pumpBaseLengths=tuple(row['baseLength'] for row in P['phases']),
                maximumDensityAtWindow12=str(cutoff6_finite_window_density(12)['maximumFiniteDensity'])),
                scope='Generic exact finite-boundary and ordinary pumpable paths; cutoff6 fullsorting suffix(4,1) ALLN max strictly below spectral density at EVERY finite N. No matching asymptotic goal claim, not Lean-verified')
    (ROOT/'scratch-root-finite-boundary-deficit-audit.json').write_text(json.dumps(encode(result),ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(encode(result),ensure_ascii=False))

if __name__=='__main__':main()
