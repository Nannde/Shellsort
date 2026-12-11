# Full insertion inversion pairs leave bounded multiple-predecessor defects

2026-10-18. Positive all-size packet construction for the actual complete
ordinary insertion pass, including nonmatching long chains. It extends
the matching SP3 geometry without claiming unit packet injectivity or
that its output lags have a free later deadline.

Let X hold R>0, execute the complete ordinary g-pass, and call its ONE
actual output Y. Take any INITIAL inverted pair in one g-chain, with
larger rank a before smaller rank b. Its rank span is delta=a-b>=1.
Standard insertion charges this pair exactly one successful shift.

Let P,Q be the FINAL physical positions of these SAME actual numeric
keys a,b in Y. Sorting their common g-chain gives P>Q and

    P-Q=ell*g,     1<=ell<=delta.                    (FP1)

Indeed ell-1 is the number of chain keys whose numerical ranks lie
strictly between b and a. There are at most delta-1 such ranks in the
whole ordinary permutation, proving the bound without matching.

Suppose delta*R<g. The retained R-order of the SAME output says the
values Y_(Q+jR) strictly increase in j. At j=delta they are at least
b+delta=a, and equality is impossible because a occurs uniquely at
P>Q+delta R. Thus there is a first1<=j<=delta with

    c=Y_(Q+jR)>a.

Consequently the actual output contains a genuine inversion

    (Q+jR,P), values(c,a), lag ell*g-jR>0.           (FP2)

It is at the ORIGINAL larger-rank threshold a+1. All sites are inside
the original finite array because Q+jR<P<N. No intermediate exchange
needs to preserve R: only the true old order of the complete pass and
the preserved order of its true output are used.

For delta1 one necessarily has ell=j=1, so EVERY original
adjacent-numerical-rank inversion in an arbitrary complete g-pass leaves
a true output(g-R)-inversion at threshold a+1, whenever R<g.
These delta1 packets are injective because their right endpoint keys a
are different. Thus, without any matching assumption,

    #{actual g-pass shifts of rank span1} <= D_(g-R)(Y).

Here D is exact-lag inversion site count; the witness's larger key c
may be much larger than a, but the original numerical label a is kept.

## Genuine congestion and the two-sorted arity interface

For larger spans, different original inversions(a,b) can share a final
right key a and can choose the SAME witness predecessor Q+jR. No
unit injectivity is asserted. Their number for this a is exactly the
number beta_a of original smaller keys later on its g-chain.
Therefore packet congestion is at most max_a beta_a, an actual arity
quantity that must be charged.

If the true entry holds2g, its even and odd g-chain subsequences are
individually increasing. For every key at its original site, let
alpha count earlier larger keys, beta later smaller keys. Then

    alpha*beta=0.                                   (FP3)

If an earlier larger and a later smaller key both existed, both have
parity opposite to the named key, so they belong to the SAME increasing
parity subsequence; their position order and values contradict each
other. Thus each original key moves in only one direction over its
complete sorted g-chain, with exact net displacement

    g*(beta-alpha), magnitude g*(alpha+beta).

This is a statement about the original key's complete-pass source and
destination, and not a claim that every conceptual microexchange
preserves every old order. In the growing-radix construction the real
cofinite barrier bounds alpha,beta by O(B), so FP2 supplies bounded-
arity packet congestion there. Its set of possible lags is

    ell*g-jR, 1<=ell,j<=delta,

rather than just g-jR. These lags can be below the newly acquired
conductor and must not be declared repaired without a real acquisition
proof. The moderate-span and shared cross-layer fee remain open.

The fresh standalone `scratch-route-actual-positive-full-chain-packets-check.py`
tested11804 true ordinary histories,2137 small-span packets and1876
adjacent-rank packets. It independently enumerated all original same-chain
inversions, used literal complete insertion, and checked final-key
positions and every witness. It checked FP3 whenever2g was actually
held. No old verifier or registration was imported or executed.

For the ACTUAL growing-radix construction, the later note
`scratch-route-global-positive-radix-packet-deadline.md` proves a genuine
one-parent deadline when B>=8 and delta R<g/2: FP2 has h>g/2, whereas
that parent's true global conductor is<3sR/B<=3sR/8. This is a real
arithmetic acquisition on the same word and applies to all ell in FP1.
It does not by itself bound temporal packet activation or common first-
repair congestion, nor does it pay terminal-root or large-span fees.

## Adjacent-rank actions have a full-pass many-anchor amplification

Let A be any set of k different actually retained anchors0<R<g, and
let U count this actual complete pass's original delta1 inversion
pairs. No matching or2g assumption is required. For one such pair
a=b+1, FP1 says its final sites are Q,P=Q+g. At EVERY chosen anchor,

    Y_(Q+R)>a,       Y_(P-R)<b.                     (FP4)

Indeed strict integer R-order gives Y_(Q+R)>=a, but equality is
impossible since the unique a is at P>Q+R. The second inequality is
the symmetric argument from P, with the unique b at Q<P-R.
Thus the unit action forces k forward and k backward ACTUAL output
inversions, all at predecessor lags g-R.

The k larger forward endpoint ranks are distinct, as are the k smaller
backward endpoint ranks. Their combined rank-span is at least k(k+1),
and their combined excess at least k(k-1). Every genuine output defect
link can be a forward witness for only one original unit pair (its
smaller endpoint determines a), and a backward witness for only one
original unit pair (its larger endpoint determines b). Therefore

    k U <= sum_R D_(g-R)(Y),
    k(k+1) U <=2 sum_R L_(g-R,0)(Y),
    k(k-1) U <=2 sum_R L_(g-R,1)(Y).                 (FP5)

This extends the delta1 special case of MA1/MA6 to arbitrary long
complete insertion chains. Different original unit pairs may share
numeric keys; the at-most-two output-link incidence proof still holds.
All clocks are measured on the one true output. FP5 supplies no free
bound on their joint occupation across changing gaps and phases.

## Long-chain arity cannot be discarded from a quantitative inverse bound

For k>=1, take N=6k and the genuine2-sorted input

    X=(3k,0,3k+1,1,...,6k-1,3k-1).

Execute the literal complete g3 pass. The three chain inversion counts
are respectively k(k+1)/2,k(k-1)/2,k(k+1)/2, so

    W_3(X)=(3k^2+k)/2=N^2/24+N/12.

The same actual output consists of the ordered rank blocks

    (3t+1,3t,3t+2),            0<=t<k,
    (3k+3t,3k+3t+2,3k+3t+1),  0<=t<k.

It has exactly2k=N/3 ordinary inversions, all of rank span1. Its
whole ordinary rank-excess H_(1,1)(Y) is ZERO. Thus even adding a
uniform O(N) bulk term does not bound full-pass inverse moves by any
constant multiple of the output(g-R)-excess at R2,g3. The true long
chain arity must remain, and the original large-span actions here
require their separate real energy/payment term. This is compatible
with the radix O(B) arity model and does not refute a poly(B) baseline
plus a single shared Gray recording bill.
