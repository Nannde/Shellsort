"""Exact finite actual histories for CD; no analytic sorting substitute."""
from pathlib import Path
from random import Random
from collections import Counter
import json


def run(x,g):
    W=C=0
    for root in range(g,len(x)):
        value=x[root]; at=root
        while at>=g:
            C+=1
            if x[at-g]<value: break
            x[at]=x[at-g];at-=g;W+=1
        x[at]=value
    return W,C,max(0,len(x)-g)


def moments(x,y):
    n=len(x); e=[a[0]-b[0] for a,b in zip(x,y)]; E=sum(e)
    z=[n*d-E for d in e]
    return E,sum(abs(t) for t in z),sum(t*t for t in z),sum(t**4 for t in z),e


def main():
    rng=Random(28102857); totals=Counter()
    for n in [4,7,12,24,48]:
        for ordered in [False,True]:
            for trial in range(20):
                rawx=[rng.randrange(-2*n,2*n+1) for _ in range(n)]
                rawy=[a-rng.randrange(0,3*n+1) if ordered else rng.randrange(-2*n,2*n+1) for a in rawx]
                x=list(zip(rawx,range(n)));y=list(zip(rawy,range(n)))
                E,*_=moments(x,y)
                word=[rng.randrange(1,n+3) for _ in range(6)]+[max(1,n//3),2,1]
                for g in word:
                    before=moments(x,y)
                    banks=[]
                    for tau in [1,3,max(1,n//2)]:
                        edges=[(i,j) for i in range(n) for j in range(i+g,n,g) if x[i][0]-x[j][0]>=tau]
                        degree=Counter()
                        for i,j in edges: degree[i]+=1;degree[j]+=1
                        U=max(degree.values(),default=0)
                        variation=sum(abs(before[4][i]-before[4][j]) for i,j in edges)
                        banks.append((tau,len(edges),U,variation))
                    wx,cx,sx=run(x,g);wy,cy,sy=run(y,g)
                    after=moments(x,y)
                    assert after[0]==before[0]==E
                    assert all(after[j]<=before[j] for j in [1,2,3])
                    if ordered: assert all(a[0]>=b[0] for a,b in zip(x,y))
                    for tau,A,U,variation in banks:
                        loss=max(0,A-wy)
                        assert loss*tau<=variation
                        assert variation*n<=U*before[1]
                        assert loss*tau*n<=U*before[1]
                        assert loss*loss*tau*tau*n*n<=2*A*U*before[2]
                        assert loss*tau*tau*n*n<=4*U*before[2]
                        totals['robust_transfer_banks']+=1
                    totals.update(common_passes=1,baseline_moves=wx,comparison_moves=wy,
                                  actual_comparisons=cx+cy,actual_scans=sx+sy,
                                  exact_centered_moment_checks=3,actual_key_pairs=n)
                assert x==sorted(x) and y==sorted(y)
                totals['paired_original_histories']+=1
    result=dict(scope='CD literal paired finite complete histories: exact convex centered defects and actual robust entry-inversion transfer',totals=dict(totals))
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(totals))


if __name__=='__main__': main()
