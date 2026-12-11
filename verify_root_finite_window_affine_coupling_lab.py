"""Ordered block tiling versus finite actual insertion, independent oracle."""
from pathlib import Path
import itertools
import json
import random
from scratch_root_fast_affine_pass import step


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


def main():
    passes=tiles=histories=0
    for n in range(1,7):
        for x in itertools.permutations(range(n)):
            for q in range(1,n+2):
                y,W,C=insertion(list(x),q)
                out,L,S=step([x[a]-a for a in range(n)],q)
                assert [a+out[a] for a in range(n)]==y and L==W
                tiled=[x[a]+n*k for k in range(3) for a in range(n)]
                yt,Wt,Ct=insertion(tiled,q)
                assert yt==[y[a]+n*k for k in range(3) for a in range(n)]
                assert Wt==3*W
                passes+=1;tiles+=1
    rng=random.Random(20261011339)
    for _ in range(100):
        n=rng.randrange(2,90);x=list(range(n));rng.shuffle(x)
        Q=[rng.randrange(1,n+4) for j in range(10)]+[1]
        tiled=[x[a]+n*k for k in range(5) for a in range(n)]
        for q in Q:
            out,L,S=step([x[a]-a for a in range(n)],q)
            y,W,C=insertion(x,q)
            yt,Wt,Ct=insertion(tiled,q)
            assert [a+out[a] for a in range(n)]==y and L==W
            assert yt==[y[a]+n*k for k in range(5) for a in range(n)]
            assert Wt==5*W
            x=y;tiled=yt;passes+=1;tiles+=1
        assert x==list(range(n));histories+=1
    result=dict(actualFinitePeriodicPassChecks=passes,orderedBlockTilingChecks=tiles,
                wholeOriginalHistories=histories,
                scope='Boundary-free coupling only for ordered rank-block windows; no all-input cost upper.')
    Path('scratch-root-finite-window-affine-coupling-lab-audit.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
