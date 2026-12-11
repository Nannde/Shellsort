"""Exact big-integer OP word support after legitimate initial/repeat skips.

No numerical-semigroup membership is assumed beyond actual initial
<H,H+1> and previously completed identical physical gaps. Every deleted
pass is pointwise inert, preserving all original OP macro endpoints.
"""
from pathlib import Path
import json


def ceildiv(a,b):
    return (a+b-1)//b


def construct(h,t):
    H=1 << h
    B=1 << t
    p,ell=B-3,B+3
    J,power=0,1
    while power<H:
        J+=1;power*=p
    depth,power=0,1
    while power<ell:
        depth+=1;power*=3
    previous=[1 << v for v in range(h)]
    old_c=1
    inv=pow(-p,-1,H)
    executed=set()
    counts={'initial_held':0,'repeated_gap':0,'executed':0}
    by_v=[0]*h
    for row in range(1,J+1):
        c=old_c*inv % H
        r=[c*(1 << v) % H for v in range(h)]
        current=[0]*h
        for v in reversed(range(h)):
            rn=r[v+1] if v+1<h else 0
            rf=r[v+t] if v+t<h else 0
            ro=old_c*(1 << v) % H
            qn=current[v+1] if v+1<h else 0
            qf=current[v+t] if v+t<h else 0
            k2=(2*r[v]-rn)//H
            kl=(ell*r[v]-ro-2*rf)//H
            q=max(1,ceildiv(qn-k2,2),ceildiv(previous[v]+2*qf-kl,ell))
            current[v]=q
            g=H*q+r[v]
            for b in reversed(range(depth)):
                gap=3**b*g
                quotient,residue=divmod(gap,H)
                if quotient>=residue:
                    counts['initial_held']+=1
                elif gap in executed:
                    counts['repeated_gap']+=1
                else:
                    executed.add(gap)
                    counts['executed']+=1
                    by_v[v]+=1
        previous,old_c=current,c
    assert sum(counts.values())==h*J*depth
    return {'h':h,'t':t,'rows':J,'kernel_depth':depth,
            'raw_passes':h*J*depth,**counts,
            'surviving_per_h_squared':counts['executed']/(h*h),
            'surviving_by_valuation':by_v}


def main():
    results=[]
    for h in (16,32,64,128,256,512,1024):
        t=max(3,h.bit_length()-1)
        result=construct(h,t)
        results.append(result)
        print(json.dumps({k:v for k,v in result.items()
                          if k!='surviving_by_valuation'}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'exact initial-semigroup and physical-repeat inert deletions; no other free closure',
        'results':results},indent=2)+'\n',encoding='utf8')


if __name__=='__main__':
    main()
