# Exact geometry of the half-conductor hole lists

2026-10-17, mutable unregistered research. This supplies a useful
structural simplification for the compressed-index reflected-Gray word;
it does not bound that word's moves.

Start S0=<q,q+1>. Suppose a completed batch has genuinely acquired every
missing gap in [H,H+q), with q still held, and all its chosen gaps are
at least H. Its new retained semigroup is exactly

    S_new = S_old union [H,infinity).

The inclusion from left to right holds because every newly adjoined
positive generator is >=H. The reverse inclusion holds because each
residue has a representative in [H,H+q), and q is held. Consequently,
after any sequence of these COMPLETE batches, the holes below the new
conductor are precisely the original S0 holes below that conductor.
No extra fragmented Apéry shape is introduced by a completed batch.
Partial batches still have genuinely changing Apéry data.

Let H=Tq+s with 0<=s<q and assume H>=q. An integer g=tq+r is an S0
hole exactly when 0<=t<r<q. The complete basis in [H,H+q) is therefore
the union of the following at most two integer intervals, with empty
intervals omitted:

    I1=[max(H,Tq+T+1), (T+1)q-1],
    I2=[(T+1)q+T+2, H+q-1].

When both are nonempty the absent block between them has length T+2.
Thus if A is the first hole and n1=|I1|, the sorted hole-list map is

    b_i=A+i+(T+2)*1_(i>=n1).

It is a unit-slope translation with one jump, rather than an arbitrary
increasing list. A single interval is the zero-jump case. The exact
post-batch conductor is

    c_new=H       if s>=T+2,
    c_new=Tq      if s<=T+1,

for 1<=T<q-1, the range used before stopping well above q. In the second
case every site in [Tq,H) is already in S0; the preceding site's residue
q-1 is still a hole. For the first power-of-two-q batch,

    H=q(q-1)/2,   c_new=q(q-2)/2,   |basis|=q/2.

All basis gaps are genuine fundamental holes at their actual checkpoint:
initially 2g>=2H>=c_old and 3g>=c_old, and held orders persist. A fixed
order cannot make a later hole in this same interval already held via a
previous gap: two new gaps have sum >=2H>=c_old, and a previous new gap
plus a positive old-semigroup element differs
from that previous gap by at least q, outside this q-wide interval.
Thus the formula also describes the exact static list executed by the
Gray API.

The reflected index order satisfies pi_(2n)=(2pi_n,
2reverse(pi_n)+1). Restricting the one-jump map to even or odd indices
again gives a one-jump affine map, with threshold ceil(n1/2) or
floor(n1/2). This is a concrete finite recursive geometry that may allow
the physical-gap Gray argument to absorb the exceptional block. The
ordinary matching outcomes and moving background are still required;
this list identity alone supplies no move-cost recurrence.
