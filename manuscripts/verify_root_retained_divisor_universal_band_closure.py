"""Independent ordinary fixed-point witnesses and universal small closure.

No frozen source or verifier imports. Directed additive constraints only
construct candidates, then numerical order and literal insertion verify.
"""
from pathlib import Path
from itertools import permutations
from heapq import heappush,heappop
import json


def held(x,g):return all(x[i]<x[i+g] for i in range(len(x)-g))


def insertion(x,g):
    y=list(x);fee=C=0
    for i in range(g,len(x)):
        key=y[i];j=i
        while j>=g:
            C+=1
            if y[j-g]<key:break
            y[j]=y[j-g];j-=g;fee+=1
        y[j]=key
    return y,fee,C


def witness(N,H,q,r):
    d=H+r;gaps=[q]+[g for g in range(H,N) if g!=d]
    adj=[set() for _ in range(N)];indeg=[0]*N
    for g in gaps:
        for i in range(N-g):adj[i].add(i+g)
    adj[d].add(0)
    for row in adj:
        for j in row:indeg[j]+=1
    heap=[]
    for i,v in enumerate(indeg):
        if v==0:heappush(heap,i)
    order=[]
    while heap:
        i=heappop(heap);order.append(i)
        for j in adj[i]:
            indeg[j]-=1
            if indeg[j]==0:heappush(heap,j)
    assert len(order)==N
    x=[0]*N
    for rank,pos in enumerate(order):x[pos]=rank
    assert sorted(x)==list(range(N)) and x[0]>x[d]
    assert all(held(x,g) for g in gaps)
    return x,gaps


def main():
    witnesses=passes=orders=0;examples=[]
    for H in range(2,25):
        for q in range(2,H+1):
            if H%q:continue
            for N in [2*H,4*H]:
                for r in range(1,q):
                    x,gaps=witness(N,H,q,r)
                    cur=x.copy()
                    for g in reversed(gaps):
                        cur,fee,_=insertion(cur,g)
                        assert cur==x and fee==0;passes+=1
                        orders+=1
                    assert not held(cur,H+r);witnesses+=1
                    if H in [4,6] and N==2*H and r==1:
                        examples.append(dict(H=H,q=q,omittedGap=H+r,input=x))
    completeinputs=repwords=centralfailures=0
    for H in range(2,5):
        for q in range(2,H+1):
            if H%q:continue
            representatives=list(range(H+1,H+q))
            for x in permutations(range(2*H)):
                if not held(x,q):continue
                completeinputs+=1
                for word in permutations(representatives):
                    y=list(x);W=C=0
                    for g in word:y,f,c=insertion(y,g);W+=f;C+=c
                    assert all(held(y,g) for g in range(H,2*H))
                    assert C==(q-1)*H-q*(q-1)//2 and W<=C;repwords+=1
                z,_,_=insertion(x,H+(q+1)//2)
                if not all(held(z,g) for g in range(H,2*H)):
                    assert q>=3;centralfailures+=1
    # Generic q=2 macro cleanup is positive, from additive semantics.
    q2=0
    for H in [2,4]:
        for x in permutations(range(2*H)):
            if held(x,2):
                y,_,_=insertion(x,H+1)
                assert all(held(y,g) for g in range(H,2*H));q2+=1
    audit=dict(scope='Exact universal macro-only closure from retained q-order iff every first nonzero residue representative appears',
               leanVerified=False,ordinaryOmittedRepresentativeWitnesses=witnesses,
               actualZeroMoveSelectedAndOlderPasses=passes,independentlyCheckedNumericHeldOrders=orders,
               completeSmallQSortedEntryInputs=completeinputs,completeRepresentativeWordHistories=repwords,
               actualCentralOnlyFailureInputs=centralfailures,completeGenericQ2CentralCleanupInputs=q2,
               examples=examples,
               necessarySufficientSupport='H+1,...,H+q-1 for q|H, q<=H, macro-only words',
               boundary='Band closure is not required of every optimal Shellsort schedule; no arbitrary whole-word lower or average INPUT time theorem')
    Path('scratch-root-retained-divisor-universal-band-closure-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
