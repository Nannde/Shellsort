"""Independent ordinary insertion, numerical child graph and exact law audit.

No old kernels or verifiers imported. Distribution recursion is compared
to complete standard insertion words and conditional-prefix replay.
"""
from pathlib import Path
from itertools import permutations
from fractions import Fraction as F
from collections import Counter
from random import Random
import json


def source(H):return list(range(2*H-1,0,-2))+list(range(2*H-2,-1,-2))


def color(x,H,d):
    a=list(x);fee=0;gap=H+d
    for i in range(gap,2*H):
        key=a[i];j=i
        while j>=gap and a[j-gap]>key:
            a[j]=a[j-gap];j-=gap;fee+=1
        a[j]=key
    return a,fee


def run(x,H,word):
    a=list(x);fee=0
    for d in word:
        a,c=color(a,H,d);fee+=c
    return a,fee


def child(H,d):
    if 2*d+1<H:return H-2*d-1,0,2*d+1,2*d+1,2*d+1
    if 2*d>H:return 2*d-H,H-d,H-d,2*(H-d),0
    return 0,0,0,0,0


def main():
    rng=Random(399)
    graphchecks=valuechecks=embeddedhistories=0
    for H in range(1,61):
        sizes=[]
        for d in range(H):
            y,cost=color(source(H),H,d);assert cost==H-d
            for i in range(H):
                assert y[i]==(2*H-2-2*i-2*d if i<H-d else 2*H-1-2*i)
                assert y[H+i]==(2*H-2-2*i if i<d else 2*H-1-2*i+2*d)
                valuechecks+=2
            K,L,R,offset,shift=child(H,d);sizes.append(K)
            E={(i,j) for i in range(H) for j in range(i,H) if y[i]>y[H+j]}
            assert E=={(L+i,R+j) for i in range(K) for j in range(i,K)}
            expected=source(K)
            assert [y[L+i]-offset for i in range(K)]+[y[H+R+j]-offset for j in range(K)]==expected
            assert all(shift+c!=d for c in range(K))
            assert H-d+(K+1)//2>=(H+1)//2
            graphchecks+=1
            if H<=20 or d in {0,H//2,H-1}:
                word=[e for e in range(H) if e!=d];rng.shuffle(word)
                restricted=[e-shift for e in word if shift<=e<shift+K]
                actual,w=run(y,H,word)
                reference,w0=run(source(K),K,restricted)
                assert w==w0
                assert [actual[L+i]-offset for i in range(K)]+[actual[H+R+j]-offset for j in range(K)]==reference
                embeddedhistories+=1
        assert sorted(sizes)==list(range(H))
    # Probability polynomials are computed from the FIRST-COLOR recursion.
    laws=[{0:F(1)}]
    for H in range(1,81):
        dist=Counter()
        for d in range(H):
            K=child(H,d)[0]
            for fee,p in laws[K].items():dist[H-d+fee]+=p/H
        laws.append(dict(dist))
        assert sum(dist.values())==1
        assert sum(fee*p for fee,p in dist.items())==H
        assert min(dist)==(H+1)//2 and max(dist)==H*(H+1)//2
    fullwords=prefixchecks=0;reports=[]
    for H in range(1,9):
        histogram=Counter()
        for word in permutations(range(H)):
            _,fee=run(source(H),H,word);histogram[fee]+=1;fullwords+=1
            # Independently follow the real numeric child through each
            # effective event, retaining mapped colors and paid first fee.
            K=H;future=list(word);charged=0
            while K:
                d=future[0];nxt,L,R,offset,shift=child(K,d)
                charged+=K-d
                future=[e-shift for e in future[1:] if shift<=e<shift+nxt]
                assert len(future)==nxt
                K=nxt;prefixchecks+=1
            assert charged==fee
        num=sum(histogram.values())
        assert {fee:F(n,num) for fee,n in histogram.items()}==laws[H]
        reports.append(dict(H=H,words=num,mean=str(sum(F(k*v,num) for k,v in histogram.items())),
                            min=min(histogram),max=max(histogram),supportSize=len(histogram)))
    conditional=0
    for H in range(1,6):
        for d in range(H):
            y,fee=color(source(H),H,d);total=0;words=0
            for suffix in permutations([e for e in range(H) if e!=d]):
                _,c=run(y,H,suffix);total+=c;words+=1
            assert F(total,words)==child(H,d)[0];conditional+=1
    audit=dict(scope='Actual descending-parity one-child recursion and exact uniform-COLOR distribution; closed family only',
               leanVerified=False,firstColorNumericGraphChecks=graphchecks,
               exactFirstPassSlotValues=valuechecks,sameWordNumericalChildHistories=embeddedhistories,
               rationalFullDistributionSizes=80,completeOrdinaryColorWords=fullwords,
               effectiveChildPrefixChecks=prefixchecks,completeConditionalFirstColorLaws=conditional,
               exactDistributionReports=reports,allSizeMean='E_WORD W(D_H)=H',
               deterministicRange='ceil(H/2) <= W <= H(H+1)/2, both attained',
               unresolved='General jointly compatible input potential and full main/secondary bounds')
    Path('scratch-root-descending-parity-one-child-random-orbit-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
