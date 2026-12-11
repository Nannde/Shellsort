"""Actual ordinary-array consequence of the six-mode threshold coupling."""
import json
from random import Random
from scratch_root_oct27_gray_prefix_module import execute
from scratch_root_oct27_deferred_matching_cleanup import cmp_distance


def count_offset(a,b):
    pa={v:i for i,v in enumerate(a)};pb={v:i for i,v in enumerate(b)}
    u=v=area=shifted=0
    for key in sorted(a):
        u+=pa[key]%2==0;v+=pb[key]%2==0
        assert abs(u-v)<=1
        area+=abs(u-v);shifted+=u!=v
    return area,shifted


def check(source,P,R):
    n=len(source);x=source[:];execute(x,[4,6]);A=x[:];B=x[:]
    execute(B,[2]);checks=0;last_converted=set()
    for g in P:
        execute(A,[g]);execute(B,[g])
        Z=A[:];execute(Z,[2])
        distance,shifted=count_offset(Z,B)
        assert distance==shifted==cmp_distance(Z,B)<=n-1
        pa={v:i for i,v in enumerate(A)};pb={v:i for i,v in enumerate(B)}
        converted=set();ua=ub=0
        for key in range(n):
            ua+=pa[key]%2==0;ub+=pb[key]%2==0
            if ua!=ub:converted.add(key)
        # S can coalesce into equal state; monotonicity refers to EVER
        # leaving hole mode, not monotonic growth of currently shifted sets.
        last_converted|=converted
        assert len(last_converted)<=n-1
        z=Z[:];b=B[:];cz=execute(z,R);cb=execute(b,R)
        assert abs(cz['moves']-cb['moves'])<=shifted
        assert abs(cz['comparisons']-cb['comparisons'])<=shifted
        assert abs(sum(cz.values())-sum(cb.values()))<=2*shifted
        checks+=1
    return dict(n=n,prefix=P,suffix=R,checkpoint_checks=checks)


if __name__=='__main__':
    rng=Random(271049);results=[]
    for n in (8,16,31,64,127):
        for trial in range(20):
            x=list(range(n));rng.shuffle(x)
            P=rng.sample(range(2,n),min(8,n-2))
            R=rng.sample(range(2,n),min(5,n-2))+[1]
            results.append(check(x,P,R))
    with open('scratch-root-oct27-coupled-sorted-reserve-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(results=results,scope='linear post-repair tail reserve only; intervening prefix fee still required'),f,indent=2)
    print(json.dumps(dict(histories=len(results),checkpoints=sum(r['checkpoint_checks'] for r in results))))
