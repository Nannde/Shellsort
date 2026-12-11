"""Independent exact finite-rank lift cap and held-order preservation audit.

No old kernel/constructor/laboratory/verifier imported. Not an infinite cap.
"""
from pathlib import Path
from itertools import permutations,product
import random
import json


def canonical(L,m):
    ordered=sorted(set(L));levels={ordered[0]:0};total=0
    for lo,hi in zip(ordered,ordered[1:]):
        total+=min(hi-lo,m);levels[hi]=total
    return [levels[v] for v in L]


def raw(p,L,N):
    d=len(p)
    return [i//d*d+p[i%d]+d*L[i%d] for i in range(N)]


def ranks(x):
    lookup={v:i for i,v in enumerate(sorted(x))}
    assert len(lookup)==len(x)
    return [lookup[v] for v in x]


def held(p,L,g):
    d=len(p)
    return all((r+g)//d*d+p[(r+g)%d]+d*L[(r+g)%d]>p[r]+d*L[r]
               for r in range(d))


def insertion(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    assert C>=len(a)-g
    return a,W,C


def main():
    rng=random.Random(380061)
    configs=[]
    for d in range(2,5):
        configs.extend((p,L) for p in permutations(range(d)) for L in product([-4,0,1,7],repeat=d))
    for d in [5,7,12,32]:
        for trial in range(32):
            p=list(range(d));rng.shuffle(p)
            L=[rng.randrange(-10**30,10**30) for _ in range(d)]
            configs.append((p,L))
    rankchecks=constraints=gaporders=commonchecks=pairchecks=0
    for p,L in configs:
        d=len(p)
        for N in sorted({1,d-1,d,d+1,3*d-1,4*d+1}):
            m=(N+d-1)//d;new=canonical(L,m)
            assert min(new)==0 and max(new)<=(len(set(L))-1)*m< N+d
            assert len(set(new))==len(set(L))
            x=raw(p,L,N);y=raw(p,new,N)
            assert ranks(x)==ranks(y);rankchecks+=1
            for i in range(N):
                for j in range(i+1,N):
                    assert (x[i]<x[j])==(y[i]<y[j]);pairchecks+=1
            for g in range(1,4*d+1):
                if held(p,L,g):
                    assert held(p,new,g);gaporders+=1
                for r in range(d):
                    s=(r+g)%d;w=(r+g)//d;c=w-int(p[s]<p[r])
                    if s!=r and L[r]-L[s]<=c:
                        assert new[r]-new[s]<=c;constraints+=1
            if tuple(p)==tuple(range(d)):
                common_old=[v-sum(L) for v in raw(p,L,N)]
                common_new=[v-sum(new) for v in raw(p,new,N)]
                assert ranks(common_old)==ranks(common_new)
                commonchecks+=1

    # Unbounded disconnected infinite components, but finite exact rank cap.
    d=8;p=list(range(d));L=[10**100*(r%2) for r in range(d)]
    assert held(p,L,d+2)
    N=40;new=canonical(L,(N+d-1)//d)
    assert new==[5*(r%2) for r in range(d)]
    assert held(p,new,d+2) and ranks(raw(p,L,N))==ranks(raw(p,new,N))
    # Additional infinite orders can appear; finite rank equivalence remains.
    assert not held([0,1],[0,100],3)
    assert held([0,1],canonical([0,100],1),3)

    rows=[];moves=comparisons=passes=checkpoints=0
    for d in [8,16,32,64]:
        N=5*d+1;m=(N+d-1)//d
        p=list(range(d));rng.shuffle(p)
        L=[rng.randrange(-10**24,10**24) for r in range(d)]
        new=canonical(L,m)
        xold=raw(p,L,N);xnew=raw(p,new,N)
        assert ranks(xold)==ranks(xnew)
        prefix=[N//2,d+1,2,N-1,3,2];rng.shuffle(prefix)
        word=prefix+[1]
        histories=[]
        old_ranks=ranks(xold)
        for g in word:
            xold,W1,C1=insertion(xold,g)
            xnew,W2,C2=insertion(xnew,g)
            assert (W1,C1)==(W2,C2) and ranks(xold)==ranks(xnew)
            checkpoints+=1;passes+=2;moves+=W1+W2;comparisons+=C1+C2
            histories.append(dict(gap=g,movesEach=W1,comparisonsEach=C1))
        assert xold==sorted(xold) and xnew==sorted(xnew)
        rows.append(dict(N=N,d=d,oldLifts=[str(v) for v in L],canonicalLifts=new,
                         residuePermutation=p,initialRanks=old_ranks,word=word,passFees=histories))

    audit=dict(scope='Exact finite-rank canonicalization with all imposed positive-gap '
                     'orders preserved; complete finite height cap, not infinite objective bound.',
               leanVerified=False,sourceConfigurations=len(configs),exactRankArrayChecks=rankchecks,
               literalFinitePairOrderChecks=pairchecks,
               residueConstraintImplications=constraints,heldPositiveGapPreservations=gaporders,
               commonSourceChecks=commonchecks,disconnectedInfiniteConeChecked=True,
               newInfiniteOrdersAllowedChecked=True,actualPairedHistories=4,
               actualWholeHistories=8,actualPasses=passes,identicalRankCheckpoints=checkpoints,
               actualMoves=moves,actualComparisons=comparisons,rows=rows)
    Path('scratch-root-finite-source-exact-lift-gap-cap-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
