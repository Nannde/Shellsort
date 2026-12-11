"""Same rejected gap SET and scans; mix before the negative anchor.

This is a new nonmonotone fixed-word candidate, not an all-input upper.
All gap choices depend only on N and seed; final gap1 is retained.
"""
import random


def candidate(n,seed=332061):
    assert n>=2
    H=(n-1).bit_length();K=(H+1).bit_length();R=(H+K-1)//K
    rng=random.Random(seed+n*1000003)
    word=[];used=set();dense=set()
    def add(q):
        if 0<q<n and q not in used:
            used.add(q);word.append(q)
    for j in range(H):
        m=1<<(H-j)
        add(m)
        samples=[]
        if j%K==0:
            width=m//2;count=min(R,width)
            for t in range(count):
                q=rng.randrange(width+t*width//count,width+(t+1)*width//count)
                if 0<q<n:samples.append(q);dense.add(q)
        # The negative anchor is specifically placed AFTER the other sample
        # gaps. Duplicate samples equal to it become this one late pass.
        for q in sorted(set(samples)-{m-1},reverse=True):add(q)
        add(m-1)
    add(1)
    assert word[-1]==1 and len(word)==len(used)
    return word,dict(H=H,K=K,R=R,denseGaps=sorted(dense,reverse=True),seed=seed,
                     order='positive anchor, current sampled gaps, negative anchor',
                     status='Unproved all-input moves/comparisons; same gap set as rejected descending word.')
