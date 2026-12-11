"""Balanced burst spacing: 2^K is comparable with the sampled count R.

This is a new input-independent candidate, not an all-input cost theorem.
The rejected old constructor and all registered evidence remain unchanged.
"""
import random


def parameters(n):
    assert n>=2
    H=(n-1).bit_length()
    K=1
    while (K+1)*(1<<(K+1))<=H:
        K+=1
    R=(H+K-1)//K
    return H,K,R


def candidate(n,seed=345061):
    H,K,R=parameters(n)
    rng=random.Random(seed+n*1000003)
    gaps={1};dense=set()
    for j in range(H):
        m=1<<(H-j)
        for q in [m,m-1]:
            if 0<q<n:gaps.add(q)
        if j%K:continue
        width=m//2;count=min(R,width)
        for t in range(count):
            lo=width+t*width//count;hi=width+(t+1)*width//count
            q=rng.randrange(lo,hi)
            if 0<q<n:gaps.add(q);dense.add(q)
    word=sorted(gaps,reverse=True)
    assert word[-1]==1 and len(word)<=2*H+((H+K-1)//K)*R+1
    return word,dict(H=H,K=K,R=R,spacing=1<<K,denseGaps=sorted(dense,reverse=True),
                     seed=seed,status='Unproved all-input actual cost; new constructor after rejected §345 predecessor.')
