# A viable inverse component has a sharp, same-pass rank-excess bill

2026-10-18. Unregistered positive continuation of the exact numerical
inverse-component representation. This local bill is NOT a new global
Shellsort bound: the activated excess still needs its signed wholeword
refund/occupation estimate. No frozen artifact is changed.

Let Y be one distinct-key ordinary output of a genuine matching g-pass,
and retain ALL old gap orders on the inverse source. Use the exact
undirected equality components and component conflicts from
scratch-route-actual-positive-numeric-components.md. Call a component
viable if selecting its bits alone is a legal actual inverse.

For a viable component C of m bits define

    B_i=rank(Y_i), A_i=rank(Y_(i+g)), delta_i=A_i-B_i,
    H_1(C)=sum_(i in C)(delta_i-1).

Ranks here are the SAME ordinary numerical ranks. Each interval has
delta_i>=1 because Y is g-sorted. Then

    H_1(C)>=2m-2,       m<=1+H_1(C)/2.                (CE1)

In particular every rank-span-one inverse swap is a singleton equality
component. Nontrivial forced clusters cannot have arbitrarily many
moves while carrying zero SAME-PASS rank excess.

## Proof by the actual connected rank intervals

An equality edge joining bits i and j=i+R comes from

    Y_(i+g)>=Y_j,

with R genuinely old. Both selected bits are actual disjoint matching
pairs. Hence R=g cannot occur inside a viable component: the two bits
would share a physical endpoint and conflict. Distinct keys therefore
make the displayed comparison strict. Old R-order of the same output,
at both source and sink coordinates, supplies

    B_i < B_j < A_i < A_j.                            (CE2)

Thus the rank intervals [B_i,A_i] overlap in a positive INTEGER length
along every equality edge. They form a connected union because C is
an equality component. Also all2m endpoint ranks are distinct: a
viable component's inverse pairs are physically disjoint and Y has
distinct keys. Consequently their union is an interval of integer
length at least2m-1.

Order the m intervals by a connected spanning-tree traversal. Each
new interval intersects the preceding union in length at least1, by
its parent edge CE2. Therefore

    sum delta_i >= length(union intervals)+(m-1)
                 >= (2m-1)+(m-1)=3m-2.

Subtracting m proves CE1. This uses the COMPLETE numerical component,
not a component selected independently at different rank cuts.
For the separate span-one assertion, CE2 requires another endpoint
strictly between B_i and A_i on every incident equality edge. No
integer rank lies strictly between consecutive ranks. Such a bit has
no incident equality edge and is therefore a singleton.

For any actual selected independent collection of components, let K
be its number of components and H_(g,1)(X) the rank-excess sum of its
actual successful comparisons. Summing CE1 on precisely those selected
components gives the same-input estimate

    W_g(X)<=K+H_(g,1)(X)/2.                          (CE3)

No old-anchor multiplicity occurs. K is a real residual activation
count, not yet bounded across the word. H_(g,1) is the SAME actual
activated excess in the earlier signed-refund identities; it must not
be replaced by an allegedly small output defect or discarded by sign.

## A stronger degree bound and exact cycle/unused-rank refund

Retain the simple undirected equality graph inside every selected
component, including ALL distinct equality edges from the old orders.
For each selected bit i,

    deg(i)<=delta_i-1.                               (CE4)

Indeed a forward neighbor j contributes its unique rank B_j strictly
inside (B_i,A_i), while a backward neighbor j contributes A_j there.
All these contributed endpoints are different, because all selected
swaps form one physical matching. There are exactly delta_i-1 integer
rank slots inside that interval. This proves CE4 without a worst-case
rank or a different input at each edge.

Write E for the number of these equality edges and beta=E-W+K for
their total cycle rank. Then H_1>=2E, beta>=0, and Euler's identity
gives the exact SAME-PASS decomposition

    W=K+H_1/2-[beta+(H_1-2E)/2].                    (CE5)

The bracket is nonnegative and keeps TWO genuine refunds: cycles in
the actual equality graph, and unused interior-rank slots. In a
connected component replace K by1. A span-two bit has degree at most1;
a span-three bit has degree at most2. These restrictions concern
actual selected components, not the unrestricted conflict graph.

CE5 offers a concrete place for a shared rank/residue budget: one
must control component activations together with these cycle and
rank-slot refunds over the SAME wholeword. It supplies no small bound
on their accumulated gross terms by itself. Discarding the bracket
and then declaring the accumulated H_1 affordable would repeat the
unproved occupation step.

## Sharp calibration and the remaining record problem

The R2,g3 bulk family of actual_fee_research has one component of
m=(N-2)/2 bits. Its2m endpoint ranks are exactly1,...,N-2;
direct summation gives H_1(C)=2m-2. Thus CE1 is attained for every even
N>=8. Its output has just two unit predecessor defects, but its large
forced component is paid by genuine rank excess of the EARLIER pass,
not by those two defects. The zero-defect lock and CE1 have compatible
scope.

For weighted recording, C contributes2^m success decorations when
activated. Its connected rank interval has at least2m distinct endpoint
slots, so there is actual combinatorial capacity that a forest/heap
encoding might use. This observation alone constructs no injective
wholeword code. In particular components at different passes can reuse
the same ranks, and the signed excess refund has not been bounded.

The new pure checker scratch_root_inverse_component_rank_excess.py
builds equality components from the exact clauses, tests viability,
and independently checks distinct endpoints, connected strict rank
overlaps, CE1, every CE4 degree inequality and CE5. It covered10,911 ordinary output/g/old-set instances,
9,979 viable components including51 nontrivial ones, and47 all-parameter
bulk instances N8..100 attaining equality. The proof above is all-N;
the checks validate its finite representation only. No registration or
old standalone verifier was run.
