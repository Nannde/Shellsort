"""Exact mixed-radix positive covers from any selected geometric roots.

No acquisition is free. Inputs G_j must be genuine held representatives.
"""
from itertools import product, combinations
from random import Random
from pathlib import Path
import json


def cover(H,p,weights,indices):
    indices=tuple(indices)
    assert H>=2 and p>=2 and indices and list(indices)==sorted(set(indices))
    power=p**(indices[-1]-indices[0])
    radix=[(H+power-1)//power]+[p**(b-a) for a,b in zip(indices,indices[1:])]
    return sum((b-1)*weights[j] for b,j in zip(radix,indices)),radix


def best_cover(H,p,weights):
    """O(m^3) exact dynamic program over all nonempty subsequences."""
    m=len(weights);best=None
    for end in range(m):
        cost=[None]*(end+1);path=[None]*(end+1)
        for j in range(end+1):
            power=p**(end-j)
            cost[j]=((H+power-1)//power-1)*weights[j]
            path[j]=(j,)
            for i in range(j):
                candidate=cost[i]+(p**(j-i)-1)*weights[j]
                if candidate<cost[j]:cost[j]=candidate;path[j]=path[i]+(j,)
        value,radix=cover(H,p,weights,path[end])
        assert value==cost[end]
        item=(value,path[end],tuple(radix))
        if best is None or item<best:best=item
    return best


def apery(H,gaps):
    from heapq import heappush,heappop
    dist=[10**100]*H;dist[0]=0;queue=[(0,0)]
    while queue:
        value,r=heappop(queue)
        if value!=dist[r]:continue
        for g in gaps:
            z=(r+g)%H;v=value+g
            if v<dist[z]:dist[z]=v;heappush(queue,(v,z))
    return dist


def main():
    rng=Random(271041);counts={'dp_bruteforce':0,'digit_covers':0,'apery_bounds':0}
    examples=[]
    for H in (2,4,8,16,32,64):
        for p in (3,5,7):
            for m in range(1,8):
                roots=[pow(-p,-j,H) for j in range(m)]
                weights=[r+H*rng.randrange(1,80) for r in roots]
                result=best_cover(H,p,weights)
                brute=min((cover(H,p,weights,ix)[0],ix) for k in range(1,m+1) for ix in combinations(range(m),k))
                assert result[0]==brute[0];counts['dp_bruteforce']+=1
                value,ix,bs=result
                dist=apery(H,[weights[j] for j in ix])
                assert max(dist)<=value;counts['apery_bounds']+=1
                size=1
                for b in bs:size*=b
                if size<=100000:
                    sums={sum(z*roots[j] for z,j in zip(ds,ix))%H for ds in product(*(range(b) for b in bs))}
                    assert len(sums)==H;counts['digit_covers']+=1
                if len(ix)<m and len(examples)<5:examples.append({'H':H,'p':p,'weights':weights,'selected':ix,'radices':bs,'cover_price':value})
    # A large middle root can be omitted at a fixed extra radix cost.
    H=64;p=5;weights=[65,10**9+pow(-p,-1,H),64+pow(-p,-2,H),64+pow(-p,-3,H)]
    weights[1]+=(-weights[1]+pow(-p,-1,H))%H
    value,ix,bs=best_cover(H,p,weights)
    assert 1 not in ix and max(apery(H,[weights[j] for j in ix]))<=value
    examples.append({'H':H,'p':p,'weights':weights,'selected':ix,'radices':bs,'cover_price':value})
    out={'counts':counts,'examples':examples,'scope':'Positive cover arithmetic only; actual held representatives and their paid acquisition are premises.'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
