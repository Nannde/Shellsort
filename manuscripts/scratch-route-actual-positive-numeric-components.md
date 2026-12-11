# Complete numeric matching inverse fibers reduce to undirected components

2026-10-18. Positive finite all-size structural continuation. This
strengthens the exact inverse-Horn representation without claiming a
wholeword fee estimate. One numerical output and all old orders remain
fixed throughout.

Let Y be a finite distinct-key output holding g and every old retained
generator R in S. The inverse variables are b_i, 0<=i<N-g, selecting
disjoint adjacent g-pairs to swap in Y. Every resulting actual matching
inverse is tested against ALL old orders together.

The earlier inverse-Horn proof gives only forced zeros, implications,
and pair conflicts. In the FULL collection of old inequalities, every
nontrivial implication is actually BIDIRECTIONAL.

Suppose R>0, write j=i+R, and assume the actual output comparison

    Y_(i+g) >= Y_j.                                  (NC1)

Both comparison coordinates must exist, and inverse bits outside their
physical domain are fixed zero. If b_i=1,b_j=0, then

    X_i=Y_(i+g) >= Y_j >= X_j,

violating the old R-order whenever b_i is a valid selected variable.
If b_j=1,b_i=0, use the translated old R-order at i+g,j+g:

    X_(i+g) >= Y_(i+g) >= Y_j = X_(j+g).

This violates the translated old order. Selection of b_j guarantees
j+g<N; existence of the comparison in NC1 guarantees i+g>=0. Thus
the finite boundary is paid in either direction. It follows that

    b_i=b_(i+R) whenever NC1 holds.                  (NC2)

The right-down implications of the Horn proof are exactly these same
equalities after reindexing by g. There is no remaining one-way forcing.
This works for small and large old R alike. If R<g it is the previous
actual-mask boundary theorem; if R>g its condition is an output inversion
at the positive lag R-g. R=g may force a whole component to zero.

## Exact component and conflict representation

Form ONE undirected equality graph of NC2 over all old generators, with
one zero exterior vertex for absent bits. Contract its components. Those
meeting the zero exterior are inactive. Keep the genuine matching
conflicts and every old-order pair conflict from the exact Horn theorem.
A conflict inside one component also makes that component inactive.
The remaining conflicts are undirected edges between components.

Then the legal numeric matching inverses are EXACTLY the independent
sets of this component conflict graph: selecting C sets every bit in C
to1, and every unselected component to0. Necessity follows above and
from the old conflicts. Sufficiency follows from the earlier Horn
endpoint classification, since every implication has been retained as
its equivalent equality and every true pair conflict is preserved.

This is the COMPLETE numerical matching fiber, not merely subsets of
one already chosen actual matching. Extra retained generators can be
included together. If the old set includes2g and3g, this matching fiber
contains every actual complete g-insertion preimage with those parents.

Give each successful inverse swap one independent binary decoration.
The exact weighted fiber is now

    Z_Y(z)=sum_(independent component sets I)
                  product_(C in I) z^|C|,          (NC3)

with z=2 for the decorated success-bit partition and z=1 for ordinary
inverse cardinality. When no cross-component conflict remains, NC3 is
the exact product product_C(1+z^|C|). Conflicts and forced-zero components
can only decrease that product. Component mass |C| remains essential:
one small bit describing a long component does not pay all its moves.

The positive simplification is that inverse activation has a common
UNDIRECTED equality geometry followed by a hard-core exclusion graph;
general directed implication closure is unnecessary for this complete
old-order family. No bound on the total mass of components encountered
while reversing a whole Gray or ternary word follows yet. The next
obligation remains joint cross-layer component-mass payment.

## Why the real small-anchor structure must remain in a packing argument

The unrestricted component conflict graph need not be interval, permutation,
or perfect. There is an exact five-cycle already at

    N10, g5, Y=(0,1,...,9), S={6,9}.

All five inverse variables b0,...,b4 are singleton equality components.
Their genuine conflicts are precisely the source-index distances1 and4,
namely (0,1),(1,2),(2,3),(3,4),(0,4). This is an inducedC5. The true2g,
3g matching parents are vacuous at this ordinary finite size; no false
matching premise is used. A selected set of these actual inverse pairs
holds6,9 if and only if it is an independent set of thatC5.

More generally, ANY finite simple graph occurs as an induced subgraph of
a genuine numeric component conflict graph. Choose distinct source
coordinates a_i=2^i. Their positive differences are all distinct: the
power of2 dividing 2^j-2^i identifies i and the odd quotient identifies j.
Choose g>max_i a_i and N=g+max_i a_i+1. Take Y to be the identity, and set

    S={g+|a_i-a_j| : {i,j} is an edge of the chosen graph}.

Every old generator exceeds g, so the increasing identity creates no
equality edge NC1. All inverse components are singleton, and all chosen
g-pairs are disjoint because N<2g+1 and source indices are<g. Two source
variables u<v conflict exactly when g+(v-u) belongs to S. Indeed the only
old-order violation has a selected left-up endpoint at u and selected
right-down endpoint at v+g; their inverse values are u+g and v. The
inequality is reversed since v-u<g. Every other endpoint configuration
is ordered. Uniqueness of the selected positive differences therefore
gives exactly the chosen graph on the vertices a_i.

Thus an interval-packing simplification cannot follow from numeric
matching inverse structure ALONE. This does not concern the much more
restricted real binary/ternary retained child sets: their genuinely
held small anchors, conductor image, and actual Gray chronology can
still constrain the graph. A positive argument must use that structure
explicitly rather than assume a general perfect-graph theorem.

The fresh standalone `scratch-route-actual-positive-numeric-components-check.py`
enumerated12627 output/old-order fibers and56548 inverse bitsets through
N7. It compared the equality-component plus conflict representation with
literal construction of every disjoint inverse and every old numerical
inequality. All agreed. A separate literal check covered all32 bitsets of
the displayed C5 fiber. No old verifier or registered script was used;
the endpoint proof and graph construction above supply the all-size claims.
