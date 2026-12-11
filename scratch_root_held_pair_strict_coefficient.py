"""Pure actual macro constructions; WORD-law lower benchmarks only.

No universal schedule lower, no superlinear bound, no random INPUT claim.
New not Lean verified. All construction limits return UNKNOWN without keys.
"""
from fractions import Fraction as F
from math import factorial
from time import monotonic

BASE16=(30,28,26,22,20,2,18,16,14,12,10,23,8,6,3,0,
        31,29,27,24,21,4,19,17,15,13,11,25,9,7,5,1)
BASE_MEAN=F(36855022849,2286144000)
COEFFICIENT=BASE_MEAN/16
EPSILON=COEFFICIENT-1


def _limits(H,N,max_sites):
    if any(type(v)is not int for v in (H,N,max_sites))or H<1 or N<2*H or max_sites<0:
        raise ValueError('Integers H>=1, N>=2H, max_sites>=0 required')
    if N>max_sites:return dict(status='UNKNOWN',reason='explicit output-site limit')


def same_color_blocks(H,N=None,*,first_H_preimage=False,max_sites=100000):
    if N is None:N=2*H
    bad=_limits(H,N,max_sites)
    if bad:return bad
    k,r=divmod(H,16);x=[None]*(2*H)
    for b in range(k):
        for i in range(16):
            x[16*b+i]=32*b+BASE16[i]
            x[H+16*b+i]=32*b+BASE16[16+i]
    for i in range(r):x[16*k+i]=32*k+2*i;x[H+16*k+i]=32*k+2*i+1
    assert all(x[i]<x[H+i]for i in range(H))
    if first_H_preimage:x=x[H:]+x[:H]
    x+=list(range(2*H,N))
    assert sorted(x)==list(range(N))
    return dict(status='constructed_actual_input',H=H,N=N,input=tuple(x),blocks=k,extraPairs=r,
                uniformFullBandMoves=F(H if first_H_preimage else 0)+k*BASE_MEAN,
                wordLaw='First actual H then uniform remaining offsets1..H-1'if first_H_preimage else'Uniform FULL macro offset permutation0..H-1',
                everyWordComparisons=H*N-H*(3*H-1)//2,
                scope='ONE constructed input. Moves exact in the named WORD law; prefix all gaps>=2H genuinely fixed and separately paid. No arbitrary-schedule lower.')


def strict_coefficient_benchmark(H,N=None):
    if N is None:N=2*H
    if any(type(v)is not int for v in(H,N))or H<1 or N<2*H:raise ValueError('H>=1,N>=2H required')
    k=H//16
    return dict(status='proved_constructed_word_law_benchmark',H=H,N=N,
                coefficient=COEFFICIENT,epsilon=EPSILON,constructedHeldMean=k*BASE_MEAN,
                constructedPaidFirstHMean=H+k*BASE_MEAN,
                heldAsymptoticLower=COEFFICIENT*H-BASE_MEAN,
                paidFirstHAsymptoticLower=(1+COEFFICIENT)*H-BASE_MEAN,
                jointNumericPredictionEnergy=2*k*BASE_MEAN,
                exactEveryWordComparisons=H*N-H*(3*H-1)//2,
                scope='Random WORD class lower benchmark only, not a lower on every deterministic word/schedule; generic O(H) remains open')


def arbitrary_macro_to_held_pair(values,*,max_sites=100000):
    x=tuple(values)
    if not x or len(x)%2 or any(type(v)is not int for v in x)or sorted(x)!=list(range(len(x))):
        raise ValueError('Ordinary even permutation0..2m-1 required')
    m=len(x)//2;H=2*m
    if type(max_sites)is not int or max_sites<0:raise ValueError('Nonnegative site limit required')
    if 2*H>max_sites:return dict(status='UNKNOWN',reason='explicit lift output limit')
    y=[None]*(2*H)
    for i in range(m):
        y[2*i]=m+x[i];y[H+2*i+1]=m+x[m+i]
        y[2*i+1]=i;y[H+2*i]=3*m+i
    assert all(y[i]<y[H+i]for i in range(H))and sorted(y)==list(range(2*H))
    return dict(status='exact_full_word_held_pair_lift',H=H,baseWidth=m,input=tuple(y),
                ownOffsets=tuple(1+2*c for c in range(m)),
                scope='ALL parent macro words restrict EXACTLY to the base word; every other parent color genuinely inert. Held H prefix0 moves/scansH.')


def marked_profile_certificate(values,*,max_states=100000,timeout_seconds=30):
    """All-node integer Bellman certificate for ONE fixed held-H input.

    Uses392/401 coupling. Independent checker must reconstruct EVERY
    transition and prove finite acyclicity; it need not trust this builder.
    """
    x=tuple(values)
    if not x or len(x)%2 or any(type(v)is not int for v in x)or sorted(x)!=list(range(len(x))):raise ValueError('Even ordinary permutation required')
    H=len(x)//2
    if not all(x[i]<x[H+i]for i in range(H)):raise ValueError('Actual H-order required')
    if type(max_states)is not int or max_states<0 or timeout_seconds<=0:raise ValueError('Nonnegative states and positive time limit required')
    scale=factorial(H);mask=(1<<H)-1;memo={};start=monotonic();edges=0
    class Limit(Exception):pass
    def fee(low,z):
        nonlocal edges
        key=(low,z)
        if key in memo:return memo[key]
        if len(memo)>=max_states or monotonic()-start>timeout_seconds:raise Limit()
        up=low|(1<<z);L=low&mask;R=low>>H;UL=up&mask;UR=up>>H
        assert not(R&~L)and not(UR&~UL)
        total=active=0
        for d in range(H):
            own=(1<<(H-d))-1;sw=(~L)&(R>>d)&own;us=(~UL)&(UR>>d)&own
            if not(sw|us):continue
            lo2=low^sw^(sw<<(H+d));up2=up^us^(us<<(H+d));mark=lo2^up2
            assert mark and not(mark&(mark-1)) and not(lo2&~up2)
            credit=(sw&~us).bit_count();assert credit<=1
            total+=credit*scale+fee(lo2,mark.bit_length()-1);active+=1;edges+=1
        assert not active or total%active==0
        if len(memo)>=max_states:raise Limit()
        memo[key]=total//active if active else 0
        return memo[key]
    try:
        low=0;roots=[];total=0
        for rank in range(2*H):
            z=x.index(rank);value=fee(low,z);roots.append([low,z,value]);total+=value;low|=1<<z
        mean=F(total,scale)
        return dict(status='exact_fixed_input_marked_certificate',H=H,input=list(x),scale=scale,
                    nodes=[[low,z,v]for(low,z),v in sorted(memo.items())],rankRoots=roots,
                    mean=str(mean),activeTransitions=edges,
                    scope='ONE common original input/rankpath and uniform FULL WORD. Not a maximum over inputs.')
    except Limit:
        return dict(status='UNKNOWN',reason='explicit marked certificate state/time bound; no mean/nodes claimed')
