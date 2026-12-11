"""Discovery only: global held-interval entropy contraction versus actual moves."""
from math import log
from random import Random
from scratch_root_oct19_digital_origin_entropy_check import execute

def phi(a,q):
    residue = [0]*len(a)
    for p,v in enumerate(a):
        residue[v] = p%q
    total = 0.0
    for lo in range(len(a)):
        counts = [0]*q
        entropy = 0.0
        for hi in range(lo,len(a)):
            r = residue[hi]
            k = counts[r]
            entropy += (k+1)*log(k+1)-(k*log(k) if k else 0)
            counts[r] += 1
            total += entropy/(hi-lo+1)**2
    return total

rng = Random(610199)
for q,rows in ((2,32),(4,16),(8,16),(16,16),(32,8)):
    n=q*rows
    ratios=[]
    for trial in range(8):
        a=list(range(n));rng.shuffle(a);execute(a,q)
        entry=phi(a,q)
        g=q+rng.randrange(1,q+1)
        swaps,_=execute(a,g)
        drop=entry-phi(a,q)
        assert drop>=-1e-8
        if swaps:
            ratios.append((len(swaps)/drop if drop>1e-12 else float('inf'),len(swaps),drop))
    print(dict(q=q,rows=rows,max_ratio=max(ratios,default=None)),flush=True)

# Search sparse true gates, including nearly sorted q-held sources.
for q in (2,4,8,16,32):
    n=4*q
    best=(0,None)
    for trial in range(80):
        a=list(range(n))
        for _ in range(rng.randrange(1,5)):
            p,r=rng.sample(range(n),2)
            a[p],a[r]=a[r],a[p]
        execute(a,q)
        b=a[:]
        g=q+rng.randrange(1,q+1)
        swaps,_=execute(b,g)
        if not swaps:
            continue
        drop=phi(a,q)-phi(b,q)
        ratio=len(swaps)/drop if drop>1e-12 else float('inf')
        if ratio>best[0]:best=(ratio,(g,len(swaps),drop,a))
    print(dict(sparse_q=q,best=best),flush=True)

for q in (4,8,16,32,64):
    n=4*q
    best=(0,None)
    for trial in range(500):
        a=list(range(n))
        value=rng.randrange(n-1)
        a[value],a[value+1]=a[value+1],a[value]
        # Bubble a sparse inverted gate outwards while maintaining q-heldness.
        for _ in range(rng.randrange(1,8)):
            p,r=rng.sample(range(n),2)
            a[p],a[r]=a[r],a[p]
        execute(a,q)
        g=q+rng.randrange(1,q+1)
        b=a[:]
        swaps,_=execute(b,g)
        if len(swaps)!=1 or swaps[0][1]-swaps[0][0]!=1:
            continue
        drop=phi(a,q)-phi(b,q)
        ratio=1/drop if drop>1e-12 else float('inf')
        if ratio>best[0]:best=(ratio,(g,swaps,drop))
    print(dict(isolated_adj_q=q,best=best),flush=True)
