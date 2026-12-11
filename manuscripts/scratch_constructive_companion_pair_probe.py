"""Bounded pair-gadget search from an exact paid-entry specification."""
from functools import lru_cache
from heapq import heappop,heappush
import json
from pathlib import Path
from scratch_root_companion_membership import contains


def probe(j=9,depth_limit=10):
    k=j+2;g=3**k
    h=lambda l:4**l*3**(k-l)-g
    u,v,anchor=h(j),h(j+1),h(j+2);n=40*u+1
    assert contains(j-1,anchor)
    inv=pow(anchor,-1,27)
    @lru_cache(None)
    def entry(x):
        if x<0:return False
        if x>=n:return True
        c=(x*inv)%27
        return contains(j-1,(x-c*anchor)//27)
    candidates=sorted({a*u+b*v for a in range(33) for b in range(25)
                       if 0<a+b and a*u+b*v<n and not entry(a*u+b*v)})
    print(dict(u=u,v=v,initial_3u=entry(3*u),initial_3v=entry(3*v),
               initial_dyadic_u=[d for d in range(8) if entry((1<<d)*u)],
               initial_dyadic_v=[d for d in range(8) if entry((1<<d)*v)]),flush=True)
    @lru_cache(maxsize=200000)
    def member(word,x):
        if entry(x):return True
        if x<0 or not word:return False
        # Every chosen gap is fundamental, so only one copy is needed
        # in a representation modulo the earlier semigroup.
        return member(word[:-1],x) or member(word[:-1],x-word[-1])
    frontier=[((),0)];seen={};beam=1000;best_complete=None
    for depth in range(depth_limit):
        nexts=[]
        for word,cost in frontier:
            for a in candidates:
                if member(word,a) or not member(word,2*a) or not member(word,3*a):continue
                nw=word+(a,);nc=cost+n-a
                if member(nw,u) and member(nw,v):
                    if best_complete is None or nc<best_complete[0]:best_complete=(nc,nw)
                    continue
                # Target dyadic gaps missing; exact first-arrival depths
                # are diagnostic lower bounds only, not summed as costs.
                ds=[]
                for target in(u,v):
                    d=0
                    while not member(nw,(1<<d)*target):d+=1
                    ds.append(d)
                key=(max(ds),sum(ds),nc)
                support=tuple(sorted(nw))
                if support in seen and seen[support]<=nc:continue
                seen[support]=nc;nexts.append((key,nw,nc))
        nexts.sort(key=lambda r:r[0]);frontier=[(w,c) for _,w,c in nexts[:beam]]
        print(dict(depth=depth+1,frontier=len(frontier),candidates=len(candidates),best=nexts[0][0] if nexts else None),flush=True)
        if not frontier:break
    if best_complete:
        result=dict(j=j,k=k,n=n,u=u,v=v,anchor=anchor,word=list(best_complete[1]),scans=best_complete[0],
                    baseline_word=[32*u,16*u,8*u,4*u,2*u,u,8*v,4*v,2*v,v],
                    baseline_scans=10*n-63*u-15*v,depth_limit=depth_limit,beam=beam,
                    candidate_count=len(candidates),scope='Feasible bounded candidate only; no optimality or asymptotic claim.')
        Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
        print(result,flush=True)
        return best_complete[1]
    print('NO_CANDIDATE_WITHIN_BOUNDED_SEARCH',flush=True)


if __name__=='__main__':probe()
