# Exact global merge-grid interface: independent proof audit and diagnostics

2026-10-10. Main text is unchanged. The proposed global prefix-count grid
is exact. Its polynomial claim must remain parameterized by fixed h.

## State semantics

Let current physical token word pi and closed history poset P be arbitrary,
subject to P forcing every physical modulo-2h chain increasing. For each
physical h-chain C, write the alternating token lists

`A_0,B_0,A_1,B_1,...`,

of lengths a,b, with a=b or a=b+1. These lists consist of **token names in
the current physical word**, not original position labels; temporal routing
does not invalidate the construction.

A state is a vector of prefix counts `(i_C,j_C)_C`, with selected set I
consisting of the first i_C A tokens and j_C B tokens in every chain. Retain
the state if and only if I is a P-ideal. Edges increment one prefix count
by one and retain only legal endpoints. Source is the zero vector, sink
the full vector. Every edge raises total cardinality by one.

**Exactness lemma.** Source-to-sink paths are in bijection with the total
extensions of P.

To prove necessity, read any extension increasingly: since P already
orders each A and B list, its successive ideals intersect each list in a
prefix. Their counts give a legal grid path. Conversely every grid path
adds one token at a time, with every initial selected set a P-ideal, hence
the read-out order extends P. The sequence uniquely determines both the
path and the extension. Every legal state can appear on some path by
ordering its ideal then its complement, so no extra unreachable-state
assumption is required.

History cycles need no separate cuts: one global extension supplies all
local merged orders simultaneously. If a set of local orders conflicts
with history or with each other, it cannot be the restriction of any path.

## Edge and threshold costs

At `(i,j)` of one chain, selecting A_i has reward

`g_A(i,j)=max(0,min(b,i)-j)`,

and selecting B_j has reward

`g_B(i,j)=max(0,min(a,j+1)-i)`.

The first counts physically earlier, not yet selected B tokens; the
second counts physically earlier, not yet selected A tokens. Each inverted
pair of that chain is charged exactly when its low endpoint enters the
global rank order. Same-list pairs never invert because their order is
already known. Thus the sum of edge rewards is exactly next-pass insertion
moves. The min terms handle the unequal a=b+1 boundary.

After t selected tokens, the postpass low physical positions in C are
precisely its first `k_C=i_C+j_C` positions. Let `a_{t,C}` count C positions
inside the global physical initial segment `[0,t)`. The vertex Hamming
charge is

`H_t=sum_C |k_C-a_{t,C}|`.

This is exact because both low sets are prefixes of each same physical
chain. Summing H_t over t=1,...,D-1 equals the postpass footrule. At the
source t=0 and sink t=D, H_t is zero. Therefore give an edge from state u
to state v the cost `g_e+2H_{|v|}`. The complete path cost is exactly

`next-pass moves + 2 postpass footrule`.

No terminal cost should be charged before choosing that threshold's new
token. Including the zero sink charge is harmless; repeating the same
threshold at intermediate substeps would not be.

## LP/DP and complexity boundary

The global graph is an explicitly constructed finite DAG. A unit s-t flow
polytope is integral (or decompose any feasible flow into paths directly),
so the maximum linear cost equals the longest path, with no fractional
threshold-law gap. Bellman values B(v), B(sink)=0, satisfy

`B(u)>=cost(u,v)+B(v)`

for every edge. They give a finite integer-coefficient dual certificate,
and the longest-path recurrence attains equality. This is an exact
**structured** oracle, not an assertion of uniform polynomial complexity.

The full grid has at most

`V=product_C (a_C+1)(b_C+1)<=O((D/h+1)^(2h))`

vertices and at most 2hV edges. Legal-state and predecessor checks add only
polynomial work in D per vertex/edge, using explicit subsets or bit masks.
Thus fixed h gives a polynomial algorithm even for arbitrarily long lists;
the exponent depends on h. When h grows, the product can be exponential;
for example two tokens per h-chain produce factors 4^h. No growing-h
polynomial claim follows.

Empty B lists and singleton chains contribute a factor 1 in their empty
coordinate and cause no invalid selection edge. Assume legal h<D; h>=D
can be handled separately as a no-op. P must force all A/B list orders;
without that assumption not every extension corresponds to list-prefix
states and the purported upper could be invalid.

## Independent exact diagnostics

`verify_agent_global_merge_grid_61.py` builds the real adaptive insertion
history, uses bitmask predecessor tests in an independent grid recurrence,
and separately enumerates every history extension to perform the actual
next pass and compute reward plus twice post-footrule.

| D | real completed prefix | next h | exact objective | legal grid vertices | edges | raw product | assignments |
|---:|---|---:|---:|---:|---:|---:|---:|
| 4 | (3) | 2 | 8 | 12 | 20 | 16 | 12 |
| 5 | (4) | 2 | 14 | 24 | 52 | 24 | 60 |
| 10 | (8,7,6) | 3 | 51 | 196 | 652 | 324 | 106,290 |

Every grid value agrees with the separately enumerated actual objective.
The D10 value closes the supplied relaxed feasible value 52 without an
optimizer, because it enforces one global rank path rather than unrelated
per-threshold laws. The script also checks all distinct routed actual
histories for D4 prefix(3), D5 prefix(4), and D5 prefix(4,3): 12 states,
including nonidentity token words. All passed.

These finite results validate indexing and implementation. Exactness at
all sizes is the bijection and cost proof above. No near-linear anchor,
small growing-h approximation gap, or complete optimal-complexity theorem
is established by this interface.
