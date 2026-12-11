# The complete ordinary matching inverse fiber is an explicit 2-CNF model

2026-10-17. Unregistered continuation of the actual inverse-lock route.
This is an exact encoding, not an asymptotic Shellsort bound. The
cross-pass weighted pressure remains to be controlled.

Fix one finite output Y of distinct keys, already holding g and each
entry anchor R in a set A. A genuine matching g-pass preimage can only
reverse disjoint adjacent g-chain pairs. Use b_i for reversing (i,i+g),
where 0<=i<N-g. Nonexistent bits are fixed zero. The numerical preimage
is exactly

    X_i = Y_(i+g) if b_i,
          Y_(i-g) if b_(i-g),
          Y_i otherwise.

The disjointness constraints are not b_i or not b_(i-g). For each held
anchor R and each j=i+R<N, impose the following additional clauses only
when their indicated adverse bits exist:

* If Y_(i+g)>Y_j, impose b_i => b_j.
* If Y_i>Y_(j-g), impose b_(j-g) => b_(i-g).
* If Y_(i+g)>Y_(j-g), impose not b_i or not b_(j-g).

An implication to a nonexistent bit means its antecedent is forbidden.
When both sides name the SAME bit, retain the resulting tautology or
unit clause literally; do not discard it by assuming i+R-g differs i.

These clauses are NECESSARY and SUFFICIENT for the reconstructed X to
hold all entry anchors. To check one edge i<j, classify each endpoint
as down, stationary, or up relative to Y. Both stationary, up/up, and
down/down preserve the edge by Y's R-order at the corresponding shifted
indices. A down left endpoint or an up right endpoint only helps. The
remaining cases are up/stationary, stationary/down, and up/down, exactly
the three clauses. The first implication also holds in the up/down
case because a down right endpoint is at most Y_j; similarly for the
second. Thus the clauses neither miss nor add an actual constraint.

Every disjoint adjacent reversal of a sorted g-chain automatically
holds 2g and 3g: two or more chain steps cannot reverse their values
under disjoint adjacent transpositions. Its forward complete ordinary
g-insertion pass therefore returns exactly Y and makes sum b_i moves.
Hence the clauses describe the ENTIRE actual matching inverse fiber,
including all prior retained orders, without threshold or period
relaxation. Conversely actual inputs holding 2g and 3g have precisely
this disjoint-adjacent form, by the earlier actual matching theorem.

For a fixed output Y the exact decorated inverse partition is

    Z_g(Y;A)=sum_(b satisfies these clauses) 2^(sum b_i).

The factor 2 pays the extra success decoration; merely recording
'reversed or not' does not pay it. The inverse lock is the special case
when a held predecessor order forces b_i=>b_(i+R) everywhere, and finite
right boundary unit propagation leaves only the all-zero assignment.
For several anchors one obtains a directed closed-set model with hard
exclusions, not arbitrary independent swap bits. A whole-word bound
requires coupling these models through their SAME reconstructed
outputs; multiplying independently worst per-pass partitions is not
permitted and would retain the unwanted number-of-passes factor.

The new pure validator scratch_root_inverse_matching_2cnf.py independently
reconstructs every matching tiling and compares actual retained orders
with the clauses. It checked all output permutations through N=7 and
1,200 random longer sorted-g outputs through N=22, 6,632 output/g
instances and 310,670 tilings in total. Every legal reconstruction also
held 2g,3g and replayed to its exact output. No frozen verifier or audit
was rerun. These checks validate the formula's implementation; the
three endpoint cases above prove its all-N equivalence.
