"""Cycle-to-edge transport under the TRUE uniform Fix(k) INPUT law.

The fixed word is never randomized.  Cycles are auxiliary averaging flows
on the original rank-count grid; no uniform image reset is performed.
"""
from fractions import Fraction
from itertools import product,combinations
from math import comb,prod,factorial
from scratch_root_periodic_first_active_branching import to_inverse,constants


def capacities(N,k):
    if not 2<=k<=N:raise ValueError('require 2<=k<=N')
    return tuple((N+k-1-r)//k for r in range(k))


def probability(N,k,a):
    ell=capacities(N,k);tau=sum(a)
    if len(a)!=k or any(not 0<=v<=n for v,n in zip(a,ell)):raise ValueError('invalid counts')
    return Fraction(prod(comb(n,v) for n,v in zip(ell,a)),comb(N,tau))


def good(N,k,a,strong=False):
    ell=capacities(N,k);t=sum(a);scale=(32 if strong else 16)*k
    return all(scale*abs(N*v-t*n)<=N*n for v,n in zip(a,ell))


def starts(N):
    return range((N+2)//3,N//2+1)


def ratio(N,k,a,S):
    """P_tau(a)/P_(tau+|S|)(a+1_S), with exact short products."""
    ell=capacities(N,k);t=sum(a);j=len(S);ans=Fraction(1)
    for q in range(j):ans*=Fraction(N-t-q,t+q+1)
    for r in S:ans*=Fraction(a[r]+1,ell[r]-a[r])
    return ans


def state_from_counts_order(a,order):
    k=len(a)
    if sorted(order)!=list(range(k)):raise ValueError('color permutation required')
    position={r:i for i,r in enumerate(order)};tau=sum(a)
    v=tuple(tau+position[r]-r-k*a[r] for r in range(k))
    assert sum(v)==0
    return to_inverse(v)


def marker_fee(N,k,a,r,word):
    ell=capacities(N,k)
    if a[r]>=ell[r]:raise ValueError('next color exhausted')
    low={s+k*j for s in range(k) for j in range(a[s])};z=r+k*a[r]
    W=C=E=0
    for g in word:
        if g<=0:raise ValueError('positive gaps required')
        before=sum(v<z and (z-v)%g==0 for v in low)
        w=z//g-before
        W+=w;C+=w+int(before>0)
        residue=z%g;count=sum(v%g==residue for v in low)
        new_z=residue+g*count
        E+=abs(new_z-z)//g
        next_low=set()
        for residue0 in range(min(g,N)):
            n=sum(v%g==residue0 for v in low)
            next_low.update(residue0+g*j for j in range(n))
        low=next_low;z=new_z
    return W,C,E


def cycle_fee(N,k,a,order,word):
    b=list(a);answer=[0,0,0]
    for r in order:
        fee=marker_fee(N,k,b,r,word)
        answer=[x+y for x,y in zip(answer,fee)];b[r]+=1
    return tuple(answer)


def flow_measure(N,k,max_states=200000):
    """Small exact auxiliary cycle edge-flow; no word-dependent choices."""
    ell=capacities(N,k)
    if prod(n+1 for n in ell)>max_states:
        return dict(status='UNKNOWN',reason='count-state cap',values=None)
    flow={};T=set(starts(N));mass=Fraction(0)
    for a in product(*(range(n+1) for n in ell)):
        if sum(a) not in T or not good(N,k,a) or any(v==n for v,n in zip(a,ell)):continue
        P=probability(N,k,a);mass+=P
        for r in range(k):
            others=[i for i in range(k) if i!=r]
            for j in range(k):
                for S in combinations(others,j):
                    b=list(a)
                    for i in S:b[i]+=1
                    key=(tuple(b),r)
                    flow[key]=flow.get(key,Fraction(0))+P/Fraction(k*comb(k-1,j))
    return dict(status='EXACT',flow=flow,start_mass=mass)


def _max_power(base,target,factor):
    if base>target:return None
    bound=target//base;lo=0;hi=bound.bit_length()+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if pow(factor,mid)<=bound:lo=mid
        else:hi=mid
    return lo


def finite_mean_lower(N,k,passes=None,max_bit_work=2000000):
    if not 2<=k<=N:raise ValueError('require 2<=k<=N')
    if passes is not None and (not isinstance(passes,int) or passes<1):raise ValueError('positive pass bound required')
    if k>256 or (k-1)*N.bit_length()>max_bit_work:
        return dict(status='UNKNOWN',reason='integer work cap',values=None)
    result=dict(status='LOWER_BOUND',N=N,k=k,value=Fraction(0),
                scope='uniform Fix(k) actual moves; arbitrary fixed complete word')
    if N<1024*k**4:return result
    C=2**(k+2)*(2*k)**((k+1)//2)
    R=constants(k,2*N)['R'];target=factorial(k)**2*N**(k-1)
    base=(4*C)**2
    h=_max_power(base,target,R*R)
    if h is None:return result
    mode='first-active capacity';best=h;best_q=None
    if passes is not None:
        for q in [2,3,4,8,16,32,64,128,256]:
            if 2*k*passes*(q+1).bit_length()>max_bit_work:continue
            code_base=base*pow(q+1,2*k*passes)
            code_target=target*pow(q-1,2*k*passes)
            hcode=_max_power(code_base,code_target,q**4)
            if hcode is not None and hcode>best:
                best=hcode;mode='signed net-code';best_q=q
    count=N//2-(N+2)//3+1
    result.update(value=Fraction(5*count*(best+1),192*k),h=best,R=R,C=C,
                  starts=count,mode=mode,q=best_q,passes=passes)
    return result
