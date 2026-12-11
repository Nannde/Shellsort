"""Independent actual cut extrema and same-input paid barrier witnesses.

No constructor/kernel/discovery/previous verifier import. Exhaust small
images; larger actual sources are reconstructed by ratio comparisons.
"""
from itertools import permutations
from functools import cmp_to_key
from pathlib import Path
import random
import json


def classes(n,d):return [list(range(r,n,d)) for r in range(min(n,d))]


def psi(x,h):return sum(x[:h])-h*(h-1)//2


def invcross(x,h):return sum(x[i]>x[j] for i in range(h) for j in range(h,len(x)))


def construct(n,d,h):
    chains=classes(n,d)
    counts=[(sum(i<h for i in ch),sum(i>=h for i in ch)) for ch in chains]
    def compare(r,s):
        lr,br=counts[r];ls,bs=counts[s]
        val=br*ls-bs*lr
        return -1 if val>0 else 1 if val<0 else (r>s)-(r<s)
    order=sorted(range(len(chains)),key=cmp_to_key(compare))
    y=[None]*n;rank=0
    for r in order:
        for site in chains[r]:y[site]=rank;rank+=1
    maximum=sum(max(br*ls,bs*lr) for r,(lr,br) in enumerate(counts) for ls,bs in counts[r+1:])
    assert sorted(y)==list(range(n)) and psi(y,h)==maximum
    # Independently enumerate actual pair rewards and their shared source.
    for r in range(len(chains)):
        for s in range(r+1,len(chains)):
            lr,br=counts[r];ls,bs=counts[s]
            reward=sum(y[i]>y[j] for i in chains[r] if i<h for j in chains[s] if j>=h)
            reward+=sum(y[i]>y[j] for i in chains[s] if i<h for j in chains[r] if j>=h)
            assert reward==max(br*ls,bs*lr)
    return y,maximum


def pass_(x,q,h=None):
    x=x[:];W=C=span=0
    for e in range(q,len(x)):
        j=e
        while j>=q:
            C+=1
            if x[j-q]<x[j]:break
            i=j-q;A=x[i];B=x[j]
            if h is not None and i<h<=j:span+=A-B
            x[i],x[j]=x[j],x[i];W+=1;j-=q
    return x,W,C,span


def main():
    rng=random.Random(36320261014)
    stats=dict(exhaustiveActualSortedImages=0,directCrossCutIdentityChecks=0,
               exactConditionalCutMaxima=0,sharedPairRewardAttainers=0,
               actualPaidPrefixWitnesses=0,literalStandardComparisonChecks=0,
               arbitrarySortingSuffixFluxChecks=0,completedMultipleGapPaidFiberChecks=0,
               allNontrivialBarrierQuadraticReserveChecks=0)
    for n in range(2,9):
        allx=list(permutations(range(n)))
        for d in range(1,n+2):
            states=[x for x in allx if all(x[i]<x[i+d] for i in range(max(0,n-d)))]
            stats['exhaustiveActualSortedImages']+=len(states)
            for h in range(1,n):
                best=max(psi(x,h) for x in states)
                y,M=construct(n,d,h);assert M==best
                if d>=2:
                    assert 4*M>=h*(n-h)
                    stats['allNontrivialBarrierQuadraticReserveChecks']+=1
                for x in states:
                    assert psi(x,h)==invcross(x,h)
                    stats['directCrossCutIdentityChecks']+=1
                stats['exactConditionalCutMaxima']+=1
    configs=[(n,d,h) for n in range(2,33) for d in range(1,n+3) for h in [1,n//2,n-1]]
    configs+=[(rng.randrange(33,150),rng.randrange(1,170),1) for _ in range(100)]
    for n,d,h in configs:
        y,M=construct(n,d,h);stats['sharedPairRewardAttainers']+=1
        if d>=2:
            assert 4*M>=h*(n-h)
            counts=[(sum(i<h for i in ch),sum(i>=h for i in ch)) for ch in classes(n,d)]
            assert 2*sum(l*b for l,b in counts)<=h*(n-h)
            stats['allNontrivialBarrierQuadraticReserveChecks']+=1
        x=y[:];A=0
        for ch in classes(n,d):
            values=[y[i] for i in ch][::-1]
            for i,v in zip(ch,values):x[i]=v
            A+=len(ch)*(len(ch)-1)//2
        out,W,C,span=pass_(x,d)
        assert out==y and W==C==A and psi(out,h)==M
        stats['actualPaidPrefixWitnesses']+=1;stats['literalStandardComparisonChecks']+=1
        # One original prefix paid fee plus actual fixed suffix cross flux.
        z=out[:];flux=0
        for q in [rng.randrange(1,n+3) for _ in range(5)]+[1,3,1]:
            z,w,c,s=pass_(z,q,h);flux+=s
        assert z==list(range(n)) and flux==M and W+flux==A+M and C+flux==A+M
        stats['arbitrarySortingSuffixFluxChecks']+=1
    # Completed barrier independence is an existing theorem; directly audit
    # genuine nondivisor local transitions on small words as an integration.
    for n,d,P in [(6,2,[4,2]),(7,2,[6,4,2]),(8,2,[4,6,4,2]),(8,3,[6,3])]:
        fibers={}
        for x in permutations(range(n)):
            y=list(x);W=C=0
            for q in P:
                y,w,c,s=pass_(y,q);W+=w;C+=c
            key=tuple(y);previous=fibers.get(key,(-1,-1))
            fibers[key]=(max(previous[0],W),max(previous[1],C))
        maxW=max(w for w,c in fibers.values());maxC=max(c for w,c in fibers.values())
        assert all((w,c)==(maxW,maxC) for w,c in fibers.values())
        for h in range(1,n):
            y,M=construct(n,d,h)
            assert tuple(y) in fibers
            assert max(w+psi(y,h) for y,(w,c) in fibers.items())==maxW+M
            assert max(c+psi(y,h) for y,(w,c) in fibers.items())==maxC+M
            stats['completedMultipleGapPaidFiberChecks']+=1
    audit=dict(scope='Analytic ALL-N exact completed-class cut-reserve maximum and SAME paid-prefix/actual weighted-suffix witness; not unit-cost or arbitrary-prefix candidate upper.',
               **stats)
    Path('scratch-root-completed-barrier-cut-reserve-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit),flush=True)


if __name__=='__main__':main()
