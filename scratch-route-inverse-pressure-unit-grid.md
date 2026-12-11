# A genuine adjacent-rank token grid behind unit-factor regeneration

2026-10-18. Exact all-unit reduction inside one ordinary fixed-role
complete biclique. This is not a wholeword bound or a claim that the
unit graph stays a forest. It helps locate the missing shared record.

Take left sites L and right sites R, always sending the smaller value
left. Invert the permutation: list physical-site tokens in increasing
numerical-rank order. If EVERY successful comparison in the actual
history has numerical span one, a success is exactly an adjacent
transposition of a right-site token followed by a left-site token.

The subsequence of left-site tokens, and the subsequence of right-site
tokens, are consequently invariant throughout this entire history.
Every initially inverted right/left token pair crosses exactly once,
and no initially ordered pair crosses. The final separation property
of the complete biclique proves completeness of these crossings.

Number the two fixed token subsequences in increasing order. The set
of crossings is a Ferrers/chain bipartite graph: earlier left tokens
have subsets of the initially preceding right tokens of later left
tokens. Along a fixed left token its right tokens cross in decreasing
subsequence order. Along a fixed right token its left tokens cross in
increasing subsequence order. Thus each complete rectangle of crossings
has common monotone row and column directions, not four independently
chosen local directions.

This reduction uses physical-site tokens in numerical-rank order. It
does NOT assert that those tokens are initially ordered by physical
coordinate; their two fixed orders may each be arbitrary permutations.

## A specific Gray obstruction, with its quantifier preserved

In a reflected bit-reversed Gray diagonal schedule, the time block of
the physical pair (i,j) depends on i-j. Let a rectangle use row difference
u and column difference v with

    valuation_2(u)=valuation_2(v)=k.

All four diagonal differences share bits below k. The two diagonal
corners share one bit at k, while the other diagonal pair shares the
opposite bit. The reflected schedule visits one bit class completely
before the other, regardless of which class comes first. Hence the
earliest TWO of the four gates are diagonal corners. They cannot both
be earlier than both remaining corners in a genuine adjacent-bubble
rectangle: its common row/column precedence has a unique first corner,
then two mutually incomparable off-diagonal corners, then the last.
No such rectangle can therefore be fully active in an all-unit history.

The conclusion requires equal valuations. Unequal-valuation rectangles
can have their first two gates in one physical row or column, which is
compatible with adjacent bubble order. One cannot replace this lemma by
the false assertion that all four-cycles, or all unit-factor rebuilding,
are forbidden.

For a fixed k, this prohibits an active rectangle whose two rows share
their low k bits and split at bit k, and whose two columns do likewise.
Together with the common Ferrers orders this is a concrete simultaneous
constraint across all k. A proven summation of its surviving cells would
be a useful positive result; it has not been supplied here.

## Nonunit regeneration is the actual remainder

A successful exchange of numerical span delta>1 swaps two nonadjacent
opposite-side tokens in rank order. The delta-1 intervening tokens include
both types. The exchange changes the relative order of one endpoint
with each intervening token of its OWN type, so the number of within-type
pair inversions it changes is EXACTLY delta-1. These changes are not all
of the same sign in one globally fixed physical ordering.

Thus nonunit events are precisely what can regenerate the fixed token
orders required by the all-unit argument. Replacing their history by
fresh arbitrary Ferrers orders would again erase the common-history fee.
The delta-1 count matches the actual rank-excess budget in root's CE
component theorem; no small total rank-excess bound is presumed.

The fresh checker enumerates all ordinary permutations for total sizes
4 and8, accepts only histories whose every success is truly unit-span,
and checks the fixed token orders, exact crossing sets, and common
row/column directions. Their maximum unit-only successes are3 and7.
These two finite values do not prove a linear bound at larger sizes.

The all-unit active graph need not be a forest. A genuine size8 example
in the same forward Gray network is

    input = (0,1,4,5,6,2,7,3),
    successful physical pairs = (2,7),(2,5),(3,7),(3,5),
    successful rank pairs = (4,3),(3,2),(5,4),(4,3).

All four exchanges have span one and the physical graph is a four-cycle.
The row difference is1 and column difference2, so it does not contradict
the equal-valuation obstruction. The same numerical pair(4,3) repeats
with its required genuine enclosing ranks2 and5. Thus forbidding every
cycle, or charging each unit cycle to a nonunit success, is false even
before the complications of a full Shellsort history.

## The mixed-history part of the rectangle constraint survives

The equal-valuation rectangle prohibition in fact holds for arbitrary
distinct numerical spans in a fixed-role history. By the time both early
diagonal gates have completed, their two genuine numerical orders hold.
Outside comparisons can only lower each source and raise each sink, so
these two orders persist. If one later cross gate is inverted, those
two orders force the other cross gate wholly ordered. It cannot become
inverted later. This argument uses actual gate outputs even when an
early gate performed no exchange.

Thus the active physical graph of a mixed history still forbids every
equal-valuation complete rectangle. What the unit hypothesis supplies is
the fixed two token orders and hence nested neighborhoods. The latter
property, combined with the rectangle constraint, is exactly what root
and actual-fee used to finish the all-unit harmonic theorem in
scratch-root-gray-unit-harmonic-theorem.md. Its all-size estimate is

    W <= sum_(r=1)^m floor(m/r) <= m H_m.

Indeed any complete active sub-biclique X times Y injects into residues
modulo m by (x,y)->x+y: a nontrivial collision would give an equal-valuation
forbidden rectangle. So |X||Y|<=m, and the first r nested rows give the
same-history inequality r*d_r<=m. No independent row-trie bound substitutes
for this Cartesian product capacity.

For mixed histories the rectangle condition remains true while those
common nested rows are dynamically regenerated. In inverse-rank token
coordinates each nonunit exchange is precisely a stable delete/insert
in the source subsequence and a stable delete/insert in the sink
subsequence. These are two endpoint accesses with potentially long
crossed token intervals; their honest total pair-order changes are
delta-1. This is a concrete zipper/access object for the continuing
positive work, rather than a claim that each fresh Ferrers epoch is
free or that each access has already been paid.
