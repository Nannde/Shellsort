"""NEW analytic consecutive-gap maximum/stability audit; no old drivers.

Imports only428's safe oracle. Direct insertion and full rank DP are
independent of its block-order reduction. Writes only this new audit.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from math import comb
from pathlib import Path
from random import Random
import json

from scratch_root_equal_chain_block_oracle import optimize_equal_chain_energy

ROOT = Path(__file__).resolve().parent


def insertion(x, word):
    a = list(x); W = C = 0
    for g in word:
        assert 0 < g < len(a)
        for i in range(g, len(a)):
            key = a[i]; j = i
            while j >= g:
                C += 1
                if a[j-g] < key:
                    break
                a[j] = a[j-g]; j -= g; W += 1
            a[j] = key
    return tuple(a), W, C


def records(x, g):
    total = 0
    for r in range(g):
        best = len(x)
        for i in range(r, len(x), g):
            if x[i] < best:
                total += 1; best = x[i]
    return total


def block(q, L, order):
    rank = {r: i for i, r in enumerate(order)}
    return tuple(L*rank[i % q]+i//q for i in range(q*L))


def moves(x, g):
    return sum(x[i] > x[j] for i in range(len(x))
               for j in range(i+g, len(x), g))


def full_rank_max(q, L, g):
    # Assign increasing keys to any available old-chain next slot.
    # This keeps every q-sorted rank interleaving, not only blocks.
    N = q*L
    @lru_cache(None)
    def f(used):
        best = 0
        for r in range(q):
            if used[r] == L:
                continue
            i = r+q*used[r]
            fee = sum(j//q < used[j % q] for j in range(i+g, N, g))
            nxt = list(used); nxt[r] += 1
            best = max(best, fee+f(tuple(nxt)))
        return best
    value = f((0,)*q)
    return value, f.cache_info().currsize


def entry(q, L, rng):
    labels = list(range(q))*L; rng.shuffle(labels)
    a = [None]*(q*L); used = [0]*q
    for key, r in enumerate(labels):
        a[r+q*used[r]] = key; used[r] += 1
    return tuple(a)


def order_counts(order):
    pos = {r: i for i, r in enumerate(order)}; q = len(order)
    asc = lambda a, b: int(pos[a] < pos[b])
    K = sum(asc(a,b) for a in range(q) for b in range(a+1,q))
    D = sum((b-a)*asc(a,b) for a in range(q) for b in range(a+1,q))
    Q = 0
    for a in range(q):
        for b in range(a+1,q):
            for c in range(b+1,q):
                z = asc(a,b)+asc(b,c)-asc(a,c)
                assert z >= 0
                Q += z
    assert Q == q*K-2*D
    return K, D, Q


def exact(q, m, e):
    num = q*(q-1)*m*((q+1)*(3*m+1)-6*e)
    assert num % 12 == 0
    return num//12


def main():
    counts = Counter(); rng = Random(429)
    # Complete permutation certificate, not merely the chosen attainer.
    for q in range(2,9):
        for pi in permutations(range(q)):
            K,D,Q = order_counts(pi)
            assert (q+1)*K-2*D == K+Q >= K
            assert (K == 0) == (pi == tuple(reversed(range(q))))
            counts['completeBlockOrderTripleCertificates'] += 1
            if q <= 6:
                for m,e in ((1,0),(1,1),(2,0),(2,1)):
                    L = m*(q+1)-e
                    x = block(q,L,pi)
                    assert exact(q,m,e)-moves(x,q+1) == m*(K+Q)
                    counts['literalBlockOrderPenalties'] += 1
    # Independent ALL-entry DP has no theorem/ordering formula in its path.
    for q in range(2,7):
        for m in range(1,5):
            for e in (0,1):
                L = m*(q+1)-e
                if (L+1)**q > 250000:
                    continue
                value, states = full_rank_max(q,L,q+1)
                assert value == exact(q,m,e)
                counts['independentFullEntryRankDPMaxima'] += 1
                counts['independentFullEntryRankDPStates'] += states
    for q in range(2,14):
        for m in range(1,6):
            for e in (0,1):
                L = m*(q+1)-e; N = q*L; g = q+1
                M = exact(q,m,e)
                out = optimize_equal_chain_energy(N,q,{d:1 for d in range(g,N,g)})
                assert out['status'] == 'exact' and out['value'] == M
                assert out['lowestToHighestBlockOrder'] == list(reversed(range(q)))
                counts['safeSubsetOracleGlobalMaxima'] += 1
                if q > 10:
                    continue
                x = block(q,L,reversed(range(q)))
                for d in range(1,q):
                    r=0; s=d
                    A=sum((j-i) % g == 0 for i in range(r,N,q)
                          for j in range(s,N,q) if i<j)
                    B=sum((j-i) % g == 0 for i in range(s,N,q)
                          for j in range(r,N,q) if i<j)
                    assert A == (q+1)*m*(m+1)//2-m*(d+e)
                    assert B == (q+1)*m*(m-1)//2+m*(d-e)
                    counts['literalPhysicalPairDirections'] += 2
                R = q*(q+3)//2-int(m==1 and e==1)
                y,W,C = insertion(x,(g,))
                assert W == M == moves(x,g)
                assert records(x,g) == R and C == M+N-R
                counts['directSourcePassesAndRecords'] += 1
                z = tuple(x[(L-1-i//q)*q+i%q] for i in range(N))
                x1,W1,C1 = insertion(z,(q,)); U=q*comb(L,2)
                assert x1 == x and W1 == C1 == U
                y2,W2,C2 = insertion(z,(q,g))
                assert y2 == y and W2 == U+M and C2 == U+M+N-R
                counts['paidSameOriginalTwoPassAttainers'] += 1
                physical = [[0]*q for _ in range(q)]
                for i in range(N):
                    for j in range(i+g,N,g):
                        if i%q != j%q:
                            physical[i%q][j%q] += 1
                for _ in range(4):
                    a = entry(q,L,rng); Wa=moves(a,g)
                    sumW=sumK=sumQ=0
                    for k in range(L):
                        pi=sorted(range(q),key=lambda r:a[k*q+r])
                        K,D,Q = order_counts(pi)
                        sumK += K; sumQ += Q
                        pos = {r:j for j,r in enumerate(pi)}
                        sumW += sum(physical[r][s] for r in range(q)
                                    for s in range(q) if pos[r]>pos[s])
                    round_loss = sumW-L*Wa
                    assert round_loss >= 0
                    assert L*(M-Wa) == round_loss+m*(sumK+sumQ)
                    assert m*sumK <= L*(M-Wa)
                    _,Wb,Cb=insertion(a,(g,))
                    assert Wb == Wa <= M and Cb <= M+N-g
                    counts['actualEntryStabilityIdentities'] += 1
    # ALL original inputs for the two smallest theorem sizes, including
    # complete comparisons and output compatibility, not just q-sorted x.
    for q,m,e in ((2,1,1),(2,1,0)):
        L=m*(q+1)-e; N=q*L; g=q+1; M=exact(q,m,e)
        U=q*comb(L,2); R=q*(q+3)//2-int(m==1 and e==1)
        maxW=maxC=0
        for z in permutations(range(N)):
            _,W,C=insertion(z,(q,g))
            assert W <= U+M and C <= U+M+N-g
            maxW=max(maxW,W);maxC=max(maxC,C)
            counts['completeOriginalTwoPassInputs'] += 1
        assert maxW == U+M and maxC >= U+M+N-R
    result = dict(section=429,scope='Conditional consecutive-gap acquisition, static stability and paid two-pass bounds; not full-sort optimality',
                  leanVerified=False,counts=dict(counts))
    (ROOT/'scratch-root-consecutive-gap-analytic-extremizer-and-stability-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))


if __name__ == '__main__':
    main()
