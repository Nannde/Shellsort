"""Constructive all-N grouped Pratt word and exact uniform INPUT moves.

Classic 2/3-smooth support, ordered by decreasing 2-adic column, then
decreasing power of three. No random WORD or free intermediate law.
"""
from fractions import Fraction
from functools import lru_cache
from math import isqrt
from scratch_root_uniform_binary_occupation_lower import coefficients


def pure_three_word(N):
    if N<1:raise ValueError("positive size")
    g=1;out=[]
    while g<N:
        out.append(g);g*=3
    return tuple(reversed(out))


def digit_weight(e):
    if e<0:e=-e
    count=0
    while e:
        r=e%3
        if r==2:e=(e+1)//3;count+=1
        else:count+=r;e//=3
    return count


def digit_at(e,j):
    power=3**j
    carry=(e+(power-1)//2)//power
    return int(carry%3!=0)


@lru_cache(None)
def binary_mean_moves(N):
    if N<=1:return Fraction(0)
    den,nums=coefficients(N)
    return Fraction(sum(nums[e]*digit_weight(e) for e in range(1,N//2+1)),den)


def grouped_word(N):
    if N<1:raise ValueError("positive size")
    d=1;columns=[]
    while d<N:
        # Integers 3**b < N/d are exactly 3**b < ceil(N/d).
        local=(N+d-1)//d
        columns.append(tuple(d*g for g in pure_three_word(local)))
        d*=2
    return tuple(g for column in reversed(columns) for g in column)


def node_decomposition(N):
    if N<1:raise ValueError("positive size")
    d=1;rows=[]
    while d<N:
        n,a=divmod(N,d)
        rows.append(dict(d=d,short=n,long=n+1,long_count=a,short_count=d-a))
        d*=2
    return rows


def full_mean_moves(N):
    return sum(row["long_count"]*binary_mean_moves(row["long"])
               +row["short_count"]*binary_mean_moves(row["short"])
               for row in node_decomposition(N))


def binary_digit_decomposition(N):
    if N<2:return dict(J=0,mean=Fraction(0))
    m=N//2;den,nums=coefficients(N)
    scale=1;J=0
    while 3*scale<=isqrt(m):
        scale*=3;J+=1
    mass=sum(nums);first_moment=sum(e*nums[e] for e in range(1,m+1))
    low=0;low_error=Fraction(0)
    for j in range(J):
        actual=sum(nums[e]*digit_at(e,j) for e in range(1,m+1))
        error=Fraction(actual)-Fraction(2*mass,3)
        assert abs(error)<=3**(j+1)*nums[1]
        low+=actual;low_error+=error
    high=sum(nums[e]*sum(digit_at(e,j) for j in range(J,len(pure_three_word(N))))
             for e in range(1,m+1))
    assert low+high==sum(nums[e]*digit_weight(e) for e in range(1,m+1))
    # Each high digit j forces e >= (3**j+1)/2; summing 2e/3**j
    # yields the exact safe tail estimate below.
    assert high*scale<=3*first_moment
    return dict(J=J,scale=scale,mass=Fraction(mass,den),
                first_moment=Fraction(first_moment,den),
                low_error=low_error/den,high=Fraction(high,den),
                mean=Fraction(low+high,den))
