# An all-size harmonic bound for true unit-span Gray biclique histories

2026-10-18. Joint positive derivation by root, actual-fee and inverse-pressure
routes. This is a proved bound on one genuine ordinary numerical history,
not an independent-rank relaxation. The mixed-span shared fee remains
open, so this lemma is not a stopping result or a global Shellsort upper.

Let m=2^J. On physical source coordinates 0,...,m-1 and sink coordinates
0,...,m-1, execute every source/sink comparator once. The time of a
physical pair depends on its ordinary difference (up to a fixed offset).
Assume this priority is the reflected bit-reversed Gray restriction: all
differences sharing their first k low bits are visited together before
their two bit-k children are separated. Reversal, translations, and
restriction from a larger such dyadic interval preserve the argument.
Comparators with equal difference are disjoint and commute.

Suppose EVERY successful numerical exchange in this one actual history
has span one in the distinct ranks of these 2m keys. Then

    W <= sum_(r=1)^m floor(m/r) <= m H_m.             (GU1)

This is O(m log(m+1)), valid for every original numerical ordering.
It allows genuine repeated numerical pairs and active physical cycles.

## The actual crossing graph has nested neighborhoods

List physical-site tokens in increasing numerical-key order. A successful
unit-span comparator exchanges two adjacent tokens: a sink token followed
by a source token. Thus the source-token subsequence and sink-token
subsequence each stay fixed throughout the WHOLE history. Each initially
inverted source/sink token pair crosses exactly once; no ordered pair
crosses. Completing all physical cross comparators separates all sources
below all sinks, so every initial cross inversion really is exchanged.

Consequently the active physical graph is Ferrers: in the fixed source
token order its source neighborhoods are nested. Along a source token,
sink contacts occur in reverse sink-token order; along a sink token,
source contacts occur in forward source-token order. These are two
coherent common orders, not separately chosen directions for four gates.

## A complete active rectangle has product at most m

Take two distinct physical sources x,x' and sinks y,y'. If

    v_2(x-x')=v_2(y-y')=k,

their four difference colors agree below bit k. One diagonal pair of
corners has one bit-k value, the other diagonal pair the opposite value.
Gray priorities finish one child block before starting the other. Hence
the earliest TWO gates of this rectangle are diagonally opposite corners.

The common adjacent-token crossing orders make this impossible if all
four gates are active: their precedence is the 2-by-2 bubble square,
with a unique first corner, two middle opposite-side corners, and a
unique last corner. Two diagonal corners cannot both precede the other
two. Therefore an active rectangle cannot have these equal valuations.

Let X times Y be ANY complete active sub-biclique. The map

    X times Y -> Z/mZ,       (x,y) |-> x+y mod m       (GU2)

is injective. A nontrivial collision has x!=x', y!=y' and
x-x' congruent to -(y-y') modulo m. Both nonzero differences have
absolute value less than m, so their 2-adic valuations are equal and
less than J, contradicting the rectangle obstruction. A collision with
one equal coordinate has both equal. Thus

    |X| |Y| <= m.                                     (GU3)

This product capacity retains both row and column coupling. Merely
counting permitted branches of individual row tries can lose it and
give the much weaker three-child recursion.

The rectangle obstruction and GU3 actually survive arbitrary numerical
spans. After the earlier two diagonal comparators, each of their two
source/sink inequalities holds permanently, since source values decrease
and sink values increase. If both later crossed comparators were also
successful, those four inequalities would form a strict numerical cycle.
Thus every complete rectangle in the GENERAL mixed success graph still
obeys GU3. The all-unit premise is needed for the Ferrers property of
the FINAL SUCCESS graph, not for this rectangle lemma. The current
inversion graph remains Ferrers in mixed histories, but is a different
graph and its initially dense rectangles need not obey GU3.

## Sum the genuine nested rectangles once

Order the m source degrees as d_1>=...>=d_m. Nested neighborhoods imply
that the first r sources share a common neighborhood of size d_r. They
form ONE real active r-by-d_r rectangle in this SAME numerical history.
GU3 gives r d_r<=m, so d_r<=floor(m/r). Summing degrees proves GU1.
No fresh worst input, rank mask or intermediate output is chosen in
this sum. The harmonic loss comes from one nested degree sequence.

## Exact boundary of the theorem

If a success has rank span delta>1, exchanging its two opposite-type
tokens changes delta-1 within-type token pair orders. The invariant
subsequences used above can then change. GU1 is NOT asserted for a
history merely after deleting its nonunit successes: those events have
already changed the true common row/column orders of the surviving
unit actions. The unresolved job is to charge that regeneration across
the actual Gray word with a shared budget.

The complete ordinary numerical isolation in
scratch-root-numeric-primary-isolation.md embeds these Gray cross blocks
into the actual final primary bank of the paid two-bank Shellsort word,
with all earlier passes inert and no outside numerical traffic. Therefore
GU1 is a genuine all-size statement about this source class of actual
Shellsort histories; it is not a theorem only about free binary paths.
Conversely an arbitrary ordinary entry need not have unit-only actions.

The inverse-pressure pure checker had already enumerated all ordinary
numerical inputs of total sizes4 and8: unit-only maxima3 and7, including
an active K_(2,2) example with unequal row/column valuations. The analytic
proof above needs neither a forest assumption nor extrapolation of those
finite maxima. A separate fresh root checker validates the complete
rectangle/product/degree implications on these literal transcripts.

The fresh pure `scratch_root_gray_unit_harmonic_check.py` completed40,344
ordinary numerical inputs, of which2,618 have unit-only actual histories.
It checked nested neighborhoods, every equal-valuation rectangle exclusion,
120 actually active rectangles, every prefix Cartesian sum injection,
and the final integer harmonic bound. Terminal exit0; no old verifier or
registered result was rerun. The all-size proof is GU2--GU3 and the genuine
nested degree sequence, rather than these finite values.
