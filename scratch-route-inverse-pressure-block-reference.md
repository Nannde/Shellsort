# One paid ordinary numerical block reference retains ALL old orders

2026-10-18. Exact wholeword reference lemma, not a move upper theorem.
It uses the established adjacent-numeric-label Lipschitz theorem307 once
on the entire actual word. No intermediate input is reset.

Let x be an ordinary permutation of0,...,N-1 retaining ANY set S of
positive gap orders. Partition numerical ranks into consecutive blocks
of size at most Delta. Form y by keeping each key in its original rank
block, but assigning that block's consecutive numerical ranks in increasing
physical-site order. Then y retains EVERY order in S simultaneously.
Indeed for any old i<j, x_i<x_j. If their ranks belong to distinct
blocks, the block order forces y_i<y_j. If they belong to one block,
physical canonical assignment again gives y_i<y_j. No per-anchor repair
or old-order multiplicity is required.

The rank-label permutation x_i->y_i acts only within blocks. Thus

    Kendall(x,y)<=sum_blocks binom(|block|,2)
                 <=N(Delta-1)/2.

For ANY entire fixed ordinary gap word w, including repeats and arbitrary
order, theorem307 gives the once-only paid reference comparison

    W_w(x)<=W_w(y)+N(Delta-1)/2,
    C_w(x)<=C_w(y)+N(Delta-1)/2.                       (BR1)

The same word is run on both ordinary distinct-rank inputs. For growing
q, taking Delta=o(log^2q) makes this conversion fit a sub-log-squared
move target, provided a sufficient bound on the block-canonical y is
actually proved. Such a bound is NOT provided here.

One cannot replace y by equal-valued rank blocks at zero extra cost.
Complete comparison sorting commutes with monotone coalescing at the
level of actual output values, but its move count includes every true
intrablock g-chain inversion. Outside keys may transport two members
of a rank block to new relative physical positions before a later pass,
so the SAME pair can be exchanged again. The earlier fixed-role motif
and genuine ordinary examples already show this transport debt.
The small initial Kendall distance controls W(x)-W(y); it does NOT
control W(y)-W(coalesced y).

## Exact zero-footrule packet identity

For a real zero-footrule inversion exchange A>B at i<j with g=j-i,
if both keys lie left of target, their positive credits satisfy

    m_A=A-i, m_B=B-j, m_A-m_B=(A-B)+g,
    (m'_A,m'_B)=(m_B+(A-B),m_A-(A-B)).                 (BR2)

Thus small numerical span is an almost exact exchange of credit masses.
At span0 the two masses would merely swap, leaving every symmetric
mass potential unchanged. At genuine span delta>=1,

    m_A^2+m_B^2-(m'_A)^2-(m'_B)^2=2g delta.

The negative-credit case has the same identity with the direction
reversed. Consequently a simple convex credit entropy can be nearly
neutral on small spans even while g is large. This motivates a common
numeric rank-block transport record, but it does not itself bound its
length. The canonical reference in BR1 is one legitimate way to impose
initial rank-block order without forgetting the later outside transport.

The positive question is whether Gray time-color geometry plus true
component degree/rank-slot/cycle refunds makes these block-canonical
histories recordable at the desired shared price. No such assertion is
made until the actual common record is constructed and bounded.
