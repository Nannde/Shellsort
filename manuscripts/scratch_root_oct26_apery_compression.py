"""Fundamental acquisitions on exact joint Apéry vectors, no input sampling.

The q candidates are the least fundamental gap in each residue, not random
integers below the conductor. Greedy search is heuristic; returned words
and semigroup updates are exact. No asymptotic pass-count claim.
"""
from __future__ import annotations
import argparse,json,math,random,time
import numpy as np


def ceildiv(a,b):return -((-a)//b)


def least_candidates(w):
    q=len(w);out=[]
    for r in range(1,q):
        k=max(0,ceildiv(int(w[2*r%q])-2*r,2*q),
                ceildiv(int(w[3*r%q])-3*r,3*q))
        g=r+q*k
        if g<int(w[r]):out.append(g)
    return out


def update(w,g):
    q=len(w);r=g%q
    assert g<int(w[r])
    assert all(k*g>=int(w[k*r%q]) for k in (2,3))
    # All even powers are already in S, so S+<g>=S union(g+S).
    return np.minimum(w,np.roll(w,r)+g)


def search(q,exponent=1.3,factor=1.,mode='conductor',sample=0,seed=0):
    assert q>=2 and q**3<2**60  # includes the numpy int64 Apéry sum
    w=np.arange(q,dtype=np.int64)*(q+1)
    target=max(q,math.ceil(factor*q**exponent))
    rng=random.Random(seed);history=[];word=[];start=time.monotonic()
    while int(w.max())-q+1>target:
        options=least_candidates(w)
        if sample and len(options)>sample:
            smallest=min(options);options=rng.sample(options,sample)
            if smallest not in options:options.append(smallest)
        best=None
        for g in options:
            z=update(w,g);c=int(z.max())-q+1;mass=int(z.sum())
            if mode=='conductor':score=(c,mass,g)
            elif mode=='genus':score=(mass,c,g)
            elif mode=='product':score=(int(z.max())*mass,c,g)
            else:raise ValueError(mode)
            if best is None or score<best[0]:best=(score,g,z)
        assert best is not None
        _,g,w=best;word.append(g)
        history.append([int(w.max())-q+1,(int(w.sum())-q*(q-1)//2)//q])
    return dict(q=q,target=target,mode=mode,sample=sample,seed=seed,word=word,
                passes=len(word),conductor_genus_history=history,
                final_conductor=int(w.max())-q+1,seconds=time.monotonic()-start,
                scope='exact legal word, heuristic choice, no asymptotic theorem')


def beam_search(q,exponent=1.3,width=64,max_depth=100):
    """Exact transitions, heuristic frontier pruning; no optimality claim."""
    assert q>=2 and q**3<2**60 and width>=1
    target=max(q,math.ceil(q**exponent));start=time.monotonic()
    initial=np.arange(q,dtype=np.int64)*(q+1)
    layer=[(initial,())];evaluated=0
    for depth in range(1,max_depth+1):
        candidates={}
        for w,path in layer:
            for g in least_candidates(w):
                z=update(w,g);evaluated+=1;c=int(z.max())-q+1
                if c<=target:
                    return dict(q=q,target=target,passes=depth,word=path+(g,),
                                final_conductor=c,width=width,evaluated=evaluated,
                                seconds=time.monotonic()-start,status='VALID_WORD_ONLY')
                key=z.tobytes()
                if key not in candidates:candidates[key]=(z,path+(g,))
        if not candidates:break
        # Retain a mixture of conductor/genus and low-quantile fronts.
        pool=list(candidates.values());chosen={}
        for mode in range(4):
            def score(item):
                z=item[0];c=int(z.max());mass=int(z.sum())
                if mode==0:return mass,c
                if mode==1:return c,mass
                if mode==2:return c*mass,mass
                # Future short representatives can be valuable despite
                # leaving a large terminal outlier at this checkpoint.
                return int(np.partition(z,q//2)[q//2])*mass,c
            for item in sorted(pool,key=score)[:max(1,width//4)]:
                chosen[item[0].tobytes()]=item
        layer=list(chosen.values())
    return dict(q=q,target=target,width=width,evaluated=evaluated,
                status='UNKNOWN',seconds=time.monotonic()-start)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--q',type=int,default=256)
    p.add_argument('--exponent',type=float,default=1.3)
    p.add_argument('--factor',type=float,default=1.)
    p.add_argument('--mode',choices=('conductor','genus','product'),default='conductor')
    p.add_argument('--sample',type=int,default=0)
    a=p.parse_args()
    print(json.dumps(search(a.q,a.exponent,a.factor,a.mode,a.sample)),flush=True)
