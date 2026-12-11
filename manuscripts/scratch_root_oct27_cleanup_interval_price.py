"""Exact cross-child cleanup price from disjoint numeric transpositions.

Classic inversion length for a product of disjoint transpositions is
used here as an implementation/proof interface, not claimed as new.
"""
from scratch_root_oct27_deferred_matching_cleanup import cmp_distance


def price(x,y,t):
    assert sorted(x)==sorted(y)
    n=len(x);ranks={v:i for i,v in enumerate(sorted(x))}
    xpos={v:i for i,v in enumerate(x)}
    intervals=[]
    for i,(A,b) in enumerate(zip(x,y)):
        if A>b:
            j=xpos[b]
            assert j>i and j-i==t and y[j]==A
            intervals.append((ranks[b],ranks[A],i%t))
    used=set()
    for lo,hi,child in intervals:
        assert lo not in used and hi not in used
        used.update((lo,hi))
    by_child={}
    for lo,hi,child in sorted(intervals):
        assert lo>by_child.get(child,-1)
        by_child[child]=hi
    bit=[0]*(n+1)
    def add(r):
        r+=1
        while r<=n:
            bit[r]+=1;r+=r & -r
    def less_than(r):
        answer=0
        while r:
            answer+=bit[r];r-=r & -r
        return answer
    crossings=middle=0
    for lo,hi,child in sorted(intervals):
        crossings+=less_than(hi)-less_than(lo+1)
        middle+=hi-lo-1
        add(hi)
    X=2*(middle-crossings)
    assert X>=0
    return dict(moves=len(intervals),middle_ranks=middle,crossings=crossings,
                cross_price=X,distance=len(intervals)+X)


def check(x,y,t):
    result=price(x,y,t)
    assert result['distance']==cmp_distance(x,y)
    assert result['crossings']<=(t-1)*result['moves']
    assert result['cross_price']<=2*(t-1)*len(x)
    return result
