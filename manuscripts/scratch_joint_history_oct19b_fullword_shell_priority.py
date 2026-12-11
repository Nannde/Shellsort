"""Full ordinary gap support in deterministic dyadic-shell priorities.

Every input has one unchanged full history; no prefix or free entry.
All scans remain payable. No asymptotic bound is inferred from probes.
"""
import argparse
import json
from random import Random
import numpy as np


def reverse_bits(a,bits):
    v=0
    for _ in range(bits):
        v=2*v+(a&1)
        a>>=1
    return v


def index_order(q,priority):
    bits=q.bit_length()-1
    if priority=='ascending':
        return list(range(q))
    if priority=='gray':
        return [reverse_bits(i^(i>>1),bits) for i in range(q)]
    if priority=='bitreverse':
        return [reverse_bits(i,bits) for i in range(q)]
    if priority=='shellgray':
        ans=[0]
        for j in range(bits):
            ans.extend((1<<j)+reverse_bits(i^(i>>1),j)
                       for i in range(1<<j))
        return ans
    if priority=='shellbitreverse':
        ans=[0]
        for j in range(bits):
            ans.extend((1<<j)+reverse_bits(i,j)
                       for i in range(1<<j))
        return ans
    raise ValueError(priority)


def word(n,priority='shellgray'):
    ans=[]
    if n<2:
        return ans
    for j in range((n-1).bit_length()-1,-1,-1):
        q=2**j
        ans.extend(q+i for i in index_order(q,priority) if q+i<n)
    assert sorted(ans)==list(range(1,n))
    return ans


def run(x,priority='shellgray',origins=False):
    y=np.array(x,dtype=np.int64)
    n=len(y)
    O=[1<<i for i in range(n)] if origins else None
    fee=equal=lowgain=0
    by={}
    for g in word(n,priority):
        p=np.flatnonzero(y[:-g]>y[g:])
        assert not np.intersect1d(p,p+g).size
        if origins:
            for z in p:
                i=int(z);j=i+g
                a,b=O[i],O[j]
                u=a|b
                equal+=(a==b)
                lowgain+=(u.bit_count()**2<2*a.bit_count()*b.bit_count())
                O[i]=O[j]=u
        a=y[p].copy();y[p]=y[p+g];y[p+g]=a
        fee+=len(p)
        k=g.bit_length()-1
        by[k]=by.get(k,0)+len(p)
    assert np.array_equal(y,np.sort(y))
    data=dict(n=n,priority=priority,W=fee,W_perN=fee/max(1,n),by_band=by)
    if origins:
        import math
        phi=sum(math.log2(v.bit_count()) for v in O)
        data.update(Phi=phi,equal=equal,lowgain=lowgain,
                    twiceW_overPhi=2*fee/phi if phi else 0.)
    return data


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--js',nargs='+',type=int,default=[5,7,9])
    ap.add_argument('--origins',action='store_true')
    args=ap.parse_args()
    for j in args.js:
        n=2**j
        rng=Random(191063+n)
        sources={'reverse':list(range(n))[::-1],
                 'bitreverse':[reverse_bits(i,j) for i in range(n)],
                 'random':rng.sample(range(n),n)}
        for name,x in sources.items():
            for priority in ('gray','bitreverse','shellgray','shellbitreverse'):
                print(json.dumps(dict(source=name,**run(x,priority,args.origins))),flush=True)
