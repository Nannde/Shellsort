"""Independent literal paid recursive acquisition and exact scan audit.

Writes457audit only. Full words built recursively without the formula;
allsmall inputs actually sorted. Scan Bellman checked independently.
No old mutating verifier run. New not Lean-verified.
"""
from itertools import permutations
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
from random import Random
import json
from scratch_root_recursive_divisor_closure_scan import (
    recursive_closure_scan,recursive_closure_word,binary_recursive_closure_bounds,
    radix_scan_replacement_gap,recursive_closure_for_length)

ROOT=Path(__file__).resolve().parent;counts=Counter()

def compositions(K):
    if K==0:yield ();return
    for k in range(1,K+1):
        for tail in compositions(K-k):yield (k,)+tail

def reference_word(bits):
    if not bits:return ()
    k=bits[0];q=1<<k;n=1<<sum(bits)
    prefix=tuple(q*g for g in reference_word(bits[1:]))
    tail=[];H=n//2
    while H>=q:
        tail.extend(H+r for r in range(q-1,0,-1));H//=2
    tail.extend(range(q-1,0,-1))
    return prefix+tuple(tail)

def standard(values,word,*,perpass=False):
    a=list(values);W=C=0;events=[]
    for g in word:
        fee=cc=0
        for i in range(g,len(a)):
            v=a[i];j=i
            while j>=g:
                cc+=1
                if a[j-g]<=v:break
                a[j]=a[j-g];j-=g;fee+=1
            a[j]=v
        W+=fee;C+=cc
        if perpass:events.append((g,fee,cc,tuple(a)))
    return tuple(a),W,C,tuple(events)

def held(x,g):return all(x[i]<x[i+g] for i in range(max(0,len(x)-g)))

def audit_full_input(x,bits,cert):
    N=len(x);word=cert['gaps'];out,W,C,events=standard(x,word,perpass=True)
    assert out==tuple(range(N)) and C>=cert['mandatoryScans']
    assert C<=W+cert['mandatoryScans']
    # All prefix costs are present in this ONE full-array history.
    for group in cert['groups']:
        D=group['physicalScale'];q=group['radix'];n=group['localLength']
        a=x if group['wordStart']==0 else events[group['wordStart']-1][3]
        assert held(a,D*q)
        for band in group['bands']:
            H=band['localH']
            after=events[band['wordEnd']-1][3]
            assert all(held(after,D*g) for g in range(H,n))
            counts['actualUniversalBandClosureCheckpoints']+=1
        after=events[group['wordEnd']-1][3]
        assert held(after,D)
        counts['actuallyPaidRecursiveDivisorAcquisitionStages']+=1
    if all(k==1 for k in bits):
        bound=binary_recursive_closure_bounds(sum(bits))
        assert W<=bound['actualWorstMovesUpper'] and C<=bound['actualWorstComparisonsUpper']
        assert all(fee<=N//2 for g,fee,cc,a in events)
        counts['actualBinaryPerPassMatchingBounds']+=len(events)
    counts['ordinaryWholeSortingHistories']+=1
    counts['actualCompleteInsertionPasses']+=len(events)

def main():
    rng=Random(457);reports=[]
    for K in range(1,8):
        N=1<<K;best=None;minbits=[]
        for bits in compositions(K):
            word=reference_word(bits)
            formula=recursive_closure_scan(bits);cert=recursive_closure_word(bits)
            assert cert['status']=='exact_sorting_word' and cert['gaps']==word
            actualscan=sum(N-g for g in word)
            assert actualscan==formula['mandatoryScans']==cert['mandatoryScans']
            assert len(word)==len(set(word))==formula['passCount']
            assert all(1<=g<N for g in word) and word[-1]==1
            tail=bits[:-1]+((bits[-1]-1,) if bits[-1]>1 else ())
            assert tuple(g for g in word if g<N//2)==reference_word(tail)
            counts['exactHalfRestrictionDropsFinalRadixUnit']+=1
            if best is None or actualscan<best:best=actualscan;minbits=[bits]
            elif actualscan==best:minbits.append(bits)
            counts['ALLRadixCompositionsLiteralWordsAndScanSums']+=1
            if K<=3:
                xs=permutations(range(N))
            else:
                xs=(tuple(range(N)),tuple(reversed(range(N))))+tuple(tuple(rng.sample(range(N),N)) for _ in range(3))
            for x in xs:audit_full_input(x,bits,cert)
        expected=N*K*(K-1)//2+K
        assert best==expected
        assert (1,)*K in minbits
        if K>=2:assert (1,)*(K-2)+(2,) in minbits
        assert len(minbits)==(1 if K==1 else 2)
        reports.append(dict(log2N=K,N=N,minimumMandatoryScans=best,optimalRadixExponents=minbits))
        counts['ALLCompositionsExactScanMinimumAndEqualityCases']+=1
    # Independent finite Bellman over radix choices, no word enumeration
    # and no closedminimum assumption; exact direct stage gap sums.
    minimum={0:F(0)};mincount={0:0}
    for K in range(1,21):
        N=1<<K;choices=[];counts_choices=[]
        for k in range(1,K+1):
            q=1<<k;R=K-k
            # Explicit sum over every representative/window, not the
            # normalized stage formula under test.
            stage=[r for r in range(1,q)]
            H=q
            while H<N:stage.extend(H+r for r in range(1,q));H*=2
            stageprice=F(sum(N-g for g in stage),N)
            choices.append(stageprice+minimum[R])
            counts_choices.append(len(stage)+mincount[R])
            gap=radix_scan_replacement_gap(k,R)
            assert gap['normalizedScanGap']==stageprice+F(R*(R-1),2)+F(R,1<<R)-F(K*(K-1),2)-F(K,1<<K)
            assert gap['zeroGap']==(k==1 or(k==2 and R==0))
            counts['exactSingleRadixReplacementAndEqualityChecks']+=1
        minimum[K]=min(choices);mincount[K]=min(counts_choices)
        assert minimum[K]==F(K*(K-1),2)+F(K,1<<K)
        assert mincount[K]==K*(K+1)//2
        counts['IndependentFiniteRadixBellmanOptima']+=1
    for k in range(1,65):
        for R in range(65):
            cert=radix_scan_replacement_gap(k,R)
            assert cert['normalizedScanGap']>=0
            assert cert['zeroGap']==(k==1 or(k==2 and R==0))
            counts['largerExactRationalReplacementGapDiagnostics']+=1
    for K in (32,64,128,512,1024):
        bits=(1,)*K;closed=recursive_closure_scan(bits)
        bound=binary_recursive_closure_bounds(K)
        assert closed['mandatoryScans']==bound['mandatoryScans']
        assert closed['passCount']==bound['passCount']
        assert bound['actualWorstComparisonsUpper']==bound['mandatoryScans']+bound['actualWorstMovesUpper']
        counts['hugeNExactPaidClassArithmeticChecks']+=1
    for N in range(2,66):
        K=(N-1).bit_length();M=1<<K
        for bits in compositions(K):
            cert=recursive_closure_for_length(N,bits)
            assert cert['status']=='exact_ANYN_paid_class_word'
            assert cert['gaps']==tuple(g for g in reference_word(bits) if g<N)
            assert cert['mandatoryScans']==sum(N-g for g in cert['gaps'])
            assert cert['mandatoryScans']>=cert['uniformClassScanLower']
            if N<=7 and N not in (2,4):xs=permutations(range(N))
            else:xs=(tuple(range(N)),tuple(reversed(range(N))),tuple(rng.sample(range(N),N)))
            for x in xs:
                final,W,C,events=standard(x,cert['gaps'],perpass=True)
                assert final==tuple(range(N)) and C>=cert['mandatoryScans']>=cert['uniformClassScanLower']
                padded=x+tuple(range(N,M));out,wp,cp,_=standard(padded,reference_word(bits))
                assert out==tuple(range(M)) and wp==W
                if all(k==1 for k in bits):
                    assert all(fee<=M//2 for g,fee,cc,a in events)
                    assert W<=cert['actualWorstMovesUpper'] and C<=cert['actualWorstComparisonsUpper']
                    counts['ANYNBinaryPerPassAndComparisonBounds']+=1
                counts['originalNActualSortingAndTruePaddingMoveChecks']+=1
            counts['ALLNAndRadixLayoutsOriginalScanLowerChecks']+=1
    for bad in (recursive_closure_for_length(9,max_passes=0),):
        assert bad['status']=='UNKNOWN' and 'gaps' not in bad and 'mandatoryScans' not in bad
        counts['unknownWithoutWordOrCost']+=1
    for result in (recursive_closure_word((10,),max_passes=1),recursive_closure_scan((20,),max_bits=1),
                   binary_recursive_closure_bounds(20,max_bits=1)):
        assert result['status']=='UNKNOWN' and 'gaps' not in result and 'mandatoryScans' not in result and 'actualWorstMovesUpper' not in result
        counts['unknownWithoutWordOrCost']+=1
    for args in ((),(0,),(-1,),(1,0)):
        try:recursive_closure_scan(args)
        except ValueError:counts['invalidModelRejections']+=1
        else:raise AssertionError('Bad radix layout accepted')
    result=dict(section=457,counts=dict(counts),exactClassScanMinima=reports,
                scope='Specified recursive power-of2 divisor acquisition + dyadic primitive band reps + DENSE terminal cleanup; exact all-layout scanminimum, actual prefix paid. Not ALL schedules lower or improved Pratt record; not Lean-verified')
    (ROOT/'scratch-root-recursive-divisor-closure-scan-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
