"""Exact same-original worst moves for the grouped fixed odd-radix family.

The minimax formula is for this explicit word, not for all gap schedules.
"""
from functools import lru_cache
from math import log
from fractions import Fraction
from scratch_root_odd_radix_grouped_schedule import validate,abs_digit_sum,full_word,log_interval


@lru_cache(maxsize=3000)
def merger_worst(N,b):
    validate(b)
    if N<1:raise ValueError('positive size required')
    m=N//2
    if not m:return dict(value=0,edge=0,input=(0,))
    A=[abs_digit_sum(e,b) for e in range(m+1)]
    prefix=0;best=-1;chosen=None
    for j in range(1,m+1):
        prefix+=A[j]
        value=prefix+(m-j)*A[j]
        if value>best:best=value;chosen=j
    colors=[1]*chosen+[c for _ in range(m-chosen) for c in [0,1]]+[0]*(chosen+N%2)
    used=[0,0];out=[None]*N
    for rank,c in enumerate(colors):out[c+2*used[c]]=rank;used[c]+=1
    assert len(colors)==N and all(out[i]<out[i+2] for i in range(N-2))
    return dict(value=best,edge=chosen,input=tuple(out))


@lru_cache(maxsize=3000)
def _full_source(N,b):
    if N==1:return (0,),0
    parent=merger_worst(N,b)
    first,w0=_full_source((N+1)//2,b)
    second,w1=_full_source(N//2,b)
    values0=parent['input'][::2];values1=parent['input'][1::2]
    out=[None]*N
    out[::2]=[values0[r] for r in first]
    out[1::2]=[values1[r] for r in second]
    return tuple(out),w0+w1+parent['value']


def full_worst_source(N,b,max_size=10000):
    validate(b)
    if N<1:raise ValueError('positive size required')
    if N>max_size:return dict(status='UNKNOWN',reason='source construction cap',values=None)
    x,value=_full_source(N,b)
    # Independent closed node sum for the same complete word.
    total=0;d=1
    while d<N:
        n,s=divmod(N,d)
        total+=(d-s)*merger_worst(n,b)['value']+s*merger_worst(n+1,b)['value']
        d*=2
    assert total==value
    return dict(status='EXACT',input=x,worst_moves=value,word=full_word(N,b),
                scope='one original input attains this fixed word maximum')


def worst_leading(b):
    validate(b)
    W=Fraction(b-1,8);C=Fraction(b+3,8);den=log(2)*log(b)
    return dict(b=b,scaled_W=W,scaled_C=C,scaled_WC=W+C,
                W=float(W)/den,C=float(C)/den,WC=float(W+C)/den,
                W_second=-float(Fraction(b-1,4))/den,
                C_second=-float(Fraction(b-1,4))/den,
                scope='leading N ln^2 N and next N ln N lnln N; fixed b')


def worst_radix_certificate():
    def interval(b,numerator):
        lo,hi=log_interval(b)
        return numerator/hi,numerator/lo
    c3=interval(3,Fraction(6,8));c5=interval(5,Fraction(8,8))
    assert c5[1]<c3[0]
    assert log_interval(5)[0]>Fraction(8,5)
    # (b+3)/ln b increases for all b>=5 because ln b-1-3/b >0.
    # (b-1)/ln b increases for b>=3 because ln b-1+1/b >0.
    # W+C proportional to (b+1)/ln b increases for b>=5;
    # compare b=3 and 5 exactly for its remaining candidates.
    wc3=interval(3,Fraction(4,4));wc5=interval(5,Fraction(6,4))
    assert wc3[1]<wc5[0]
    return dict(C_radix=5,W_radix=3,WC_radix=3,
                scope='leading constants over fixed odd b>=3 in this word family')
