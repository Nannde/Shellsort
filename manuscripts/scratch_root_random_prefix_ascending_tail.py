"""Actual D_H random-prefix/ascending-tail laws and CYCLIC mean energy.

No writes. Closed formulas apply ONLY to the explicit descending-parity
input D_H and the stated word laws, NOT uniform INPUT or all schedules.
Classical finite order statistics; not Lean-verified.
"""
from fractions import Fraction as F
from math import comb


def _size(H):
    if type(H) is not int or H<1:raise ValueError('Positive integer H required')


def random_prefix_ascending_tail_mean(H,k):
    """Uniform ordered k FULL colors, remaining colors numerically ascending."""
    _size(H)
    if type(k) is not int or not 0<=k<=H:raise ValueError('Prefix length 0<=k<=H required')
    residual=F(H-k,k+1)
    prefix=F(k*(H+1),k+1)
    tail=F((H-k)*(H+1),(k+1)*(k+2))
    total=prefix+tail
    excess=F((H-k)*(H-k-1),(k+1)*(k+2))
    assert total==H+excess
    return dict(status='exact_stated_input_and_word_law',H=H,k=k,
                expectedResidualWidth=residual,actualExpectedPrefixMoves=prefix,
                actualExpectedAscendingTailMoves=tail,actualExpectedTotalMoves=total,
                excessOverUniformFullWord=excess,keyComparisonsEveryWord=H*(H+1)//2,
                scope='ONE explicit D_H input; uniform first k distinct GLOBAL colors, then all unused colors ascending. Not ALL-input bound, not uniform INPUT')


def random_prefix_residual_distribution(H,k,*,max_terms=100000):
    _size(H)
    if type(k) is not int or not 0<=k<=H:raise ValueError('Prefix length 0<=k<=H required')
    if type(max_terms) is not int or max_terms<0:raise ValueError('Nonnegative distribution limit required')
    terms=1 if k==0 else H-k+1
    if terms>max_terms:return dict(status='UNKNOWN',reason='explicit residual-distribution term limit')
    if k==0:return dict(status='exact',probabilities=((H,F(1)),))
    den=comb(H,k)
    return dict(status='exact',probabilities=tuple((r,F(comb(H-r-1,k-1),den)) for r in range(H-k+1)),
                scope='Distributional equality to minimum of k sampled labels0..H-1; not pathwise equality to the physical color minimum')


def cyclic_ascending_energy(H):
    """Uniform CYCLIC shift of ascending FULL word, equivalently k1 law on D_H."""
    _size(H)
    m=H//2
    T=F(m*(3*m**3-m**2+12*m-2),3) if H%2==0 else F(3*m**4+5*m**3+15*m**2+10*m+3,3)
    S=2*T/(H*H);W=F((H+1)*(H+2),6);V=2*W-S
    assert V>=0
    return dict(status='exact_cyclic_word_law',rootMeanSquaredTrace=S,
                actualExpectedMoves=W,jointSharedWordInnovationEnergy=V,
                scope='Explicit D_H; uniformly random CYCLIC ascending shift, NOT uniform full permutation. All innovation is in the first-color reveal')


def cyclic_edge_rank_mean(H,i,c):
    """Exact sparse numeric-rank mean entries for ONE available physical edge."""
    _size(H)
    if any(type(v) is not int for v in (i,c)) or not 0<=c<H or not 0<=i<H-c:
        raise ValueError('Available macro edge i,j=i+c required')
    b=(c+1)//2+min(i,H-i-c-1)
    high=2*H-c-1-2*i
    if c==0:return ((high,F(b+1,H)),(high-1,F(-b-1,H)))
    firsthigh=2*H-1-2*i;firstlow=2*H-2-2*(i+c)
    entries=[(firsthigh,F(1,H)),(firstlow,F(-1,H))]
    if b:entries.extend(((high,F(b,H)),(high-1,F(-b,H))))
    assert len({a for a,v in entries})==len(entries)
    return tuple(entries)


def cyclic_odd_central_rank_energy(H):
    _size(H)
    if H%2==0:raise ValueError('Odd H required for this central-rank formula')
    m=H//2
    return dict(status='exact_cyclic_central_rank',rank=H,
                meanSquaredNorm=F(2*m**3+m*m+3*m+1,H*H),
                expectedGrossRankTraffic=F(2*m*m+2*m+1,H),
                scope='ONE central rank of D_(2m+1) under uniform CYCLIC ascending shifts; not the open uniform-full-word single-rank conjecture')
