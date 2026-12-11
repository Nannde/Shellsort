"""Whole-word block-rank transport arithmetic, no writes.

Inputs are ordinary permutations. Adjacent numerical-label distance is
EXACTLY cross-block initial inversions, not actual extra sorting moves.
The theorem uses307's fixed-whole-word Lipschitz bound to price it.
"""
from heapq import heappop,heappush
from math import gcd
from fractions import Fraction


def inversions(values):
    a=list(values);rank={v:i for i,v in enumerate(sorted(a))};N=len(a)
    if len(rank)!=N:raise ValueError('Distinct keys required')
    bit=[0]*(N+1);I=0
    for v in reversed(a):
        r=rank[v];j=r
        while j:I+=bit[j];j-=j&-j
        j=r+1
        while j<=N:bit[j]+=1;j+=j&-j
    return I


def rank_block_transport(x,block_lengths):
    x=tuple(x);lengths=tuple(block_lengths);N=len(x)
    if sorted(x)!=list(range(N)):
        raise ValueError('Input must be an ordinary permutation')
    if any(type(v) is not int or v<=0 for v in lengths) or sum(lengths)!=N:
        raise ValueError('Positive block lengths must sum to input length')
    y=[];blocks=[];start=0;internal=0
    for n in lengths:
        a=x[start:start+n];ranks={v:i for i,v in enumerate(sorted(a))}
        local=tuple(ranks[v] for v in a);blocks.append(local)
        y.extend(start+v for v in local);internal+=inversions(local);start+=n
    cross=inversions(x)-internal
    tau=[None]*N
    for old,new in zip(x,y):tau[old]=new
    assert inversions(tau)==cross
    return dict(input=x,blockRankInput=tuple(y),localBlocks=blocks,
                numericalLabelMap=tuple(tau),adjacentLabelDistance=cross,
                crossBlockInversions=cross,
                scope='Exact original-input rank relabeling; same fixed Q on both sides')


def semigroup_cut_budget(generators,*,max_modulus=100000):
    gens=tuple(sorted(set(generators)))
    if not gens or any(type(g) is not int or g<=0 for g in gens):
        raise ValueError('Positive integer generators required')
    d=0
    for g in gens:d=gcd(d,g)
    if d!=1:raise ValueError('Finite cut budget requires gcd1')
    q=gens[0]
    if q>max_modulus:return dict(status='UNKNOWN',reason='modulus limit')
    dist=[None]*q;dist[0]=0;todo=[(0,0)]
    while todo:
        w,r=heappop(todo)
        if dist[r]!=w:continue
        for g in gens:
            s=(r+g)%q;v=w+g
            if dist[s] is None or v<dist[s]:dist[s]=v;heappush(todo,(v,s))
    genus=first=0
    for r,w in enumerate(dist):
        assert w is not None and (w-r)%q==0
        count=(w-r)//q;genus+=count
        first+=count*r+q*count*(count-1)//2
    c=max(dist)-q+1
    return dict(status='exact',q=q,apery=dist,conductor=c,genus=genus,
                firstHoleMoment=first,
                scope='At each cut, initial cross-cut inversions <= sum of semigroup holes weighted by physical lag')


def additive_finite_spectral_certificate(length,finite_all_input_moves,cut_budget):
    if any(type(v) is not int or v<0 for v in (finite_all_input_moves,cut_budget)):
        raise ValueError('Budgets must be nonnegative integers')
    if type(length) is not int or length<=0:raise ValueError('Positive finite length required')
    B=finite_all_input_moves;A=cut_budget;n=length
    return dict(status='conditional_certificate',movePriceLower=Fraction(B,n),
                movePriceUpper=Fraction(B+A,n),
                premise='B must equal the actual maximum on ALL retained-sorted n-inputs of the SAME whole Q; upper only needs a proved maximum upper bound',
                scope='Uniform in whole-word order, repetitions, pass count and critical period')
