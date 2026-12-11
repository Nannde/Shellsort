"""Exact finite queue bridge counts for actual two-pass images.

The product of canonical counts includes HIGH ghosts and is an UPPER
count, not the finite prefix fiber. All arithmetic below is integer.
"""
from math import log, factorial
from collections import Counter
from random import Random
from scratch_joint_acquisition_oct19b_direct_probe import gap


def bridge(a, K, Q):
    N = len(a)
    rankword = [None]*N
    for i,v in enumerate(a):
        rankword[v] = i%K
    lengths = [len(range(s,N,Q)) for s in range(Q)]
    dp = {(0,)*Q:1}
    abstract = 1
    queues = [sum(s%K==r for s in range(Q)) for r in range(K)]
    for r in rankword:
        assert queues[r] > 0
        abstract *= queues[r]
        queues[r] -= 1
        queues[(r+Q)%K] += 1
        new = {}
        for counts, multiplicity in dp.items():
            for s,c in enumerate(counts):
                if c<lengths[s] and (s+c*Q)%K==r:
                    cc=list(counts); cc[s]+=1; cc=tuple(cc)
                    new[cc]=new.get(cc,0)+multiplicity
        dp=new
        assert dp
    finite = dp[tuple(lengths)]
    assert 0<finite<=abstract
    return finite,abstract


def run(K, N, samples=50):
    Q=K+1
    rng=Random(K*10000+N)
    worst=0
    entry=None
    for _ in range(samples):
        a=list(range(N));rng.shuffle(a)
        gap(a,Q);gap(a,K)
        finite,abstract=bridge(a,K,Q)
        loss=log(abstract)-log(finite)
        if loss>worst:
            worst=loss;entry=a
    return dict(K=K,Q=Q,N=N,samples=samples,max_log_correction=worst,
                over_Q_logN=worst/(Q*log(N+1)),entry=entry if N<=12 else None)


def unbounded_coefficients(a, K, Q):
    rankword=[None]*len(a)
    for i,v in enumerate(a): rankword[v]=i%K
    dp={(0,)*Q:1}
    for r in rankword:
        new={}
        for counts,m in dp.items():
            for j,c in enumerate(counts):
                if (j+c*Q)%K==r:
                    cc=list(counts);cc[j]+=1;cc=tuple(cc)
                    new[cc]=new.get(cc,0)+m
        dp=new
    return dp


def symmetrized_types(dp, Q):
    totals=Counter()
    for counts,m in dp.items():totals[tuple(sorted(counts,reverse=True))]+=m
    out={}
    for partition,total in totals.items():
        orbit=factorial(Q)
        for m in Counter(partition).values(): orbit//=factorial(m)
        out[partition]=(total,orbit)
    return out


def central_check(K,N,samples=20):
    Q=K+1;rng=Random(99000+K*1000+N)
    central=tuple(sorted([N//Q+int(j<N%Q) for j in range(Q)],reverse=True))
    worst_ratio=1
    for _ in range(samples):
        a=list(range(N));rng.shuffle(a);gap(a,Q);gap(a,K)
        dp=unbounded_coefficients(a,K,Q)
        types=symmetrized_types(dp,Q)
        ct,co=types[central]
        for partition,(total,orbit) in types.items():
            ratio=(total*co)/(orbit*ct)
            worst_ratio=max(worst_ratio,ratio)
            if ratio>1:
                return dict(K=K,N=N,FAIL=True,entry=a,central=central,
                            other=partition,ratio=ratio)
        finite,abstract=bridge(a,K,Q)
        balanced=sum(m for counts,m in dp.items() if max(counts)-min(counts)<=1)
        assert balanced==finite*(1 if N%Q==0 else 2),(a,finite,balanced)
    return dict(K=K,N=N,samples=samples,central_max=True,max_ratio=worst_ratio,
                exact_balanced_identity=True)


def endpoint_mode_check(K,Q,N,samples=20):
    rng=Random(48000+K*1000+Q*100+N)
    for _ in range(samples):
        a=list(range(N));rng.shuffle(a);gap(a,Q);gap(a,K)
        dp=unbounded_coefficients(a,K,Q)
        b=tuple(N//Q+int(j<N%Q) for j in range(Q))
        assert dp[b]==max(dp.values()),(K,Q,N,a,b,dp[b],max(dp.values()))
        abstract=sum(dp.values())
        finite,_=bridge(a,K,Q)
        assert dp[b]==finite
        assert abstract<=finite*(N+1)**(Q-__import__('math').gcd(K,Q))
    return dict(K=K,Q=Q,N=N,samples=samples,
                actual_endpoint_mode=True,finite_bridge_lower=True)


if __name__=='__main__':
    for K,Q,N in ((3,4,18),(3,5,12),(5,3,18),(4,7,12),
                  (8,3,18),(3,10,9),(4,6,12),(6,9,12),
                  (4,8,12),(8,4,18),(6,6,18),(1,4,12),(4,1,12)):
        print(endpoint_mode_check(K,Q,N),flush=True)
