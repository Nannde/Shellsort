"""UNREGISTERED exact strong-cutoff density probe; no theorem from tests."""
from scratch_root_anchored_rank_transfer import build_anchored_rank_transfer,certify_cycle_price
from fractions import Fraction as F
from itertools import permutations
from random import Random
import json

def maxima(G,n):
    V=len(G['states']);vec=[None]*V;vec[0]=0;out=[]
    for t in range(1,n+1):
        nxt=[None]*V
        for u,v,r,w in G['edges']:
            if vec[u] is not None:
                z=vec[u]+w
                if nxt[v] is None or z>nxt[v]:nxt[v]=z
        vec=nxt;end=G['terminalByLengthResidue'][t%G['q']];out.append(vec[end])
    return out

rng=Random(458)
for q in range(3,8):
    words=[prefix+(1,) for k in range(q-1) for prefix in permutations(range(2,q),k)]
    if q==7:
        words=[tuple(range(q-1,0,-1)),(1,)]+[tuple(rng.sample(range(2,q),rng.randrange(q-1)))+(1,) for _ in range(20)]
    checked=0;best=F(0);witness=None
    for w in words:
        G=build_anchored_rank_transfer(tuple(range(q,2*q)),w,max_states=2000,max_edge_work=20000000)
        if G['status']!='exact':continue
        cert=certify_cycle_price(G,max_cycle_work=20000000,max_cells=3000000)
        if cert['status']!='exact':continue
        rho=F(cert['mean']);B=maxima(G,2*q);bound=max(F(b,n) for n,b in enumerate(B,1))
        checked+=1;gap=rho-bound
        if gap>best:best=gap;witness=dict(word=w,rho=str(rho),finiteMaxDensity=str(bound),cycleSpatialPeriod=cert['cycleLength']//q,finiteMaxima=B)
        if gap>0:print(json.dumps(dict(q=q,COUNTER=witness)),flush=True);break
    print(json.dumps(dict(q=q,checked=checked,largestGap=str(best),witness=witness)),flush=True)
