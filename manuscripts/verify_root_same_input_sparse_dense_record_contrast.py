"""Independent SAME-input full/restricted words and participant checkpoints.

No frozen kernels/verifiers imported. Literal standard insertion and
direct D array matching separately test the exact embedding.
"""
from pathlib import Path
from itertools import permutations
from fractions import Fraction as F
from math import factorial
from random import Random
import json


def evens(n):return list(range(2*n-2,-1,-2))+list(range(2*n-1,0,-2))
def D(k):return list(range(2*k-1,0,-2))+list(range(2*k-2,-1,-2))


def insertion(x,g):
    y=list(x);fee=cmp=0
    for i in range(g,len(y)):
        key=y[i];j=i
        while j>=g:
            cmp+=1
            if y[j-g]<key:break
            y[j]=y[j-g];j-=g;fee+=1
        y[j]=key
    return y,fee,cmp


def run(x,n,word):
    W=C=0;y=list(x)
    for a in word:y,w,c=insertion(y,n+a);W+=w;C+=c
    return y,W,C


def main():
    fullhistories=checkpoints=0;dense=[]
    for n in range(1,9):
        k=n-1;initial=evens(n);total=0;costs=[]
        for word in permutations(range(n)):
            y=initial.copy();z=D(k);fee=localfee=0
            for d in word:
                y,w,_=insertion(y,n+d);fee+=w
                if d:
                    # Independent comparator loops on D's local slots.
                    c=d-1
                    for i in range(k-c):
                        j=k+i+c
                        if z[i]>z[j]:z[i],z[j]=z[j],z[i];localfee+=1
                else:assert w==0
                assert [v-1 for v in y[:n-1]+y[n+1:]]==z
                assert y[n-1]==0 and y[n]==2*n-1
                assert fee==localfee;checkpoints+=1
            costs.append(fee);total+=fee;fullhistories+=1
        assert F(total,len(costs))==n-1
        assert min(costs)==n//2 and max(costs)==n*(n-1)//2
        dense.append(dict(n=n,words=len(costs),exactMean=str(F(total,len(costs))),min=min(costs),max=max(costs)))
    sparsehistories=0;extremal=0;coupledexample=None
    for p in range(1,6):
        offsets=[4**j for j in range(p)];n=2*offsets[-1]
        total=0;costs=[]
        for word in permutations(offsets):
            _,cost,C=run(evens(n),n,word)
            M=0;recordcost=0
            for a in word:
                if a>M:recordcost+=n-a;M=a
            assert cost==recordcost
            assert C==p*n-sum(offsets)
            total+=cost;costs.append(cost);sparsehistories+=1
        assert min(costs)==n-offsets[-1] and max(costs)==p*n-sum(offsets)
        assert F(total,len(costs))==sum((F(n-a,p-j) for j,a in enumerate(offsets)),F(0))
        _,desc,_=run(evens(n),n,list(reversed(offsets)))
        _,asc,_=run(evens(n),n,offsets)
        assert desc==min(costs) and asc==max(costs);extremal+=2
    # Complete uniform coupled enumeration at small n where the SAME sparse
    # source already has strictly higher mean than the full support.
    n=8;offsets={1,4};diff=0
    for word in permutations(range(n)):
        restricted=[d for d in word if d in offsets]
        _,full,Cfull=run(evens(n),n,word)
        _,sparse,Csparse=run(evens(n),n,restricted)
        diff+=sparse-full
        assert Cfull==n*(n+1)//2 and Csparse==2*n-5
        if sparse>full and coupledexample is None:
            coupledexample=dict(n=n,fullWord=list(word),sparseRestriction=restricted,
                                fullMoves=full,sparseMoves=sparse)
    assert coupledexample is not None
    assert F(diff,factorial(n))==F(1,2) # sparse15/2 versus dense7
    rng=Random(413);samples=0
    for n in [16,32,64]:
        p=1
        while 2*4**p<=n:p+=1
        offsets={4**j for j in range(p)}
        for _ in range(12):
            word=list(range(n));rng.shuffle(word);restricted=[d for d in word if d in offsets]
            _,w,_=run(evens(n),n,restricted)
            M=record=0
            for a in restricted:
                if a>M:record+=n-a;M=a
            assert w==record;samples+=1
    audit=dict(scope='Same-input exact full-support D embedding versus sparse lacunary record law; no support-monotone expected MOVE lower',
               leanVerified=False,completeDenseColorHistories=fullhistories,
               exactDenseParticipantCheckpoints=checkpoints,denseReports=dense,
               completeSparseRecordHistories=sparsehistories,exactSparseExtremalOrderChecks=extremal,
               completeCoupledFullSparseHistories=factorial(8),exactCoupledExpectedMoveReduction='1/2',
               coupledAttainingReduction= coupledexample,largerSampledSparseRestrictions=samples,
               allSizeDenseMean='n-1',allSizeSparseMean='sum_j(n-4^j)/(p-j)',
               arbitrarySparseLaw='E W=sum_j(n-4^j)P(offset j precedes all larger selected offsets)',
               boundary='More passes can suppress future moves, but full macro scans quadratic; no uniform-INPUT average TOTAL or final optimum theorem')
    Path('scratch-root-same-input-sparse-dense-record-contrast-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
