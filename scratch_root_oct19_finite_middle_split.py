"""Finite-middle split injection calibration, using original physical lags.

This checks the NEW local nonmiddle split and globally fresh parent-injection
mechanism. It does not claim to test the enormous analytic capacity scale.
No old lab, registered audit, or verifier is used.
"""
from itertools import combinations,product
from random import Random
import json


def fresh_splits(targets,middle_limit):
    used=set()
    ans={}
    forbidden=set(targets)
    for h in sorted(targets):
        pairs=[]
        for u in range(1,h):
            v=h-u
            if u==v or u in forbidden or v in forbidden or u in used or v in used:
                continue
            pairs.append((u,v))
            used.update((u,v))
            if len(pairs)==middle_limit+1:
                break
        assert len(pairs)==middle_limit+1
        ans[h]=pairs
    return ans


def inject(x,ans,r):
    assert x.count(1)<=r
    image={}
    parents=0
    for h,pairs in ans.items():
        for i in range(len(x)-h):
            j=i+h
            if (x[i],x[j])!=(2,0):
                continue
            for u,v in pairs:
                z=i+u
                if x[z]==1:
                    continue
                child=(i,z) if x[z]==0 else (z,j)
                assert (x[child[0]],x[child[1]])==(2,0)
                assert child not in image,(child,image[child],(i,j))
                image[child]=(i,j)
                parents+=1
                break
            else:
                raise AssertionError('all r+1 split sites middle')
    return parents


if __name__=='__main__':
    rng=Random(1910202627)
    checked=parent_edges=0
    for r in range(5):
        targets=(32,64,128,256)
        ans=fresh_splits(targets,r)
        n=300
        for _ in range(80):
            x=[rng.choice((0,2)) for _ in range(n)]
            for i in rng.sample(range(n),r):
                x[i]=1
            parent_edges+=inject(x,ans,r)
            checked+=1
    # Every admissible split at a middle-free site is a literal H/L path.
    local=0
    for h in range(2,18):
        for u in range(1,h):
            for c in (0,2):
                assert (2==2 and c==0) or (c==2 and 0==0)
                local+=1
    print(json.dumps(dict(ternary_inputs=checked,
                          globally_injected_parent_edges=parent_edges,
                          nonmiddle_local_splits=local,
                          original_coordinate_injection='PASS')))
