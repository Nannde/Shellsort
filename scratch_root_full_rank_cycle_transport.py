"""Full-rank positive cycle upper transfer with paid INPUT tails.

Outputs are conditional on a proved cycle-integral bound. They are not
claims of a small global Shellsort complexity without that missing bound.
"""
from fractions import Fraction
from math import prod


def capacities(N,k):
    if not 2<=k<=N:raise ValueError('require 2<=k<=N')
    return tuple((N+k-1-r)//k for r in range(k))


def moment(N,k,a):
    ell=capacities(N,k)
    if len(a)!=k or any(not 0<=v<=n for v,n in zip(a,ell)):raise ValueError('invalid counts')
    tau=sum(a)
    return sum(r*v+k*v*(v-1)//2 for r,v in enumerate(a))-tau*(tau-1)//2


def moment_mean(N,k,tau):
    ell=capacities(N,k)
    if not 0<=tau<=N:raise ValueError('rank cut outside input')
    A=Fraction(sum(r*n for r,n in enumerate(ell)),N)
    return A*Fraction(tau*(N-tau),N-1)


def tail_mean_budget(N,k,H):
    if H<0 or 2*H>N:raise ValueError('nonoverlapping rank tails required')
    ell=capacities(N,k)
    A=Fraction(sum(r*n for r,n in enumerate(ell)),N)
    def S(h):
        return A*Fraction(N*h*(h+1)//2-h*(h+1)*(2*h+1)//6,N-1)
    W=S(H)+(S(H-1) if H else 0)
    assert W<= (k-1)*H*H
    return dict(W=W,E=2*W,coarse_W=(k-1)*H*H,coarse_E=2*(k-1)*H*H)


def relative_good(N,k,a,strong=False):
    ell=capacities(N,k);tau=sum(a);small=min(tau,N-tau)
    scale=(32 if strong else 16)*k
    return all(scale*abs(N*v-tau*n)<=n*small for v,n in zip(a,ell))


def full_rank_parameters(N,k):
    ell=capacities(N,k)
    B=N.bit_length();M=73728*k**3*B;H=M+k
    if N<8*H:
        return dict(status='NOT_APPLICABLE',reason='requires N>=8(M+k)',M=M,H=H)
    tails=tail_mean_budget(N,k,H)
    bad_probability=Fraction(2*k*N,(N+1)**12)
    rare_W=Fraction(N*(N-1),2)*bad_probability
    assert rare_W<=Fraction(1,N**8)
    return dict(status='CERTIFIED_PARAMETERS',M=M,H=H,starts=N-2*M+1,
                W_tail=tails['W'],E_tail=tails['E'],rare_W=rare_W,
                rare_E=2*rare_W,cycle_multiplier=Fraction(8,k),
                scope='uniform Fix(k); all word ranks, fixed arbitrary word')


def conditional_upper(N,k,cycle_W,scan_budget,cycle_E=None):
    data=full_rank_parameters(N,k)
    if data['status']!='CERTIFIED_PARAMETERS':return data
    if min(cycle_W,scan_budget)<0 or (cycle_E is not None and cycle_E<0):
        raise ValueError('nonnegative proved cycle integrals and scans required')
    W=Fraction(8,k)*cycle_W+data['W_tail']+data['rare_W']
    out=dict(status='CONDITIONAL_UPPER',W=W,C=W+scan_budget,parameters=data,
             premise='cycle integrals must be proved upper bounds, not sampled means')
    if cycle_E is not None:out['E']=Fraction(8,k)*cycle_E+data['E_tail']+data['rare_E']
    return out


def integer_eighth_root(n):
    if n<0:raise ValueError('nonnegative argument required')
    lo=0;hi=1<<((n.bit_length()+7)//8)
    hi=max(hi,1)
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**8<=n:lo=mid
        else:hi=mid
    if hi**8<=n:return hi
    return lo


def cap_recursive_word(N,merger_builder,arity_builder=None,base_cap=2):
    """Concrete coherent-cap composition, independent of realized input.

    A merger_builder(cap,k) must sort BOTH Fix(k) sizes cap and cap-1.
    A final gap 1 suffices for correctness but not for the missing mean bound.
    """
    if N<1:raise ValueError('positive input size required')
    if N<=base_cap:return (1,) if N>1 else ()
    if arity_builder is None:k=max(2,integer_eighth_root(N-1))
    else:k=arity_builder(N)
    if not 2<=k<N:raise ValueError('require 2<=arity<cap')
    child=(N+k-1)//k
    prefix=tuple(k*g for g in cap_recursive_word(child,merger_builder,arity_builder,base_cap))
    suffix=tuple(merger_builder(N,k))
    if any(g<1 or g>=N for g in prefix+suffix):raise ValueError('word contains illegal cap gap')
    return prefix+suffix
