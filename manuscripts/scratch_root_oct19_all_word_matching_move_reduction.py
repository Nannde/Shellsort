"""Fresh exact all-word compiler checks; no frozen imports or writes."""
from itertools import permutations
from random import Random


def ordinary(x,g,require_matching=False):
    n=len(x)
    if g>=n:
        return 0
    if require_matching:
        assert all(x[i]<x[i+2*g] for i in range(n-2*g))
        assert all(x[i]<x[i+3*g] for i in range(n-3*g))
    cost=0
    used=set()
    for i in range(g,n):
        j=i
        while j>=g and x[j-g]>x[j]:
            if require_matching:
                assert not ({j,j-g}&used)
                used.update((j,j-g))
            x[j-g],x[j]=x[j],x[j-g]
            j-=g
            cost+=1
    return cost


def normalized(n,w):
    stop=w.index(1)
    before=w[:stop]
    missing=[g for g in range(n-1,1,-1) if g not in before]
    return before+missing+[1]


def check(source,w):
    n=len(source)
    x=list(source)
    old=sum(ordinary(x,g) for g in w)
    assert x==sorted(x)
    requests=normalized(n,w)
    ref=list(source)
    y=list(source)
    seen=set()
    compiled=[]
    newer=norm=blocks=0

    def acquire(g,root):
        if g>=n or g in seen:
            return 0
        assert g%root==0
        val=acquire(2*g,root)+acquire(3*g,root)
        val+=ordinary(y,g,True)
        seen.add(g)
        compiled.append(g)
        return val

    for g in requests:
        direct=ordinary(ref,g)
        refined=acquire(g,g)
        assert y==ref
        assert refined<=direct
        norm+=direct
        newer+=refined
        blocks+=1
    assert newer<=norm<=old
    assert len(compiled)==n-1 and set(compiled)==set(range(1,n))
    assert compiled[-1]==1
    where={g:i for i,g in enumerate(compiled)}
    for g in compiled:
        for p in (2*g,3*g):
            assert p>=n or where[p]<where[g]
    return old,norm,newer,blocks


if __name__=='__main__':
    rng=Random(1910194420)
    histories=blocks=old=norm=new=0
    for n in range(2,8):
        words=[]
        for _ in range(7):
            w=[rng.randrange(1,n+3) for _ in range(2*n)]
            w.insert(rng.randrange(len(w)+1),1)
            words.append(w)
        for source in permutations(range(n)):
            for w in words:
                a,b,c,d=check(source,w)
                histories+=1
                blocks+=d
                old+=a
                norm+=b
                new+=c
    assert new<old
    print({'ordinary_histories':histories,'exact_original_boundary_blocks':blocks,
           'original_moves':old,'saturated_moves':norm,'compiled_moves':new,
           'status':'pointwise fee dominance, exact outputs, fullsupport parent order PASS'})
