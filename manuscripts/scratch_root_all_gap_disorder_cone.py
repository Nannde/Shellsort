"""Period-free all-gap binary inventories and paid time-dependent Green cone.

E_d is EXACTLY Q(x)-Q(F_d x)=2d*sum inverted rank spans in d-chains.
Every binary threshold inventory is monotone under every complete pass.
Ordinary unweighted d-inversion counts need not be monotone.
"""
from fractions import Fraction as F
from math import comb
from scratch_root_ordinary_divisor_energy_bridge import validate_input,pass_literal


def inventory(x,d):
    validate_input(x);n=len(x)
    if not isinstance(d,int) or d<1:raise ValueError('positive integer gap required')
    crossings=[0]*(n+1);count=span=0
    for i in range(n):
        for j in range(i+d,n,d):
            if x[i]>x[j]:
                count+=1;span+=x[i]-x[j]
                for tau in range(x[j]+1,x[i]+1):crossings[tau]+=1
    assert sum(crossings)==span
    return dict(energy=2*d*span,span=span,inversions=count,crossings=tuple(crossings))


def energy_fast(x,d):
    validate_input(x)
    if not isinstance(d,int) or d<1:raise ValueError('positive integer gap required')
    y=list(x)
    for r in range(min(d,len(x))):y[r::d]=sorted(y[r::d])
    value=sum((a-i)**2-(b-i)**2 for i,(a,b) in enumerate(zip(x,y)))
    assert value>=0
    return value


def uniform_mean(n,d):
    if n<1 or not isinstance(d,int) or d<1:raise ValueError('positive size/gap required')
    pairs=sum(comb((n+d-1-r)//d,2) for r in range(min(n,d)))
    return F(d*(n+1)*pairs,3)


def dyadic_weights(n,alpha=1):
    if n<1 or not isinstance(alpha,int) or alpha<1:raise ValueError('positive size and integer alpha required')
    out={};d=1
    while d<n:
        out[d]=1 if d==1 else d**alpha-(d//2)**alpha
        d*=2
    return out


def potential(x,weights):
    if any(not isinstance(d,int) or d<1 or a<0 for d,a in weights.items()):
        raise ValueError('positive gaps and nonnegative rational weights required')
    return sum((F(a)*energy_fast(x,d) for d,a in weights.items()),F(0))


def actual_priced_history(x,word,weights):
    """weights[t] prices the current state; length T+1 includes terminal price."""
    validate_input(x);word=tuple(word);weights=tuple(weights)
    if len(weights)!=len(word)+1:raise ValueError('one price map per state required')
    current=tuple(x);initial=potential(current,weights[0]);reprice=F(0);positive_reprice=F(0)
    paid=F(0);rows=[]
    for t,g in enumerate(word):
        before=potential(current,weights[t]);out,W,C,B=pass_literal(current,g)
        after_old=potential(out,weights[t]);after_new=potential(out,weights[t+1])
        span=inventory(current,g)['span']
        multiplier=sum((F(a) for d,a in weights[t].items() if g%d==0),F(0))
        fee=2*g*multiplier*span
        assert before-after_old>=fee>=2*g*multiplier*W
        increment=after_new-after_old;reprice+=increment
        keys=set(weights[t])|set(weights[t+1])
        upper=sum((max(F(0),F(weights[t+1].get(d,0))-F(weights[t].get(d,0)))*energy_fast(out,d)
                   for d in keys),F(0))
        assert upper>=increment;positive_reprice+=upper;paid+=fee
        assert paid<=initial+reprice-after_new<=initial+positive_reprice-after_new
        rows.append(dict(g=g,W=W,C=C,scans=B,multiplier=multiplier,
                         weighted_rankspan=fee,reprice=increment,reprice_upper=upper))
        current=out
    return dict(output=current,initial=initial,terminal=potential(current,weights[-1]),
                weighted_rankspan=paid,reprice=reprice,positive_reprice=positive_reprice,rows=rows)
