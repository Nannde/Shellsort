# The midpoint uncrossing stock globalizes to the original full array

2026-10-19. Positive actual-history continuation of AU1--AU7. This removes
the two-row-window restriction from the ordinary positive-arc count
payment. The cross-depth entry stock remains unpaid, so this is not a
new final asymptotic Shellsort upper or a stopping result.

Fix a full ordinary array x on N sites, held at EVERY physical gap>=2q.
Fix 0<=alpha<c<beta<=q with c-alpha=beta-c=h>0. Its actual entry also
holds the two physical gaps q+alpha=g-h and q+beta=g+h, g=q+c.
Execute its genuine complete g-pass. Because2g,3g>=2q, this pass is a
matching. All successful physical pairs are determined at entry; the
successes commute and may be serialized in any order.

For every physical h-edge define its NUMERICAL arc using its actual
keys. The positive arcs are

    A_h(x)={(x_(u+h),x_u):x_u>x_(u+h)},

counting physical edge multiplicity. Let X_h(x) count unordered pairs
of these physical arcs with strict endpoint interlacing. Then

    X_h(before)-X_h(after)>=W_g.                      (GU1)

Moreover EVERY physical h-edge retains its comparison orientation,
and its numerical interval shrinks by containment over the pass:

    [min(x'_u,x'_(u+h)),max(x'_u,x'_(u+h))]
       subset [min(x_u,x_(u+h)),max(x_u,x_(u+h))].     (GU2)

No physical block partition, padding, free bank reset, or threshold-
wise optimizer is involved. X_h is one stock on the original N sites.

## Boundary inequalities remain true after any subset of the matching

Consider an entry success at i<j=i+g with old keys A>B. The true held
boundaries give

    x_(i+h)<B<A<x_(j-h),
    x_(i-h)<B, A<x_(j+h)                              (GU3)

whenever a displayed outer index exists. The middle two indices always
exist because0<h<g. Neighbor i+h can itself update only as a SINK.
If it updated as a source A1->B1, the g-h boundary at i+h and j would
give A1<B, while the g+h boundary at i and its target j+h gives A<B1;
these contradict A>B>A1>B1>A. The analogous same-role impossibility
holds for the other three neighboring sites.

If i+h is a sink, its incoming original key lies at i+h-g. That site
and j are separated by2g-h>=2q, so the old held order makes its new
key <B. Thus the FIRST inequality of GU3 remains strict whether or
not that neighbor's matching swap was already performed. If j-h is
a source, its new key comes from j-h+g and is >A by the same distance
2g-h order. The left neighbor i-h can only be a sink and its new
key comes from i-h-g, which is <B by the2g+h order. The right
neighbor j+h can only be a source and its new key is >A similarly.

Consequently GU3 remains true at EVERY partial serialization cut of
this true matching batch. This does not assume complete-pass old-order
preservation at microstates; it proves just these required inequalities
from the ORIGINAL entry comparisons and disjoint matching endpoints.

## Every micro exchange is the exact two-arc uncrossing

At a partial serialization cut, the source i has exactly one incident
positive h-arc, its outgoing one (C,A), with C=current x_(i+h).
Its incoming h-comparison is nonpositive by GU3. Dually sink j has
exactly one incident positive arc (B,D), D=current x_(j-h).
The other two h-comparisons stay nonpositive after the swap as well.
All original keys are distinct and GU3 gives C<B<A<D. Thus the only
changed positive arcs are precisely

    (C,A),(B,D) -> (C,B),(A,D).                       (GU4)

These two arcs lose their own strict interlacing; every other positive
arc's total strict interlacings with the two selected arcs cannot
increase, by AU5's exact five-region membership calculation. An arc
sharing C or D obeys the same strict-boundary check. No other positive
arc shares A or B because their other h-comparisons are nonpositive.
Therefore X_h drops by at least one per actual serialized swap.
Sum over its matching batch to obtain GU1. The same GU3 bounds prove
orientation invariance and interval containment GU2 edge by edge.
The exact global positive-gradient span identity is consequently

    U_h(before)-U_h(after)=2 sum_success(A-B),         (GU5)
    U_h(x)=sum_(i+h<N)(x_i-x_(i+h))_+.

This follows per GU4 and remains exact when selected arcs are reused
by several serialized swaps. It is a span bill; GU1 separately retains
the ordinary count bill.

At a BFS metric depth block every even-h offset was genuinely completed
before the block. Thus GU1/GU2 apply at every odd-h midpoint color in
that whole block, with one common X_h decreasing throughout. At the
next depth h/2, new physical edges enter and may import original key
order from the preceding block. That entry stock and its later-band
reuse are still real unpaid quantities.

In a two-row bank the outer neighbors are fixed in the same role, so
GU4's C,D are frozen original depth-entry labels, yielding AU7--AU9.
On the full array these endpoints CAN move through opposite-role
successes, and the pair-injection AU9 is not asserted. GU1 retains the
actual moving endpoints through each micro uncrossing instead.

Fresh direct full-array check used 10,900 actual midpoint passes and
14,371 ordinary successes on N8,...,128. Entries came from the complete
earlier full-support BFS bands, including q anchors. Random permutations
of each actual batch's success order checked GU3 at EVERY micro cut,
then checked GU1 and every GU2 edge containment/sign identity. A separate
21,400-pass check verified GU5. All passed terminal0. The proof above
uses original checkpoint inequalities and actual disjoint endpoints;
these finite checks do not infer a global complexity estimate.

## Weighted crossing corrections are real transfers, not free monotonicity

At one GU4 uncrossing name the selected physical positive h-edges e,f,
whose numerical arcs are (C,A),(B,D), C<B<A<D. For a third positive
arc z=(E,F), not sharing A or B, put

    d_e=1[z interlaces(C,A)]-1[z interlaces(C,B)],
    d_f=1[z interlaces(B,D)]-1[z interlaces(A,D)].

The only possible integer pairs are

    (0,0), (1,1), (1,0), (0,1), (1,-1), (-1,1).     (GU6)

The asymmetric single-loss cases occur only at a shared C or D endpoint.
The opposite-sign cases are literal crossing-token transfers between
the physical slots(e,z) and(f,z); the positive cases are deletions.
No crossing token is created in the unweighted count. Thus GU1 has a
concrete positive transport realization inside each depth block.

For arbitrary physical slot weights w the third-arc contribution is
w(e,z)d_e+w(f,z)d_f. Opposite-sign cases retain the true coefficient
difference and can have either sign. Physical distance between arc
starts can increase OR decrease in actual GU transfers. Therefore
neither arbitrary signed weights nor a future-support discount inherits
GU1 for free; their actual transfer variation must be kept. The
refinement h->h/2 introduces two original physical middle keys per
crossing pair and can create child positive crossings even when both
parent comparisons are ordered. This is the outstanding common
cross-depth production problem, not an implicit completed ledger.

The cofinite entry hypothesis is a convenient sufficient package.
The proof actually uses only a genuine matching g-pass together with
the held entry distances g-h,g+h,2g-h,2g+h. Holding2g and3g is one
sufficient way to obtain the matching. Thus a sparse word could use
GU if those stencil orders were ACTUALLY acquired or already follow
from its true retained positive closure. GU does not buy them, and
adding independent kernels for each stencil may restore the old
pass-count factor. This narrower logical scope may help a coherent
shared support construction without misusing dense cofinite entry.

## Whole-depth fixed physical paths and frozen internal original keys

At a BFS depth checkpoint consider the directed graph of ALL positive
physical h-edges u->u+h. It is a disjoint union of decreasing physical
paths (one-dimensional h-residue chains with missing edges). GU2 keeps
this ENTIRE graph exactly fixed during the whole depth block.

GU3 says every actual source endpoint has only its outgoing positive
h-edge and every actual sink endpoint only its incoming positive edge.
Thus a physical vertex with both positive incoming and outgoing h-edges
can NEVER participate in any success throughout that block. Its actual
original numeric key remains frozen. An isolated vertex also cannot
participate, since every actual swap endpoint has its positive edge.

Only the two endpoints of each nontrivial positive h-path can move.
The left endpoint decreases, and the right endpoint increases. For
paths of length at least two edges, ALL internal original keys are
frozen; the moving extremes remain outside their respective first/last
frozen internal values. A one-edge component has two moving extremes
whose interval remains nested and strictly nonempty. No component
merges, splits, loses an edge, or acquires a new edge in the block.

Every GU4 event exchanges the upper endpoint key of one such component
with the lower endpoint key of another. They must be different physical
components: if they belonged to the same decreasing h-path, the path
would give a physical inversion at their distance g>=q; its internal
path vertices would include the GU3 ordered neighboring values that
contradict the required source/sink degree-one pattern when g>h.
More directly, a decreasing path from i to j with j-i=g>h would make
i+h an internal vertex whose value exceeds B=x_j, contradicting GU3.

This gives a literal fixed-component bank on the ORIGINAL full array,
with frozen interior original labels. It does not replace it by an
arbitrary rank-population model or pay its depth-to-depth changes.
At h/2 the physical path partition can genuinely change and expose
new moving endpoints; those admissions remain the common unpaid stock.

## One numerical arc per whole component also pays every success

For each fixed nontrivial positive h-path use only its two endpoint keys,
forming one component interval(lower,right-key; upper,left-key). Retain
all its frozen internal keys as actual constraints. Let Y_h count strict
interlacings of these COMPONENT intervals, one arc per physical path.
Then the stronger whole-block payer is

    Y_h(before)-Y_h(after)>=W_g                     (GU8)

at every midpoint pass in this block. Indeed the two successful endpoint
keys A>B belong to different components. If C* is the first component's
lower endpoint and D* the second's upper endpoint, the fixed decreasing
path gives C*<=C<B<A<D<=D*. Thus these two component intervals undergo

    (C*,A),(B,D*) -> (C*,B),(A,D*), C*<B<A<D*.

All other component endpoint intervals retain their original endpoint
keys in this serialized swap. The same strict-crossing calculation
proves a drop of at least one. Each component has two different physical
endpoints, different components have disjoint sites, and ordinary keys
are distinct, so there are no shared-endpoint technical cases in this
compressed stock. Frozen interior numeric keys stay strictly between
the appropriate component extremes by GU3. Summation gives GU8 on the
ONE original-array component system.

This removes internal decreasing-path arc multiplicity from X_h. Its
static upper is still quadratic in the number of components; a positive
per-depth cap is not automatically a sub-Pratt wholeword price. The
remaining problem is the shared admission of endpoint intervals under
the actual physical h->h/2 component refinement and later q-band changes.
