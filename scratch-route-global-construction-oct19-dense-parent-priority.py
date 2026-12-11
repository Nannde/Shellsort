"""New all-integer parent-respecting random priority word, literal history.

Only a diagnostic of a new candidate. No tail bound or fixed-word worst
claim is inferred from these runs. Every selected pass is standard and
has true parents in the one evolving numerical semigroup.
"""
from random import Random


def word(n,rng):
    held=[False]*n
    held[0]=True
    out=[]
    while n>1 and not held[1]:
        ready=[g for g in range(1,n) if not held[g]
               and (2*g>=n or held[2*g]) and (3*g>=n or held[3*g])]
        assert ready
        g=rng.choice(ready)
        out.append(g)
        for h in range(g,n):
            if held[h-g]:held[h]=True
    return out


def run(source,gaps):
    x=source[:];n=len(x);w=0
    for g in gaps:
        assert all(x[i]<x[i+2*g] for i in range(max(0,n-2*g)))
        assert all(x[i]<x[i+3*g] for i in range(max(0,n-3*g)))
        used=set()
        for i in range(n-g):
            j=i+g
            if x[i]>x[j]:
                assert i not in used and j not in used
                used.update((i,j));x[i],x[j]=x[j],x[i];w+=1
        assert all(x[i]<x[i+g] for i in range(n-g))
    assert x==sorted(x)
    return w


if __name__=='__main__':
    rng=Random(19101990)
    for n in (32,64,128,256,512,1024):
        maxw=0;maxp=0
        for _ in range(12):
            gaps=word(n,rng);maxp=max(maxp,len(gaps))
            shuffled=list(range(n));rng.shuffle(shuffled)
            sources=[shuffled,list(range(n-1,-1,-1)),
                     list(range(n//2,n))+list(range(n//2))]
            maxw=max(maxw,max(run(x,gaps) for x in sources))
        print(dict(n=n,max_seen_passes=maxp,max_seen_moves=maxw,
                   max_seen_moves_per_key=maxw/n),flush=True)
