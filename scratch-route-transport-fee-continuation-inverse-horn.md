# Exact matching inverse fibers form a Horn implication grammar

2026-10-17. Unregistered positive structural theorem. It makes the
actual retained-order inverse fiber explicit and supplies real activation
clusters; it is not claimed as the final common fee budget.

Fix ONE ordinary finite output Y holding g and every old generator R in
S. A matching inverse of its complete g-pass selects disjoint adjacent
g-chain pairs(i,i+g). Let b_i denote selection,0<=i<N-g. Its preimage is

    X_i=Y_(i+g) if b_i,
        Y_(i-g) if b_(i-g),
        Y_i otherwise,

with missing variables false and pair conflicts b_i*b_(i+g)=0. If the
actual entry holds2g,3g, every complete g-sort preimage belongs to this
matching class; otherwise this theorem describes precisely that stated
subclass, not every long-chain preimage.

THEOREM. The additional requirement that X holds ALL old orders S is
exactly a conjunction of clauses of these three forms:

    b_u=0;    b_u=>b_v;    not(b_u and b_v).              (IH1)

No clause requiring three or more variables is needed. Thus legal inverse
sets are implication-closed and avoid actual pair conflicts. This retains
all old constraints together on one numeric output, rather than replacing
them by independent per-anchor maxima or uncorrelated binary masks.

For each actual old inequality X_i<X_j,j=i+R, its center values satisfy
Y_i<Y_j. There are at most four relevant inverse bits: left-up b_i,
left-down b_(i-g), right-up b_j, right-down b_(j-g). Local matching
excludes simultaneous up/down at the same endpoint. Add the following
clauses, with absent bits interpreted as false:

1. If Y_(i+g)>=Y_j, left-up forces right-up. If absent, left-up is zero.
2. If Y_(j-g)<=Y_i, right-down forces left-down. If absent,right-downzero.
3. For each pair of simultaneously altered endpoint states whose actual
   numeric values violate left<right, forbid those two inverse bits;
   if they are the same bit, force that bit zero.

These are necessary. For sufficiency, a violated old inequality cannot
leave both endpoints centered. If only the left endpoint moved down or
only the right moved up, the center inequality cannot fail. If only the
left moved up or only the right moved down, clauses1/2 would force the
other endpoint to move too. Once both are altered, clause3 excludes the
violation. This exhausts all actual endpoint states, proving exactness.
Every selected pair has Y_i<Y_(i+g), so sorting its inverted preimage
recovers Y exactly; the simultaneous selections are disjoint physical
comparators, not hypothetical microsteps that may violate old orders.

## Canonical real activation clusters

Build the directed implication graph on inverse variables. For any
root variable u, let Cl(u) be its reachable closure. If Cl(u) contains a
forced-zero bit or both endpoints of a conflict, NO valid inverse may
select u. Otherwise Cl(u) itself is a valid nonempty inverse and gives
an explicit actual preimage, after which literal complete insertion
replays to the SAME Y. Thus existence of a nontrivial matching inverse
is decidable by these real closure clusters, without enumerating2^P
inverse subsets or solving a relaxed independent-threshold problem.

A general maximum-weight compatible union of clusters is not asserted
cheap; pair conflicts remain. Nor is cluster size by itself a paid
potential. What is new and useful for the wholeword objective is that
an inverse fee cannot be independently switched on: it forces its
ENTIRE retained-order implication cluster. A later phase that unlocks
a previously forbidden fee must remove a real implication or conflict
whose numeric endpoint inequality changed on the same output. The
Euclidean fiber lock is the special case in which b_i=>b_(i+R) holds
around a full runner cycle or to a finite boundary.

The continuing goal is to use the real ternary/Gray trie to pay all
such unlocks jointly. Earlier hard-last-phase sources can have every
child activation cluster contradictory, making their paid prefix fiber
unique, while some later phase's inverse changes the required numeric
comparisons. A uniform budget needs either bounded sharing of those
changed comparisons or a rank-interval recording argument. The Horn
representation does not itself prove that bound and is not a stopping
point for the asymptotic problem.

## Independent checks

New `inverse-horn.py` generates true ordinary g-sorted outputs, chooses
only actually held old orders, and exhaustively compares every inverse
bitset with literal numeric preimage construction, all old inequalities,
and a complete ordinary insertion replay.700 output fibers/9776 inverse
bitsets throughN8 pass. It independently verifies that a nontrivial
inverse exists iff some implication closure avoids every real conflict.
No old verifier or registered artifact was imported or rerun. The proof
above supplies the all-parameter statement; tests validate its indexing.
