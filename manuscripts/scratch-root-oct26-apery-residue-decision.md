# One exact decision per residue for paid matching compression

2026-10-26. Solo constructive research. This is an exact optimization
reduction for arithmetic pass budgets, not a new actual worst-moves order.
No registered file or frozen verification is changed. Not Lean verified.

Let S be a cofinite numerical semigroup genuinely held by the current
ordinary Shellsort state. Fix q in S and let w_r be its Apéry minimum in
residue r modulo q, with w_0=0. Every nonnegative integer g of residue r
belongs to S exactly when g>=w_r. The input can be any length and any
ordinary permutation satisfying these retained orders; acquiring the
entry S is a separate, still-paid prefix.

A missing g is a fundamental gap exactly when2g,3g belong to S. Such a
complete g-pass is a true disjoint inversion matching on every input in
this image class. The current actual state is never replaced by a new
maximizer, and all old orders persist after the pass.

## Exact candidate and update

For residue1<=r<q put

 k_r=max(0,ceil((w_(2r modq)-2r)/(2q)),
           ceil((w_(3r modq)-3r)/(3q))),
 g_r=r+q k_r.                                          AR1

There is a fundamental gap in residue r iff g_r<w_r; in that case g_r
is its least one. Every other candidate there is g_r+jq<w_r.
This follows by solving the two parent inequalities, with integer
ceilings and no assumption of coprimality of r,q. Residue0 has no holes.

Prior-art clarification (2026-10-26): the Apéry characterization of
fundamental gaps is already Lemma 1 of Elizeche--Tripathi (2021),
https://cs.uwaterloo.ca/journals/JIS/VOL24/Tripathi/trip47.pdf.
AR1 is its least-residue form; no novelty is claimed for that test.

After acquiring any fundamental gap g of residue r, the exact semigroup
is S'=S union(g+S), since every even multiple of g is already in S. Thus

    w'_s=min(w_s, g+w_(s-r modq)).                     AR2

No further closure loop is needed in this special fundamental branch.
Its conductor is max_s w'_s-q+1, and its genus is
(sum_s w'_s-q(q-1)/2)/q. These are exact joint semigroup quantities.

## Why retaining just the least residue candidate is globally valid

For h=g_r+jq, q already belongs to S, so

    S+<h> subset S+<g_r>.                             AR3

Consider ANY finite word of genuine fundamental acquisitions, aimed at
an upward-closed property of the retained semigroup, such as containing
all integers>=c. Replace its first acquisition h by g_r. At each later
old request b, if b is now held skip it. Otherwise its two old parents
are still held in the enlarged semigroup, so b is still a fundamental
candidate. Replace it by the current least candidate in its residue.
Induction preserves inclusion of the old retained semigroup at every
original request boundary and uses no more actual passes.

Therefore the MINIMUM NUMBER of fundamental passes needed to reach any
such postcondition is attained by a path using only the at-most-q-1
AR1 candidates at each current state. This is an exact whole-path
search-domain reduction, not just a greedy preference or local heuristic.
For noncofinite entry one must separately represent infinite Apéry entries;
the present implementation intentionally treats the finite case only.

This dominance is ARITHMETIC and not pointwise move dominance. A smaller
substitute gap can have more actual swaps, and N-g scans can increase.
The resulting word nevertheless has the valid worst-MOVE certificate
N times its pass count /2, and actual comparisons at most3N times its
pass count /2. Thus a genuinely smaller asymptotic pass count would yield
a paid uniform compression theorem. No such pass count is proved here.

## Current executed construction and its limits

scratch_root_oct26_apery_compression.py starts at S=<q,q+1>, where
w_r=r(q+1). It enumerates the AR1 candidates, updates by AR2, and chooses
the next word step by conductor, genus, or their product. These are
HEURISTIC selectors. The legality, postcondition and returned costs
from pass count are exact; absence of a better word is never asserted.

Independent fresh checking enumerated all fundamental integers below
the conductor and independently recomputed Apéry minima by Dijkstra
after459 acquisitions atq2..44. Both AR1 and AR2 agreed. No old verifier
or frozen output was used.

For target conductor<=ceil(q^1.3), genus-first greedy atq=2^k,
k4..12, used6,10,16,22,28,36,41,52,56 passes. For the same targets,
conductor-first used7,12,23,34,41,53,80,91,89. These are completed finite
constructive results, not evidence sufficient to state o(log^2q).
The all-N bootstrap still needs a UNIFORM proof of such a growing saving,
or a better actual same-input move bound for a longer word. This lemma
does not satisfy the user's stopping criterion; research continues.
