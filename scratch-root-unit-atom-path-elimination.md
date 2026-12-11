# Exact elimination of unit-rank-span atoms in a real matching inverse

2026-10-18. Unregistered positive structural reduction. One ordinary
finite output and its complete retained prefix stay fixed. This is not
a wholeword complexity bound, and research must continue beyond it.

Let Y be a permutation of 0,...,N-1 holding an old additive semigroup S
and a genuinely new gap g not in S. Use the complete matching inverse
fiber of scratch-route-actual-positive-numeric-components.md. Thus b_i
reverses (i,i+g), equalities are contracted, and the remaining legal
component sets are exactly independent sets of the true conflict graph.
True old 2g,3g parents make this the complete insertion inverse fiber.

Write B_i=Y_i, A_i=Y_(i+g). Call i a unit atom if A_i=B_i+1.

## Unit atoms are viable singleton equality components

Any implication out of b_i caused by an old R compares A_i with Y_(i+R).
The retained R-order gives B_i<Y_(i+R). Therefore its only possible
trigger would be Y_(i+R)=A_i, forcing R=g by uniqueness of ranks.
This is excluded by g not in S. The translated implications into b_i
give the same argument after translation. Boundaries cannot add an
interior integer rank. Hence a unit atom has no equality neighbor and
is not forced to zero. Reversing just that pair preserves every old
order. These statements use the complete family of translated old
inequalities, rather than a chosen subset of them.

## All genuine order conflicts with a unit atom strictly enclose it

For two physically disjoint candidate pairs, the only possible old-order
violation from selecting both has a left-up endpoint A_i and a right-down
endpoint B_j. Its actual output old-order inequality is B_i<A_j, and
the violation is A_i>B_j. Thus their open numerical intervals overlap.
If i is a unit atom, all four ranks are distinct and integer, so this
forces

    B_j < B_i < A_i < A_j.                         (UA1)

There are no order conflicts between two disjoint unit atoms. The other
conflicts are the genuine matching exclusions: two pairs sharing a
physical endpoint cannot both be reversed. A unit atom and its adjacent
g-chain candidate can share that endpoint, but their rank intervals then
touch and have disjoint interiors; they are not instances of UA1.

This distinguishes numerical nesting conflicts from matching exclusions.
In particular it does not incorrectly declare every unit atom mutually
independent, and does not impose an interval graph model on nonunit
components. The unrestricted full conflict graph can still realize any
finite graph, as in the existing numeric-components note.

## The unit-induced conflict graph is a disjoint union of paths

Two unit candidates can conflict only by sharing a g-chain endpoint.
Along any output g-chain, this joins consecutive edges whose successive
key ranks differ by exactly one. Therefore the induced graph on all
unit atoms is precisely a collection of paths, one for each maximal run
of consecutive integer ranks along an output g-chain. A missing unit
candidate breaks a path. No cyclic component is possible in a finite
ordinary g-chain.

Every remaining nonunit equality component consists exclusively of
nonunit bits. Fix any independent set I of these nonunit components.
Delete the unit vertices adjacent to I, including the true matching
exclusions. The undeleted unit graph is again a union of paths; denote
their vertex counts by m_1(I),...,m_t(I). These are determined from ONE
output and ONE nonunit choice, not independently optimized runs.

For an indeterminate z, let

    F_0(z)=1,  F_1(z)=1+z,
    F_m(z)=F_(m-1)(z)+z F_(m-2)(z), m>=2.          (UA2)

This is the exact hard-core partition of a path with one z factor per
selected unit bit. The full actual inverse partition is consequently

    Z_Y(z) = sum_(independent nonunit I)
                z^(sum_(C in I)|C|) prod_j F_(m_j(I))(z). (UA3)

At the decorated value z=2,

    F_m(2)=(2^(m+2)-(-1)^m)/3,
    2^m <= F_m(2) <= (3/2) 2^m.                   (UA4)

The sharper upper factor 4/3 holds for even m (and all m>=2 with a
factor 11/8); 3/2 is a convenient uniform bound, attained at m=1.
At z=1 the corresponding ordinary fiber contribution is Fibonacci.
UA3 eliminates all unit atoms exactly, leaving only nonunit component
choices and an explicit one-dimensional correction. It charges the
decorated mass honestly; a single success/no-success bit is not used
to encode a long equality component.

## What this does and does not pay

UA1 identifies the precise interaction of the cheapest numerical events:
unit moves are singleton inverse choices, and any order-conflicting
nonunit alternative must actually enclose their adjacent numerical ranks.
UA3 is an exact contraction usable in a coherent wholeword inverse
record, without assuming independent worst intermediate outputs.

The number of unit candidate vertices can change after earlier passes.
No telescoping bound on their total over a whole two-bank or radix word
has been proved here. Multiplying UA3 maxima for different outputs would
discard the common-history constraint and is not licensed by this note.
The unresolved positive target remains a joint Gray/rank record paying
these unit-path factors and the nonunit component mass together.

Fresh pure validator `scratch_root_unit_atom_path_elimination.py` checked
1,776 ordinary output/old-anchor fibers, 1,527 unit candidate occurrences,
both z=1 and z=2 against complete literal disjoint inverse enumeration,
and the closed path formula for lengths 0 through 100. It also checked
singleton viability, absence of equality contacts, the strict nesting
of each nonmatching conflict, and the exact path-induced graph. It writes
no audit, registered artifact or old verifier output. The all-size claims
above rest on the endpoint proof and exact path recurrence.
