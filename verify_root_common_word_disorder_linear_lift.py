"""Independent literal common-word ordered rank-block macro simulation.

No old constructor/kernel/event DP/verifier import. Full standard passes.
"""
from pathlib import Path
from itertools import permutations
from fractions import Fraction
from collections import Counter
import random
import json


def lift(z,k):
    h=len(z)//2
    return [2*h*b+z[i] for b in range(k) for i in range(h)]+[
            2*h*b+z[h+i] for b in range(k) for i in range(h)]


def insertion(x,g):
    a=list(x);W=C=0;pairs=[]
    for i in range(g,len(a)):
        j=i
        while j>=g:
            C+=1
            if a[j-g]<a[j]:break
            pairs.append((j-g,j,a[j-g],a[j]))
            a[j-g],a[j]=a[j],a[j-g];j-=g;W+=1
    return a,W,C,pairs


def run_paired(z,k,global_diagonals,counters):
    h=len(z)//2;H=h*k;base=list(z);whole=lift(z,k);Wbase=Wwhole=0
    for delta in global_diagonals:
        whole,w,c,pairs=insertion(whole,H+delta)
        assert c==H-delta
        assert all(u<h*k<=v and u//h==(v-H)//h for u,v,a,b in pairs)
        for u,v,a,b in pairs:
            block=u//h
            assert 2*h*block<=a<2*h*(block+1) and 2*h*block<=b<2*h*(block+1)
            counters['successfulBlockPairs']+=1
        if delta<h:
            base,wbase,cbase,_=insertion(base,h+delta)
            assert w==k*wbase and cbase==h-delta;Wbase+=wbase
        else:assert w==0
        assert whole==lift(base,k)
        counters['completePasses']+=1;counters['checkpointIdentities']+=1
        Wwhole+=w
    assert Wwhole==k*Wbase
    counters['wholeHistories']+=1
    return Wbase,Wwhole


def main():
    counters=dict(successfulBlockPairs=0,completePasses=0,checkpointIdentities=0,wholeHistories=0)
    z=[8,6,9,10,11,12,13,0,1,2,3,4,7,5];h=7
    y=sorted(z[:h])+sorted(z[h:]);sums=[0,0];histogram=Counter();count=0
    k=2;H=k*h
    # Complete full global orders using each possible relevant permutation.
    # Other global colors are inert on this input, so placing them first
    # covers their effect pointwise without claiming all14! words enumerated.
    for local in permutations(range(h)):
        word=list(range(h,H))+list(local)
        oldbase,oldwhole=run_paired(z,k,word,counters)
        sortedbase,sortedwhole=run_paired(y,k,word,counters)
        assert oldwhole==k*oldbase and sortedwhole==k*sortedbase
        sums[0]+=oldwhole;sums[1]+=sortedwhole
        histogram[oldwhole-sortedwhole]+=1;count+=1
    assert count==5040 and sums==[2*53556,2*53550]
    assert Fraction(sums[0]-sums[1],count)==Fraction(2,840)
    assert dict(histogram)=={-8:130,-6:10,-4:218,-2:746,0:2499,2:1176,4:241,8:20}

    rng=random.Random(390061);sample_orders=0
    for k in [1,2,3,4,8,16]:
        H=k*h
        for trial in range(16):
            word=list(range(H));rng.shuffle(word)
            base,w=run_paired(z,k,word,counters)
            sortedbase,wsorted=run_paired(y,k,word,counters)
            assert w-wsorted==k*(base-sortedbase);sample_orders+=1
    # General simulation checks other base inputs; no special H7 pattern
    # property is used by the exact ordered-rank-block induction.
    generic=0
    for h in range(1,6):
        for k in [1,2,3,5]:
            for trial in range(8):
                a=list(range(2*h));rng.shuffle(a)
                word=list(range(h*k));rng.shuffle(word)
                run_paired(a,k,word,counters);generic+=1
    coefficient_laws=0
    for k in range(1,1025):
        H=7*k;N=14*k
        original=Fraction(k*53556,5040);sortedmean=Fraction(k*53550,5040)
        assert original-sortedmean==Fraction(k,840)==Fraction(N,11760)
        assert Fraction(-1,12)*k+2*Fraction(23,560)*k==Fraction(-k,840)
        coefficient_laws+=1
    audit=dict(scope='Exact shared-word ordered-block simulation gives linear SAME-halves '
                     'expectation excess; does not imply excess over global sorted envelope at all H.',
               leanVerified=False,allRelevantBaseOrderCount=count,
               nontrivialLiftFactorForAllRelevantOrders=2,
               exactLiftedComparativeTotals=sums,exactLiftedExpectationExcess='1/420',
               sampledFullGlobalOrders=sample_orders,genericOtherBaseSimulationCases=generic,
               infiniteFamilyRationalParameterChecks=coefficient_laws,
               exactLiftedDifferenceHistogram={str(v):c for v,c in sorted(histogram.items())},
               **counters)
    Path('scratch-root-common-word-disorder-linear-lift-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
