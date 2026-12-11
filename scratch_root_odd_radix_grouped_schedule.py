"""Complete all-N fixed grouped (2,b)-multiplicative Shellsort words.

Exact INPUT means and fixed-radix leading constants. No global optimality
claim. Computational caps do not change the all-size sorting theorem.
"""
from fractions import Fraction
from functools import lru_cache
from math import log
from scratch_root_uniform_binary_occupation_lower import coefficients


def validate(b):
    if not isinstance(b,int) or b<3 or b%2==0:raise ValueError('fixed odd radix >=3 required')


def merger_word(N,b):
    validate(b)
    if N<1:raise ValueError('positive input size required')
    gaps=[];g=1
    while g<N:gaps.append(g);g*=b
    return tuple(reversed(gaps))


def full_word(N,b):
    validate(b)
    if N<1:raise ValueError('positive input size required')
    powers=[];d=1
    while d<N:powers.append(d);d*=2
    return tuple(d*g for d in reversed(powers)
                 for g in merger_word((N+d-1)//d,b))


def abs_digit_sum(e,b):
    validate(b);s=(b-1)//2;e=abs(e);ans=0
    while e:
        quotient=(e+s)//b;digit=e-b*quotient
        assert -s<=digit<=s
        ans+=abs(digit);e=quotient
    return ans


def abs_digit(e,b,j):
    validate(b)
    power=b**j
    center=(b**(j+1)-1)//2
    return abs(((e+center)//power)%b-(b-1)//2)


@lru_cache(maxsize=2000)
def merger_move_mean(N,b):
    validate(b)
    if N<1:raise ValueError('positive size required')
    if N==1:return Fraction(0)
    den,nums=coefficients(N)
    return Fraction(sum(nums[e]*abs_digit_sum(e,b) for e in range(1,N//2+1)),den)


def exact_full_move_mean(N,b,max_size=10000):
    validate(b)
    if N<1:raise ValueError('positive size required')
    if N>max_size:return dict(status='UNKNOWN',reason='exact binomial work cap',values=None)
    d=1;answer=Fraction(0)
    while d<N:
        n,s=divmod(N,d)
        answer+=(d-s)*merger_move_mean(n,b)+s*merger_move_mean(n+1,b)
        d*=2
    return dict(status='EXACT',value=answer,
                scope='uniform ORIGINAL INPUT; one fixed complete word')


def leading(b):
    validate(b)
    W=Fraction(b*b-1,32*b)
    scan=Fraction(1,2)
    C=W+scan
    denominator=log(2)*log(b)
    return dict(radix=b,scaled_W=W,scaled_C=C,scaled_scan=scan,
                W=float(W)/denominator,C=float(C)/denominator,
                scan=float(scan)/denominator,WC=float(W+C)/denominator,
                W_C_scan=float(W+C+scan)/denominator,
                scope='fixed b, coefficient of N*(ln N)^2; O_b(N ln N) error')


def log_interval(n,terms=120):
    if n<1 or terms<1:raise ValueError('positive log argument and terms required')
    if n==1:return Fraction(0),Fraction(0)
    t=Fraction(n-1,n+1);power=t;low=Fraction(0)
    for j in range(terms):
        low+=2*power/(2*j+1);power*=t*t
    high=low+2*power/((2*terms+1)*(1-t*t))
    return low,high


def fixed_family_optimality_certificate():
    # To compare ratios, omit the common positive factor ln 2.
    candidates=(3,5,7,9,11,13)
    intervals={}
    for b in candidates:
        lo,hi=log_interval(b)
        W=Fraction(b*b-1,32*b);C=W+Fraction(1,2)
        intervals[b]=dict(W=(W/hi,W/lo),C=(C/hi,C/lo),
                          WC=((W+C)/hi,(W+C)/lo))
    for b in candidates:
        if b!=11:assert intervals[11]['C'][1]<intervals[b]['C'][0]
        if b!=7:assert intervals[7]['WC'][1]<intervals[b]['WC'][0]
        if b!=3:assert intervals[3]['W'][1]<intervals[b]['W'][0]
    # For C, the derivative numerator on b>=13 is
    # G16=(b^2+1)ln b-b^2-16b+1, with G16''>0.
    # Both G16(13) and G16'(13) are positive already using ln13>5/2.
    assert log_interval(13)[0]>Fraction(5,2)
    # For W+C use G8, increasing beyond 9, ln9>2 suffices.
    assert log_interval(9)[0]>2
    # For W alone use G0, increasing beyond 3, ln3>1 suffices.
    assert log_interval(3)[0]>1
    return dict(C_radix=11,WC_radix=7,W_radix=3,
                candidates_checked=candidates,intervals=intervals,
                tail_proofs='G16 positive/increasing for b>=13; G8 for b>=9; G0 for b>=3',
                scope='all fixed odd radices in this grouped family only')
