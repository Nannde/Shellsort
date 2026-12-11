"""Independent retained/frozen atom reachability and literal numeric audit.

Writes454 audit only. No old mutating driver invoked. General proof
uses at most ONE band edge in a forward path, not finite extrapolation.
"""
from collections import Counter,deque
from itertools import permutations,combinations
from random import Random
from pathlib import Path
import json
from scratch_root_retained_residue_atom_poset import (
    descending_atom_cap,retained_atom_restriction,retained_residue_atom_input,single_retained_divisor_cap,
    ascending_atom_band_lower)

ROOT=Path(__file__).resolve().parent
counts=Counter()

def graph(H,q,r,m,A):
    P=tuple(q*u for u in range(m))+tuple(H+q*v+r for v in range(m));sites=set(P)
    adj={i:[] for i in range(2*H)}
    for i in range(2*H):
        for j in range(i+1,2*H):
            if j-i in A or (i<H<=j and j-i>=H and not(i in sites and j in sites)):
                adj[i].append(j)
    return P,adj

def reachable_pairs(P,adj):
    pairs=set()
    for a,i in enumerate(P):
        seen=set();queue=deque([i])
        while queue:
            for j in adj[queue.popleft()]:
                if j not in seen:seen.add(j);queue.append(j)
        for b,j in enumerate(P):
            if j in seen:pairs.add((a,b))
    return tuple(sorted(pairs))

def ordinary(values,gaps):
    a=list(values);W=C=0
    for g in gaps:
        for i in range(g,len(a)):
            value=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<=value:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=value
    return tuple(a),W,C

def held(values,g):return all(values[i]<values[i+g] for i in range(max(0,len(values)-g)))
def source(m):return tuple(range(2*m-1,0,-2))+tuple(range(2*m-2,-1,-2))

def validate_result(H,q,r,base,A,result,refpairs):
    m=len(base)//2;P,adj=graph(H,q,r,m,A)
    assert result['inducedPairs']==refpairs
    feasible=all(base[a]<base[b] for a,b in refpairs)
    assert (result['status']=='exact_ordinary_atom_witness')==feasible
    if not feasible:
        a,b=result['conflictingBasePair'];path=result['physicalPath']
        assert base[a]>base[b] and path[0]==P[a] and path[-1]==P[b]
        assert all(v in adj[u] for u,v in zip(path,path[1:]))
        counts['independentLiteralBlockedPathCertificates']+=1
        return
    x=result['values'];assert sorted(x)==list(range(2*H))
    assert all(held(x,g) for g in A)
    for i,row in adj.items():
        for j in row:assert x[i]<x[j]
    rank={v:k for k,v in enumerate(sorted(base))}
    for a in range(2*m):
        for b in range(2*m):assert (x[P[a]]<x[P[b]])==(base[a]<base[b])
    counts['ordinaryLinearExtensionRetainedAndOffAtomChecks']+=1

def main():
    rng=Random(454);reports=[];stored=[]
    for H in range(1,17):
        for q in range(1,7):
            for r in range(q):
                physical=max(0,(H-1-r)//q+1)
                if not physical:continue
                families=[(),(H+1,), (2*H,), (q,), (q+1,), (2*q,3*q)]
                families+=tuple((rng.randrange(1,2*H+2),rng.randrange(1,2*H+2)) for _ in range(3))
                for A in families:
                    cap=descending_atom_cap(H,q,r,A);maximum=0
                    for m in range(1,physical+1):
                        P,adj=graph(H,q,r,m,A);ref=reachable_pairs(P,adj)
                        closed=retained_atom_restriction(H,q,r,m,A)
                        assert closed['pairs']==ref
                        counts['literalPositionReachabilityVsClosedAtomRestriction']+=1
                        base=source(m);result=retained_residue_atom_input(H,q,r,base,A)
                        validate_result(H,q,r,base,A,result,ref)
                        if result['status']=='exact_ordinary_atom_witness':
                            maximum=m
                            if len(stored)<300:stored.append((H,q,r,base,A,result))
                        assert (m<=cap['maximumWidth'])==(result['status']=='exact_ordinary_atom_witness')
                        counts['allPhysicalDescendingWidthsVsExactCap']+=1
                    assert cap['maximumWidth']==maximum
                    counts['exactRetainedDescendingMaximumCaps']+=1
    # ALL ordinary base rank arrangements at selected atom geometries.
    # Feasibility uses independently traversed paths, not cap(D_m).
    for H,q,r,m,A in ((5,2,0,3,()),(8,2,0,3,(3,)),(8,3,1,2,(4,)),
                     (9,3,2,3,(5,)),(8,2,1,3,(6,)),(8,2,0,3,(6,9))):
        P,adj=graph(H,q,r,m,A);ref=reachable_pairs(P,adj)
        for base in permutations(range(2*m)):
            result=retained_residue_atom_input(H,q,r,base,A)
            validate_result(H,q,r,base,A,result,ref)
            counts['allSmallBaseInputFeasibilityChecks']+=1
            if result['status']=='exact_ordinary_atom_witness' and rng.randrange(9)==0:
                stored.append((H,q,r,base,A,result))
    # Literal paid prefix, ALL actual band gates, same base projection,
    # repeated/omitted band passes and retained orders at EACH checkpoint.
    for index,(H,q,r,base,A,result) in enumerate(stored):
        m=len(base)//2;P=result['participantPositions'];x=result['values'];N=2*H
        prefix=tuple(A)*2+tuple(reversed(A))
        a,W,C=ordinary(x,prefix)
        assert a==x and W==0 and C==sum(max(0,N-g) for g in prefix)
        counts['actualPaidAcquisitionPrefixFixedPointHistories']+=1
        word=list(range(H));rng.shuffle(word)
        if index%3==0:word=word+word[:H//2]+word[H//2:][::-1]
        b=tuple(base);mapkeys={base[u]:x[P[u]] for u in range(2*m)};tw=0;tc=0;localmoves=0
        for c in word:
            a,fee,cc=ordinary(a,(H+c,));tw+=fee;tc+=cc
            if c in result['realColorMap']:
                d=result['realColorMap'].index(c);b,bfee,bc=ordinary(b,(m+d,));localmoves+=bfee
            else:
                assert fee==0;counts['trueFrozenOffAtomCompletePasses']+=1
            assert all(a[P[u]]==mapkeys[b[u]] for u in range(2*m))
            assert all(held(a,g) for g in A)
            counts['literalRetainedAtomWholePassProjectionChecks']+=1
        assert tw==localmoves and tc==sum(H-c for c in word)
        counts['sameInputArbitraryParentWordTransfers']+=1
    # Show each obstruction channel can independently be decisive.
    examples=[(8,2,0,(3,)),(8,2,0,(6,9)),(8,2,0,(5,7)),(8,2,0,(9,11)),
              (13,4,1,(10,)),(16,3,2,(7,11)),(25,4,1,(12,20))]
    for H,q,r,A in examples:
        cap=descending_atom_cap(H,q,r,A);m=cap['maximumWidth']
        row=dict(H=H,q=q,r=r,retained=A,maximumWidth=m,physicalWidth=cap['physicalWidth'],
                 sameHalfFirst=cap['firstRetainedSameHalfLocalStep'],
                 leastNonmultiple=cap['leastRetainedNonmultiple'],exportCap=cap['offAtomExportWidthCap'],
                 crossFirst=cap['firstRetainedCrossLocalOffset'])
        if m:
            result=retained_residue_atom_input(H,q,r,source(m),A)
            assert result['status']=='exact_ordinary_atom_witness'
            x=result['values'];word=tuple(range(H));out,W,C=ordinary(x,tuple(H+c for c in word))
            assert W==m*(m+1)//2 and C==H*(H+1)//2
            # True larger-N/older-order compatibility, prefix can use
            # A in ANY order, then all oldlongpasses, all scans paid.
            N=3*H+2;padded=x+tuple(range(2*H,N))
            prefix=tuple(A)+tuple(range(N-1,2*H-1,-1))+tuple(reversed(A))
            entered,pw,pc=ordinary(padded,prefix)
            assert entered==padded and pw==0 and pc==sum(max(0,N-g) for g in prefix)
            final,ww,cc=ordinary(entered,tuple(H+c for c in word))
            assert ww==W and final[:2*H]==out and cc==sum(N-H-c for c in word)
            row['actualMovesAtMaximumWidth']=W
            counts['explicitPaidFullPrefixAndLargerNAtomLowerWitnesses']+=1
        reports.append(row)
    # Exhaust ALL full ordinary permutations for one tiny entrance and
    # compare each compatible participant ordering with the constructor.
    for H,q,r,m,A in ((3,2,0,2,()),(3,2,0,2,(3,)),(3,2,1,1,(2,))):
        P,adj=graph(H,q,r,m,A);attained=set()
        for x in permutations(range(2*H)):
            if not all(x[i]<x[j] for i,row in adj.items() for j in row):continue
            ranks={v:k for k,v in enumerate(sorted(x[p] for p in P))}
            attained.add(tuple(ranks[x[p]] for p in P))
            counts['allTinyOrdinaryRetainedFrozenBackgroundInputs']+=1
        for base in permutations(range(2*m)):
            result=retained_residue_atom_input(H,q,r,base,A)
            assert (base in attained)==(result['status']=='exact_ordinary_atom_witness')
            counts['independentAllOrdinaryInputExtensionEquivalences']+=1
    for H in range(1,31):
        for q in range(1,10):
            for r in range(q):
                for g in range(1,2*H+3):
                    formula=single_retained_divisor_cap(H,q,r,g)
                    physical=max(0,(H-1-r)//q+1);best=0
                    for m in range(1,physical+1):
                        # Direct divisibility constraints and retained
                        # generator/off-atom connector, no inverse formula.
                        same=any(q*k%g==0 for k in range(1,m))
                        cross=any((H+r+q*k)%g==0 for k in range(m))
                        export=g%q!=0 and r+q*(m-1)>=g
                        if not(same or cross or export):best=m
                    assert best==formula['maximumWidth']
                    counts['singleDivisorClosedArithmeticVsLiteralDivisibilityCaps']+=1
    for H,q,r,g in ((10**12,16,3,10**6+3),(10**18+7,64,1,1024),
                     (10**20+1,37,5,10**9+7),(10**24,1,0,10**12+1)):
        formula=single_retained_divisor_cap(H,q,r,g)
        p=formula['firstRetainedSameHalfLocalStep'];cross=formula['firstRetainedCrossLocalOffset']
        assert q*p%g==0
        if cross is not None:assert (H+r+q*cross)%g==0
        assert formula['maximumWidth']<=p
        counts['hugeAllNExactArithmeticNoArrayCalibrations']+=1
    # ALL-t analytic family: H=4t, old g=2t-1 is coprime to H.
    # Exact isolated D_t survives a REAL completed nondivisor prefix;
    # final gap1 completes the same ordinary input, fees never subtracted.
    from math import gcd
    for t in range(2,34):
        H=4*t;g=2*t-1;N=2*H
        cap=single_retained_divisor_cap(H,2,0,g)
        assert gcd(g,H)==1 and cap['maximumWidth']==t
        result=retained_residue_atom_input(H,2,0,source(t),(g,))
        assert result['status']=='exact_ordinary_atom_witness'
        x=result['values'];entered,pw,pc=ordinary(x,(g,))
        assert entered==x and pw==0 and pc==N-g
        word=tuple(sorted(range(H),key=lambda d:(-((d+1)&-(d+1)).bit_length(),d)))
        band,bw,bc=ordinary(entered,tuple(H+d for d in word))
        assert bw==t*(t+1)//2 and bc==H*(H+1)//2
        final,sw,sc=ordinary(band,(1,))
        assert final==tuple(range(N)) and pw+bw+sw>=t*(t+1)//2
        counts['coprimePaidPrefixBandAndActualSortingSuffixFamilies']+=1
    for H in range(2,13):
        for q in (2,3,4):
            for r in range(min(q,H)):
                for t in range(10):
                    A=(rng.randrange(1,2*H+2),rng.randrange(1,2*H+2))
                    word=list(range(H));rng.shuffle(word)
                    if t%3==0:word=word[:H//2]
                    if t%3==1:word+=word[:H//2]
                    cert=ascending_atom_band_lower(H,q,r,A,word)
                    if cert['status']=='NOT_APPLICABLE':
                        counts['lowerCertificateAbsenceNotScheduleUpper']+=1;continue
                    assert cert['status']=='certified_actual_band_and_full_suffix_lower'
                    x=cert['values'];entry,pw,pc=ordinary(x,A+tuple(reversed(A)))
                    assert entry==x and pw==0
                    out,bw,bc=ordinary(entry,tuple(H+c for c in word))
                    assert bw==cert['actualBandMoves'] and bc==cert['bandKeyComparisons']
                    final,sw,sc=ordinary(out,(1,))
                    assert final==tuple(range(2*H)) and bw+sw>=cert['actualBandMoves']
                    counts['certifiedWholeWordLowerOracleActualSortingHistories']+=1
    for result in (descending_atom_cap(8,2,0,(3,),max_sites=2),
                   retained_atom_restriction(8,2,0,2,(3,),max_sites=2),
                   retained_residue_atom_input(8,2,0,source(2),(3,),max_sites=2),
                   ascending_atom_band_lower(8,2,0,(3,),tuple(range(8)),max_sites=2)):
        assert result['status']=='UNKNOWN' and 'values' not in result and 'maximumWidth' not in result and 'pairs' not in result and 'actualBandMoves' not in result
        counts['unknownWithoutWitnessOrFeasibilityAnswer']+=1
    for args in ((0,2,0,()),(8,0,0,()),(8,2,2,()),(8,2,0,(0,))):
        try:descending_atom_cap(*args)
        except ValueError:counts['invalidModelRejections']+=1
        else:raise AssertionError('Invalid model accepted')
    try:ascending_atom_band_lower(8,2,0,(3,),(8,))
    except ValueError:counts['invalidModelRejections']+=1
    else:raise AssertionError('Nonband offset accepted')
    result=dict(section=454,counts=dict(counts),retainedAtomExamples=reports,
                scope='Exact induced atom position poset and isolated D_m capacity, with actual retained-prefix fixed points; rejects only isolated witnesses, no generic upper, not Lean-verified')
    (ROOT/'scratch-root-retained-residue-atom-poset-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
