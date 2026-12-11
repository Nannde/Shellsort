"""Closed form of the positive rank assignment/cover potential.

Exact O(M log M) rank-charge updates; no assignment solver is required.
The existing assignment definition and its Bellman inequalities remain
valid. This module resolves their optimizer by balanced rank intervals.
"""
from fractions import Fraction as F
from scratch_root_ordinary_divisor_energy_bridge import padded,cut_moments


def square_charge_sum(positions,d):
    """Sum over tau=1,...,M of the squared rank-basis residue charges."""
    M=len(positions)
    if d<1 or M%d:raise ValueError('physical divisor required')
    ell=M//d
    # tau=0: all positions HIGH, field value M-i. At each new threshold
    # exactly one rank leaves HIGH; only its physical residue charge moves.
    z=[M*ell-ell*r-d*ell*(ell-1)//2 for r in range(d)]
    total=sum(a*a for a in z);answer=0
    for site in positions:
        r=site%d;total+=M*M-2*M*z[r];z[r]-=M;answer+=total
    return answer


def potential(x,alpha=1):
    if not isinstance(alpha,int) or alpha<1:raise ValueError('positive integer alpha required')
    y=padded(x);M=len(y);positions=[0]*M
    for i,r in enumerate(y):positions[r]=i
    Q=sum((r-i)**2 for i,r in enumerate(y));trace={};d=1
    while d<=M:
        diff=square_charge_sum(positions,d)-square_charge_sum(tuple(range(M)),d)
        trace[d]=M*Q-F(d,M)*diff
        assert trace[d]>=0
        d*=2
    assert trace[M]==0
    value=sum((F(d**alpha,M)*(trace[d]-trace[2*d]) for d in trace if d<M),F(0))
    assert value>=0
    return dict(status='EXACT_CLOSED_FORM',value=value,period=M,alpha=alpha,
                rank_kernel_traces=trace,arithmetic_operations='O(M log M)',
                scope='registered501 assignment minimum; also equals rank edgecover minimum')


def uniform_mean(M,alpha=1):
    if M<2 or M&(M-1):raise ValueError('power-two original INPUT size required')
    if not isinstance(alpha,int) or alpha<1:raise ValueError('positive integer alpha required')
    levels=[1<<j for j in range(M.bit_length()-1)]
    S1=sum(d**(alpha+1) for d in levels);S2=sum(d**(alpha+2) for d in levels)
    new=F(M*(M+1)*S1,6)
    old=F(M*(M+1)*S1,12)+F(M*S2,4)
    assert new<=old
    return dict(status='EXACT_ORIGINAL_UNIFORM_MEAN',Phi=new,old_average_potential=old,
                scope='uniform S_M itself; ordered-sentinel padding is not a uniform reset')


def indicator_potential(sites,M,alpha=1):
    sites=set(sites);t=len(sites)
    if any(i<0 or i>=M for i in sites):raise ValueError('valid sites required')
    U={};d=1
    while d<=M:
        counts=[sum(i%d==r for i in sites) for r in range(d)]
        U[d]=F(d,M)*sum(a*a for a in counts)
        d*=2
    return sum((d**alpha*(U[2*d]-U[d]) for d in U if d<M),F(0))


def graph_green_value(x,alpha=1):
    """Independent dense residue-Laplacian/absolute-rank formula."""
    y=padded(x);M=len(y);tv=F(0);linear=F(0)
    for i in range(M):
        for j in range(i+1,M):
            weight=F(1,M);d=2
            while d<M:
                if (j-i)%d==0:weight+=F(d*(d**alpha-(d//2)**alpha),M)
                d*=2
            a=j-i;b=y[j]-y[i]
            tv+=weight*(abs(b)-a);linear+=weight*a*(b-a)
    return M*tv-2*linear
