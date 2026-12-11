"""Exploratory shared ORIGINAL-origin stock on the entire actual SR word.

Overlapping supports are retained; they are never reset at a node or
helper boundary.  This is not a proved admission bound.  In particular
the corresponding assertion is false for general matching gapwords.
"""
import argparse
import json
import math
from random import Random
import numpy as np
from scratch_joint_history_oct19b_affine_sweep import srword
from scratch_joint_history_oct19b_residue_sweep_lifetimes import entry


def service(x,word,q=None):
    y=x.copy()
    n=len(y)
    origins=[1<<i for i in range(n)]
    W=overlap=equal=0
    lowgain=joint=0
    rankmaps={}
    if q:
        L=max(1,math.log2(q))
        eta=L**(-.5)
    by={}
    for g in word:
        if g>=n:
            continue
        p=np.flatnonzero(y[:-g]>y[g:])
        assert not np.intersect1d(p,p+g).size
        v=(g&-g).bit_length()-1
        if q and v not in rankmaps:
            step=2**v
            rm=np.empty(n,dtype=np.int64)
            for r in range(min(step,n)):
                labels=np.sort(x[r::step])
                rm[labels]=np.arange(len(labels))
            rankmaps[v]=rm
        if v not in by:
            by[v]=dict(W=0,overlap=0,equal=0,entropy_gain=0.)
        for z in p:
            i=int(z)
            j=i+g
            a,b=origins[i],origins[j]
            c=a|b
            gain=math.log2(c.bit_count()**2/(a.bit_count()*b.bit_count()))
            origins[i]=origins[j]=c
            W+=1
            overlap+=bool(a&b)
            equal+=(a==b)
            if q and gain<eta:
                lowgain+=1
                delta=int(rankmaps[v][y[i]]-rankmaps[v][y[j]])
                assert delta>0
                joint+=(delta<(q+1)*eta)
            by[v]['W']+=1
            by[v]['overlap']+=bool(a&b)
            by[v]['equal']+=(a==b)
            by[v]['entropy_gain']+=gain
        a=y[p].copy()
        y[p]=y[p+g]
        y[p+g]=a
    phi=sum(math.log2(a.bit_count()) for a in origins)
    assert abs(phi-sum(a['entropy_gain']for a in by.values()))<1e-7*max(1,phi)
    return dict(W=W,overlap=overlap,equal=equal,Phi=phi,
                lowgain=lowgain,joint_lowgain_rankthin=joint,
                twiceW_over_Phi=2*W/phi if phi else 0.,by_v2=by)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--qs',type=int,nargs='+',default=[16,32,64,128])
    ap.add_argument('--mode',default='runner-reverse',choices=['random',
        'runner-random','runner-reverse','runner-bitreverse'])
    args=ap.parse_args()
    for q in args.qs:
        x=entry(q*q,q,Random(2026101933+q),args.mode)
        data=service(x,srword(q)[0],q)
        print(json.dumps(dict(q=q,n=len(x),mode=args.mode,**data)),flush=True)
