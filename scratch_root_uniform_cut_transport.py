"""Exact cut-rank transport for the uniform law on Fix(k).

Only the specified uniform entrance law is priced. No uniform-image reset.
"""
from fractions import Fraction


def chain_lengths(N,k):
    if not isinstance(N,int) or not isinstance(k,int) or N<0 or k<1:
        raise ValueError('nonnegative N and positive k required')
    return tuple((N-1-r)//k+1 if r<N else 0 for r in range(min(k,N)))


def cut_mean(N,k,c):
    if not 0<=c<=N:raise ValueError('physical cut outside array')
    ell=chain_lengths(N,k)
    a=tuple((c-1-r)//k+1 if r<c else 0 for r in range(len(ell)))
    return Fraction(N+1,2)*sum((Fraction(z*(z+1),l+1) for z,l in zip(a,ell)),Fraction(0))-Fraction(c*(c+1),2)


def divisible_cut_mean(N,k,c):
    if N%k:raise ValueError('N divisible by k required')
    if not 0<=c<=N:raise ValueError('physical cut outside array')
    b=c%k
    return Fraction((k-1)*c*(N-c)+(N+1)*b*(k-b),2*(N+k))


def geometric_lengths(N):
    """Successively retain the first ceiling-half of the remaining suffix."""
    if N<1:raise ValueError('N positive required')
    answer=[];remaining=N
    while remaining:
        n=(remaining+1)//2;answer.append(n);remaining-=n
    return tuple(answer)


def partition_mean_bounds(N,k,lengths):
    if sum(lengths)!=N or any(n<=0 for n in lengths):raise ValueError('invalid partition')
    cuts=[];c=0
    for l in lengths[:-1]:c+=l;cuts.append(c)
    cut_means=[cut_mean(N,k,c) for c in cuts]
    shared=sum(cut_means,Fraction(0))
    coarse=(k-1)*sum(min(c,N-c) for c in cuts)
    assert 0<=shared<=coarse
    return dict(cuts=cuts,exact_cut_means=cut_means,
                mean_Cross_upper=shared,mean_W_l1_upper=shared,
                mean_C_l1_with_actual_boundary_records_upper=shared,
                mean_jointE_l1_upper=2*shared,coarse=coarse,
                local_law='actual block projection; not uniform Fix(k) reset')
