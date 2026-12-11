"""Exact static nonnegative distance energy on Fix(h), with bounded DP.

Actual chain lengths must be those of positions modulo h in [0,N).
This module does not compress a sequential multi-pass suffix.
"""
from fractions import Fraction


def matrix(N,h,weights):
    if not (2<=N and 1<=h<N):
        raise ValueError("require 1<=h<N")
    if any(not isinstance(d,int) or not 0<d<N or
           not isinstance(w,int) or w<0 for d,w in weights.items()):
        raise ValueError("nonnegative integer distance weights required")
    M=[[0]*h for _ in range(h)]
    for d,w in weights.items():
        if not w: continue
        for r in range(h):
            s=(r+d)%h
            if r==s: continue
            count=max(0,(N-1-d-r)//h+1)
            M[r][s]+=w*count
    return M


def block_input(N,h,low_to_high):
    if sorted(low_to_high)!=list(range(h)):
        raise ValueError("invalid chain order")
    x=[None]*N;rank=0
    for r in low_to_high:
        for i in range(r,N,h):
            x[i]=rank;rank+=1
    return tuple(x)


def quantile_orders(x,h):
    """Exact positive rational interval masses and one common chain order."""
    N=len(x)
    if not 1<=h<N or len(set(x))!=N:
        raise ValueError("ordinary distinct-key array required")
    chains=[x[r::h] for r in range(h)]
    if any(any(a>=b for a,b in zip(c,c[1:])) for c in chains):
        raise ValueError("entry is not h-sorted")
    ends=sorted({Fraction(k,len(c)) for c in chains
                 for k in range(len(c)+1)})
    ans=[]
    for lo,hi in zip(ends,ends[1:]):
        u=(lo+hi)/2
        reps=[c[(u.numerator*len(c))//u.denominator] for c in chains]
        order=tuple(sorted(range(h),key=lambda r:reps[r]))
        ans.append((hi-lo,order))
    return ans


def optimum(N,h,weights,state_limit=1<<20):
    """Returns UNKNOWN without an optimum value when exhaustive DP is too big."""
    if 1<<h>state_limit:
        return dict(status="UNKNOWN",reason="state limit")
    M=matrix(N,h,weights)
    V=[0]*(1<<h);choice=[None]*(1<<h)
    for mask in range(1,1<<h):
        best=-1;pick=None
        for r in range(h):
            if mask>>r&1:
                rest=mask^(1<<r)
                fee=V[rest]+sum(M[s][r] for s in range(h) if rest>>s&1)
                if fee>best:best,pick=fee,r
        V[mask]=best;choice[mask]=pick
    mask=(1<<h)-1;order=[]
    while mask:
        r=choice[mask];order.append(r);mask^=1<<r
    return dict(status="EXACT",value=V[-1],order=order,
                witness=block_input(N,h,order))


def next_gap_optimum(N,h,g,state_limit=1<<20):
    if not 0<g<N: raise ValueError("illegal target gap")
    result=optimum(N,h,{d:1 for d in range(g,N,g)},state_limit)
    if result["status"]!="EXACT": return result
    U=sum(len(range(r,N,h))*(len(range(r,N,h))-1)//2 for r in range(h))
    z=list(result["witness"])
    for r in range(h):
        z[r::h]=reversed(z[r::h])
    result.update(first_two_pass_moves=U+result["value"],
                  first_pass_ceiling=U,original_witness=z)
    return result
