# Exact path-matching history compression and a graph-width boundary

2026-10-10. Independent scratch; main text unchanged. These are compact
structured interfaces, not a general impossibility theorem or cheap-prefix
construction.

## Exact next-gap-1 oracle after a completed 2,3 prefix

Let `(pi,P)` be any actual completed-prefix state whose semigroup contains
2 and 3. Every current physical pair at distance at least 2 is forced in
increasing order. For adjacent positions i,i+1, partition the pairs into:

* mandatory reverse edges M when `pi_{i+1} -> pi_i` is forced by P;
* forbidden inversion edges F when `pi_i -> pi_{i+1}` is forced;
* optional edges when the two tokens are incomparable.

An actual global extension can have inversions only on adjacent physical
pairs. Two overlapping inverted adjacent pairs would force
`pi_{i+2}<pi_{i+1}<pi_i`, contradicting the forced distance-2 relation.
Therefore its inverted edges form a matching of the physical path.

Conversely any path matching containing all M and avoiding F gives an
extension: interchange those adjacent physical token pairs in the natural
physical order. Every nonadjacent relation remains forward, every mandatory
reverse pair is reversed, and no forced forward adjacent pair is reversed.
These exhaust every possible arc of P because history is consistent with
the completed 2,3 sorted image. Hence the resulting total order respects P.

Mandatory edges are themselves disjoint (otherwise P has a cycle). Deleting
their occupied vertices and every forbidden edge leaves a path forest of
optional edges. Thus

\[
 \boxed{K(\pi,P)=|M|+\nu(\text{remaining optional path forest}).}
 \tag{C1}
\]

This is exact for arbitrary extra comparison history, including known
physically inverted reborn pairs. It is computable in O(D) by path greedy
matching or a two-state path DP. On a component with s vertices, the added
matching count is floor(s/2). Compatible extensions differ from physical
identity by precisely the selected disjoint adjacent transpositions, so

`F*(pi,P)=2K(pi,P)`.

Executing final gap 1 costs exactly the chosen matching size and leaves
zero post-footrule. Hence the exact joint objective `next moves+2Fpost`
also equals (C1). The generic two-list/global-grid oracle reduces to a
linear closed form here.

## An exact remaining-rank-prefix Bellman value

For any legal already-selected P-ideal I, use current **physical indices**
to identify selected tokens. A crossing inversion is an adjacent pair
`i notin I, i+1 in I`. It is already committed by the fact every selected
token has lower rank than every unselected token, and its reward has already
been charged when i+1 was selected. Such crossing edges are disjoint and
in fact there is at most one, because all distance-2 relations are forced.

Let T be the unselected positions. Remove from T the unselected endpoints
occupied by crossing inversions. Among the remaining positions, include all
mandatory reverse edges with both endpoints in T, count them once, and
remove their endpoints. Maximum-match the residual optional path forest,
avoiding the original forbidden edges. The resulting value R(I) is the
exact maximum not-yet-charged inversion reward.

To see exactness, any extension has a physical matching as above, whose
crossing edges are determined by I and whose remaining edges must obey these
rules. Conversely every allowed remaining matching can be combined with
the selected-prefix order and the committed crossing edge: no endpoints
overlap and every forced relation is respected. Legal I rules out an
overlap between a crossing edge and a mandatory remaining edge.

Thus R(I) satisfies the exact Bellman inequalities

`R(I)>=g(I,v)+R(I union {v})`

for each legal next token v, with equality for some choice. Here g is 1
when v is the right endpoint of an adjacent pair whose left endpoint remains
unselected, and otherwise 0. Nonadjacent earlier unselected tokens cannot
occur for a legal selection because their forced relation would be violated.
This explicitly supplies a non-enumerative local/max-plus certificate for
this geometry, rather than merely listing all ideal-state potentials.

## What a small graph separator can and cannot certify

A small pathwidth of a history **cover graph** alone does not control the
number of ideals: an antichain has empty cover graph (width zero) and 2^D
ideals. At the other extreme, the transitive-closure graph of a total chain
is complete but has only D+1 ideals. A claim based on a generic “history
graph separator” must specify the graph being separated.

A safe sufficient graph condition is small treewidth or pathwidth w of
the **incomparability graph**. Every antichain is a clique in that graph,
so the poset width is at most w+1. Dilworth yields a chain partition into
c<=w+1 chains. Every ideal intersects each chain in a prefix, giving

\[
 \boxed{\#\text{ideals}\le\prod_{j=1}^c(N_j+1)
                   \le(D/c+1)^c.}
 \tag{C2}
\]

For fixed w this is a polynomial structured-oracle bound. The same implication
holds if the chosen uncertainty graph additionally includes known physical
inversions, since it still contains the incomparability graph. It does not
require pi to be an extension. No small-w guarantee is asserted for general
Shellsort history or from a spectral gap alone.

In particular the §116 spectral family has a minimal antichain of size m,
so its incomparability graph contains K_m and has treewidth at least m-1.
Its small spectral terminal bound cannot be reinterpreted as a small-separator
condition on that graph. This is a limitation of this specific compression
criterion, not of every possible max-plus or SDP compression.

## Independent actual-history checks and scope

An inline exact audit executed the real completed prefix `(3,2)` for all
input permutations of D=4,...,7. It retained each distinct actual `(pi,P)`
history and compared (C1) to separate full extension enumeration plus the
actual final gap-1 objective. There were 8,36,176,1008 histories respectively,
1,228 in total; every exact value agreed. The cases include nonidentity
physical token words and mandatory known-inverted pairs.

A second independent remaining-rank-cut DP checked the explicit R(I) formula
on every reachable legal ideal of those histories: 12,038 states. It
computed next-token rewards directly from physically earlier unselected
tokens, verified each reward is at most one, and compared the recurrence
against the mandatory/crossing/optional matching recipe. All passed.

The prefix `(3,2)` itself can cost Theta(D²), so its O(D) exact terminal
oracle gives no near-linear full sorting theorem. The graph-width and
pathmatching results demonstrate legitimate compact structures; global
terminal coupling, high-order subset transports, and costly-prefix
avoidance remain separate questions.
