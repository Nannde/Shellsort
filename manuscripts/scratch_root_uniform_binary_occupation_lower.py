"""Uniform INPUT binary bridge occupation; no random-WORD claim.

Exact finite coefficients and certified lower bound use fixed actual words.
"""
from fractions import Fraction
from math import comb,isqrt
from scratch_root_binary_first_fold_branching import normal_word,profile,area_lower


def coefficients(N):
    if N<2:raise ValueError("N>=2 required")
    m=N//2
    denominator=comb(N,m)
    b=[comb(N,m-j) for j in range(m+1)]
    nums=[0]*(m+1)
    tail=0
    for e in range(m,0,-1):
        if N%2==0:nums[e]=b[e]+2*tail
        else:nums[e]=2*(b[e]+tail)
        tail+=b[e]
    return denominator,nums


def expectation(N,word):
    normal=normal_word(N,word);A=profile(N//2,normal)
    den,nums=coefficients(N)
    return Fraction(sum(v*a for v,a in zip(nums,A)),den)


def input_lower(N):
    if N<2:raise ValueError("N>=2 required")
    m=N//2;L=isqrt(m)//2;r=L//2
    if not r:return dict(N=N,L=L,r=r,value=Fraction(0))
    den,nums=coefficients(N)
    assert all(2*nums[e]>=L*den for e in range(1,r+1))
    return dict(N=N,L=L,r=r,value=Fraction(L*area_lower(r)["value"],2))


def finite_input_lower(N):
    """Certified lower envelope, not the exact optimum expected word cost."""
    den,nums=coefficients(N)
    best=0;parent=0
    for r in range(1,N//2+1):
        value=nums[r]*area_lower(r)["value"]
        if value>best:best=value;parent=r
    return dict(N=N,r=parent,value=Fraction(best,den),
                scope="lower bound only; not an optimum word value")


def completed_binary_average_lower(H):
    if H<1:raise ValueError("positive dyadic exponent required")
    N=2**H
    return sum((N//(2**j))*input_lower(2**j)["value"] for j in range(1,H+1))
