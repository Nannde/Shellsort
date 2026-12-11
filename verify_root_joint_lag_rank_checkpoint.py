"""Exact global compatibility for lag-resolved unit rank pairs.

Enumerates orientation tables, reconstructs positions, and tests complete
pass transition without simulating insertion in the feasible-state side.
"""
from pathlib import Path
import itertools
import json
import math
import random


def from_permutation(x):
    n=len(x);p=[0]*n
    for i,a in enumerate(x):p[a]=i
    E={(a,b):int(p[a]<p[b]) for a in range(n) for b in range(a)}
    distance={(a,b):abs(p[a]-p[b]) for a,b in E}
    assert all(sum(L==lag for L in distance.values())==n-lag for lag in range(1,n))
    return p,E,distance


def reconstruct(E,n):
    p=[a+sum(E[b,a] for b in range(a+1,n))-sum(E[a,b] for b in range(a))
       for a in range(n)]
    for (a,b),value in E.items():
        delta=p[b]-p[a]
        if not (1-n*(1-value)<=delta<=-1+n*value):return None
    assert sorted(p)==list(range(n))
    x=[0]*n
    for a,i in enumerate(p):x[i]=a
    assert from_permutation(x)[1]==E
    return x,p


def insertion(x,q):
    y=x[:];W=C=0
    for i in range(q,len(x)):
        value,j=y[i],i
        while j>=q:
            C+=1
            if y[j-q]<=value:break
            y[j]=y[j-q];j-=q;W+=1
        y[j]=value
    return y,W,C


def model_cost(x,q):
    n=len(x);p,E,L=from_permutation(x)
    W=sum(E[a,b] for a,b in E if L[a,b]%q==0)
    records=sum(p[a]>=q and not any(p[b]<p[a] and (p[a]-p[b])%q==0
                                   for b in range(a)) for a in range(n))
    assert sum(p[a]>=q for a in range(n))==max(0,n-q)
    return W,W+max(0,n-q)-records


def transition(p,other,q):
    if any((a-b)%q for a,b in zip(p,other)):return False
    for a in range(len(p)):
        for b in range(a):
            if other[a]<other[b] and (other[b]-other[a])%q==0:return False
    return True


def main():
    orientationTables=states=triples=transitions=literal=histories=0
    for n in range(1,7):
        pairs=[(a,b) for a in range(n) for b in range(a)]
        valid=[]
        for bits in itertools.product((0,1),repeat=len(pairs)):
            E=dict(zip(pairs,bits));orientationTables+=1
            result=reconstruct(E,n)
            triangle=all(0<=E[a,b]+E[b,c]-E[a,c]<=1
                         for a in range(n) for b in range(a) for c in range(b))
            assert (result is not None)==triangle
            triples+=sum(b for a in range(n) for b in range(a))
            if result:valid.append(result)
        assert len(valid)==math.factorial(n)
        assert len({tuple(x) for x,p in valid})==len(valid)
        states+=len(valid)
        for x,p in valid:
            for q in range(1,n+2):
                y,W,C=insertion(x,q);assert model_cost(x,q)==(W,C)
                feasible=[z for z,other in valid if transition(p,other,q)]
                assert feasible==[y]
                transitions+=1;literal+=1
    rng=random.Random(20261011340)
    for _ in range(250):
        n=rng.randrange(2,80);x=list(range(n));rng.shuffle(x)
        Q=[rng.randrange(1,n+5) for j in range(rng.randrange(1,10))]+[1]
        totalW=totalC=0
        for q in Q:
            before=from_permutation(x)[0]
            y,W,C=insertion(x,q);assert model_cost(x,q)==(W,C)
            after,E,L=from_permutation(y)
            assert transition(before,after,q)
            assert reconstruct(E,n)==(y,after)
            x=y;totalW+=W;totalC+=C;literal+=1
        assert x==list(range(n));histories+=1
    # Explicit incoherence of keeping lag1 fully reverse while another lag
    # is cleared in the independent-lag relaxation. Its rank-pair union
    # reconstructs either an invalid orientation or wrong physical distances.
    rejected=0
    for n in range(3,15):
        reverse=list(range(n-1,-1,-1));p,E,L=from_permutation(reverse)
        for q in range(2,n):
            fake={pair:int(not (L[pair]%q==0)) for pair in E}
            r=reconstruct(fake,n)
            if r is not None:
                pos=r[1]
                assert any(fake[pair] and pos[pair[1]]-pos[pair[0]]!=L[pair] for pair in fake)
            rejected+=1
    result=dict(binaryOrientationTables=orientationTables,exactPermutationStates=states,
                triangleConstraintChecks=triples,uniqueCompletePassTransitions=transitions,
                literalCostComparisons=literal,wholeOriginalHistories=histories,
                rejectedIndependentLagCheckpointMasks=rejected,
                scope='Exact integer global state/transition encoding; no efficient continuous closure or asymptotic upper.')
    Path('scratch-root-joint-lag-rank-checkpoint-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
