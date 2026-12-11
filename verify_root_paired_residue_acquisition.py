"""NEW465 driver: writes NEW audit only; freeze after registration.

Literal ordinary arrays check complementary pair identities, actual
fixed-prefix isolation, joint semigroup support, and two-small-gap bound.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations,combinations
from math import gcd
from collections import Counter
from random import Random
import heapq,json
from scratch_root_paired_residue_acquisition import (
    complementary_residue_sources,two_small_gap_budget,essential_small_gap_source)
from scratch_root_paid_single_connector_band import square_root_connector_package

counts=Counter();rng=Random(465)
def insertion(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<=key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return tuple(a),W,C
def held(x,g):return all(x[i]<x[i+g]for i in range(max(0,len(x)-g)))
def admissible(x,H):return held(x,H)and all(held(x,g)for g in range(2*H,len(x)))
def whole_word(x,word):
    a=x;W=C=0
    for g in word:a,w,c=insertion(a,g);W+=w;C+=c
    return a,W,C

# Full complementary identity and ONE initial p-sorted source, no state reset.
for H in range(2,15):
    for p in range(1,H+1):
        for q in range(1,H):
            if q%p==0:continue
            for N in(2*H,2*H+1,4*H+3):
                r=complementary_residue_sources(N,H,p,q);assert r['status']=='exact_complementary_residue_sources'
                observed=[]
                for x in r['inputs']:
                    assert held(x,p)and all(held(x,g)for g in range(H,N))and admissible(x,H)
                    after,w,c=insertion(x,q);observed.append(w)
                    assert held(after,p)and held(after,q)and all(held(after,g)for g in range(H,N))
                    counts['literalComplementaryActualPasses']+=1
                assert tuple(observed)==r['sourceTargetMoves']and sum(observed)==r['pairMoveSum']
                x=r['chosenInput'];after,w,c=insertion(x,q)
                assert c>=r['comparisonChargeLower']
                others=list(range(p,H,p))+rng.choices(range(H,N),k=4)
                # Remove target if it happened to be an allowed p multiple (already rejected).
                assert q not in others
                word=others+[q,q]+others[:3];rng.shuffle(word)
                a=x;W=C=0;first=True
                for g in word:
                    a,u,v=insertion(a,g);W+=u;C+=v
                    if g==q and first:assert u==w;first=False
                    else:assert u==0
                    counts['literalIsolatedWholeWordPasses']+=1
                assert W==w and C==c+(word.count(q)-1)*(N-q)+sum(N-g for g in word if g!=q)
                counts['sameInitialInputArbitraryInterleavingIsolations']+=1

def omission_witness(N,H,p,q,b):
    gaps={p,q,H}|(set(range(H,N))-{b});edges=[set()for _ in range(N)];deg=[0]*N
    for g in gaps:
        for i in range(N-g):edges[i].add(i+g)
    edges[b].add(0)
    for row in edges:
        for j in row:deg[j]+=1
    queue=[i for i in range(N)if not deg[i]];heapq.heapify(queue);order=[]
    while queue:
        i=heapq.heappop(queue);order.append(i)
        for j in edges[i]:
            deg[j]-=1
            if not deg[j]:heapq.heappush(queue,j)
    assert len(order)==N
    x=[0]*N
    for rank,i in enumerate(order):x[i]=rank
    return tuple(x)

# Joint obligations, not sum of independent one-gap primitive windows.
for H in range(2,41):
    for N in(2*H,3*H+1):
        for p in range(2,H+1):
            for q in range(1,p):
                b=two_small_gap_budget(N,H,q,p);d=b['closureData']
                assert q-d['primitiveCount']<=2+(H+q-1)//p
                assert b['coherentSourceComparisonLower']**2>=F(N*N*H,128**2)
                counts['allPairsAllNJointScanChargeInequalities']+=1
                if H<=10:
                    r=complementary_residue_sources(N,H,p,q);x=r['chosenInput']
                    word=list(d['basis'])+[q,q]
                    if p<H:word+=[p,p]
                    rng.shuffle(word);a,W,C=whole_word(x,word)
                    assert C>=b['coherentSourceComparisonLower']
                    assert all(held(a,g)for g in range(H,2*H))
                    counts['actualJointClosureAndLowerWholeWords']+=1
                    for missing in d['basis']:
                        x=omission_witness(N,H,p,q,missing)
                        assert held(x,p)and held(x,q)and admissible(x,H)and x[0]>x[missing]
                        other=list(range(H,N));other.remove(missing);other+=[p,q,p,q];rng.shuffle(other)
                        a,W,C=whole_word(x,other);assert a==x and W==0
                        counts['jointPrimitiveOmissionActualFixedPoints']+=1
        upper=square_root_connector_package(N,H)
        assert upper['allEntryComparisonUpper']**2<=49*N*N*H
        counts['allowedOneGapUpperForTwoGapClass']+=1

# ALL tiny ordinary entrance arrays, canonical and nonmonotone two-gap closure.
for N in range(4,9):
    H=N//2;entries=[x for x in permutations(range(N))if admissible(x,H)]
    for p in range(2,H+1):
        for q in range(1,p):
            b=two_small_gap_budget(N,H,q,p);B=b['closureData']['basis']
            for word in((p,q)+B,(q,)+B+(p,)):
                maximum=0
                for x in entries:
                    a,W,C=whole_word(x,word);assert all(held(a,g)for g in range(H,2*H));maximum=max(maximum,C)
                    counts['allTinyTwoConnectorClosureHistories']+=1
                assert maximum>=b['coherentSourceComparisonLower']
                counts['independentTinyWholeWordWorstLowerChecks']+=1

# General gcd-essential small gap: all OTHER actual passes are fixed.
examples=[(16,(6,10,15),6),(20,(4,6,9),4),(24,(6,10,15),10),
          (24,(1,2,4,8,16),1),(32,(1,3,6,9,12,15),1)]
for H,A,target in examples:
    for N in(2*H,2*H+1,5*H+3):
        r=essential_small_gap_source(N,H,A,target);assert r['status']=='exact_complementary_residue_sources'
        x=r['chosenInput'];word=list(A)*2+rng.choices(range(H,N),k=8);rng.shuffle(word)
        after,w,c=insertion(x,target);a,W,C=whole_word(x,word)
        assert W==w and C>=w
        assert all(held(x,g)for g in A if g!=target)
        if 2*target<=H:assert W>=F(N*H,32*target)
        counts['generalGcdEssentialActualWholeWords']+=1

# Unrestricted full sort words: non1 small gcd can be essential even when
# all non1 gaps together have gcd1 due to coprime LARGE gaps.
for H in(8,12,16,24,32):
    N=2*H+1;A=(1,2,4);r=essential_small_gap_source(N,H,A,1);x=r['chosenInput']
    large=[H+1,H+2];word=list(A)+large+[1,2,H];rng.shuffle(word)
    g=0
    for s in word:
        if s!=1:g=gcd(g,s)
    assert g==1
    a,W,C=whole_word(x,word)
    assert a==tuple(range(N))and W>=F(N*H,32)
    counts['scaleLocalGcdFullSortMoveLowerWitnesses']+=1

for r in(essential_small_gap_source(32,16,(1,2,3),1),essential_small_gap_source(32,16,(2,3,5),2)):
    assert r['status']=='NO_GCD_CERTIFICATE'and not any(k in r for k in('inputs','chosenInput','pairMoveSum'))
counts['gcdRobustThreeGapMethodBoundaryChecks']=2
for r in(complementary_residue_sources(20,8,5,3,max_sites=1),complementary_residue_sources(20,8,5,3,max_pair_tests=0),two_small_gap_budget(20,8,3,5,max_span=1)):
    assert r['status']=='UNKNOWN'and not any(k in r for k in('inputs','chosenInput','coherentSourceComparisonLower'))
counts['unknownWithoutSourceOrCostChecks']=3
out=dict(section=465,counts=dict(counts),twoGapArchitecture='N sqrt(H)/128 <= OPT_atmost2 <= 7N sqrt(H), ALLN>=2H>=4; any large-gap interleaving/repeats',
         pairedIdentity='Wq(Xplus)+Wq(Xminus)=floor(N/H)(I(H,q)-I(H,lcm(p,q)))+I(r,q)-I(r,lcm(p,q))',
         generalActualMoveGate='Other-small-gap gcd d does not divide target g: one paired source fixes ALL other passes, target moves >=NH/(32g) when g<=H/2',
         unrestrictedScope='Full sorting words whose non1 gaps belowH have gcd>1 require worst moves>=NH/32; global large-gap coprimality does not remove the local atom',
         limits='Not an all-schedule matching bound; arbitrary three-or-more small gaps with robust gcd remain outside this proof. Not uniform INPUT average lower.',notLeanVerified=True)
Path('scratch-root-paired-residue-acquisition-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out))
