# Exact cyclic LOW quotient for whole-word move and signed local-energy graphs

2026-10-17. Unregistered structural result and computation reduction.
Comparison fields with an absolute-prefix phase are excluded.

For a normalized q-count state a define

    T(a)=normalize(a_(q-1)+1,a_0,...,a_(q-2)),

and rotate a marked edge residue r to r+1 modulo q. This is a graph
automorphism for every cofinite retained S containing q. It preserves every
actual whole-word move edge fee, and all signed checkpoint local-energy
fields in the general joint graph, with arbitrary positive physical frames.

Proof: to the finite binary smaller-key set B and marker position z, apply

    B -> {0} union {u+1:u in B},    z -> z+1.

These are real LOW padding and physical translation. For every complete
g-sort this operation commutes with sorting: the old g-chain with residue
g-1 becomes the new residue-0 chain, with the new LOW at its beginning;
all other chains are just translated. The marker's number of larger keys
before it in its g-chain is unchanged. At an arbitrary energy frame d,
its chain-row and its within-chain LOW rank both increment exactly when
the translated residue wraps modulo d. Their difference, hence local energy,
is unchanged. The same argument holds at every actual checkpoint of the
same word. Normalizing common q-rows does not change these fields either.
This proves full edge covariance without a frame LCM.

One has T^q=id and sum(Ta)=sum(a)+1 modulo q. Thus every vertex and every
marked-edge orbit has exactly q members. A unique representative has sum(a)
congruent to 0 modulo q. The module constructs all such representatives,
retains the q possible marked residues at each representative, and checks
covariance on EVERY original edge before exposing the quotient.

A feasible quotient potential lifts by making it constant on each orbit;
the module then checks every original all-edge inequality. Conversely any
original potential may be averaged over the finite automorphism group to
give an invariant one at the same price. Thus the maximum cycle mean and
all dual prices are unchanged. Any quotient cycle lifts to a path whose end
is a rotated start; repeat it at most q times to close the original path.
No source-input or word is selected separately at different vertices.

For S=<q,q+1> the chips

    z_0=2+a_(q-1)-a_0,
    z_r=1+a_(r-1)-a_r, r>0

are all nonnegative and sum to q+1. T rotates them. Every nonnegative
composition of q+1 into q slots corresponds to a unique normalized state.
Therefore the original vertex count is binom(2q,q-1), and the quotient has

    (1/q) binom(2q,q-1) = Catalan_q

vertices. This agrees with the standard rational Dyck/core combinatorics;
no existing combinatorial statistic is asserted to prove a Shellsort bound.

The old exact cycle-price routine asserts original rank cycles have length
divisible by q. Quotient cycles no longer have that rank-time phase. The new
wrapper passes an abstract q=1 copy to that routine, then lifts and checks
the resulting dual on the entire original graph. A resource cap remains
UNKNOWN, never a positive certificate or a disproof of the target price.

The new quotient preserves exact signed objectives, including negative
cycle prices. It does not imply a low price, a common low-cost batch order,
or any improved global asymptotic bound by itself. Its present use is to
make the conductor-compression search and directed chip-queue potential
construction more tractable while retaining literal original fees.
