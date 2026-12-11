"""Fresh research probe, not a registered verifier or a Shellsort word.

Search individual smooth-distance inverted exchanges of global span <=q.
Cover-only mode keeps ordinary inversion death exactly one. These are
arbitrary microhistories; a positive path is NOT a complete-pass schedule.
"""
from functools import lru_cache
import json
import random


def smooths(n):
    ans = set()
    a = 1
    while a < n:
        b = a
        while b < n:
            ans.add(b)
            b *= 3
        a *= 2
    return sorted(ans)


def options(x, gaps, q, cover_only=True):
    for g in gaps:
        for i in range(len(x)-g):
            j = i+g
            delta = x[i]-x[j]
            if not 0 < delta <= q:
                continue
            middle = sum(x[j] < x[k] < x[i] for k in range(i+1,j))
            if cover_only and middle:
                continue
            yield i,j,delta,middle


def exact(n,q):
    gaps=smooths(n)
    identity=tuple(range(n))
    @lru_cache(None)
    def visit(x):
        if x==identity:
            return True
        for i,j,_,_ in options(x,gaps,q):
            y=list(x)
            y[i],y[j]=y[j],y[i]
            if visit(tuple(y)):
                return True
        return False
    answer=visit(tuple(range(n-1,-1,-1)))
    return {'n':n,'q':q,'cover_path_to_sorted':answer,
            'visited':visit.cache_info().currsize}


def greedy(n,q,seed):
    rng=random.Random(seed)
    x=list(range(n-1,-1,-1))
    gaps=smooths(n)
    moves=0
    while True:
        opts=list(options(x,gaps,q))
        if not opts:
            break
        i,j,_,_=rng.choice(opts)
        x[i],x[j]=x[j],x[i]
        moves+=1
    return {'n':n,'q':q,'moves':moves,
            'ratio_moves_n':moves/n,'sorted':x==sorted(x)}


if __name__=='__main__':
    result={'warning':'arbitrary microhistory, NOT complete Shellsort passes',
            'exact':[exact(n,q) for q in (1,2,3) for n in range(2,9)],
            'greedy':[greedy(n,q,101+seed) for q in (1,2,3)
                      for n in (16,32,64) for seed in range(3)]}
    print(json.dumps(result,indent=2))
