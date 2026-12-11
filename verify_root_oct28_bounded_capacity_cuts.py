"""Exact support-cut and scan checks for universally bounded insertion capacity."""
from collections import deque
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json


def close(S,g,n):
    T=set(S)|{g}
    while True:
        U=T|{a+b for a in T for b in T if a+b<n}
        if T==U:return frozenset(T)
        T=U


def allowed(S,g,n,K):
    return g not in S and sum(h not in S for h in range(g,n,g))<=K


def saturate(n,A,K):
    S=frozenset({0});word=[]
    while True:
        ready=[g for g in A if allowed(S,g,n,K)]
        if not ready:return S,word
        g=min(ready);word.append(g);S=close(S,g,n)


def bfs(n,A,K):
    seen={frozenset({0})};q=deque(seen);union={0}
    while q:
        S=q.popleft();union.update(S)
        for g in A:
            if allowed(S,g,n,K):
                T=close(S,g,n)
                if T not in seen:seen.add(T);q.append(T)
    return frozenset(union),any(1 in S for S in seen)


def main():
    counts=dict(support_checks=0,dual_cuts=0,exact_dp_cases=0)
    optima=[]
    for n in range(2,10):
        for K in (1,2,3,5):
            for mask in range(1<<(n-1)):
                A=[g for g in range(1,n) if mask>>(g-1)&1]
                S,word=saturate(n,A,K);U,possible=bfs(n,A,K)
                assert S==U and (1 in S)==possible
                if not possible:
                    cut=[g for g in range(1,n) if allowed(S,g,n,K)]
                    assert cut and not set(cut)&set(A)
                    assert sum(min(F(1),F(24,g)) for g in cut)>=1
                counts['support_checks']+=1
            @lru_cache(None)
            def dp(S):
                if 1 in S:return 0
                return min(n-g+dp(close(S,g,n)) for g in range(1,n) if allowed(S,g,n,K))
            value=dp(frozenset({0}));counts['exact_dp_cases']+=1
            if K>=n-1:assert value==n-1
            optima.append(dict(n=n,K=K,minimum_scans=value))
    prices=[]
    for n in (16,32,64,128,1024):
        for K in (1,2,3,5,9):
            base=K+1;a=1;value=0;cutcount=0;loads=[0]*n
            while base*a<=n:
                c=base*a;S=frozenset([0]+list(range(c,n)))
                cut=[g for g in range(1,n) if allowed(S,g,n,K)]
                assert cut==list(range(a,c))
                weight=n-c+1
                for g in cut:loads[g]+=weight
                value+=weight;cutcount+=1;a*=base
            assert all(loads[g]<=n-g for g in range(1,n))
            assert value==cutcount*(n+1)-base*(base**cutcount-1)//(base-1)
            counts['dual_cuts']+=cutcount
            prices.append(dict(n=n,K=K,geometric_dual=value,cuts=cutcount))
    output=dict(status='PASS',counts=counts,finite_integer_optima=optima,duals=prices,
                scope='Exact capacity-class feasibility and geometric dual; no asymptotic theorem tested finitely')
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=counts)))


if __name__=='__main__':main()
