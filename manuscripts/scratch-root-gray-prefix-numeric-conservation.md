# Gray prefix orders must retain the same numerical populations

2026-10-18, live research boundary and exact common-history facts. This is
not a new asymptotic upper, and is not a stopping result. No frozen
registration or verifier is changed.

In a complete fixed-role crossbar, source values only decrease and sink
values only increase. At every actual time cut t, orient every past gate
from its source to its sink and every future successful gate in the
opposite direction. This entire directed graph is acyclic: the CURRENT
numerical ranks strictly increase on each oriented edge. Past gates need
not have succeeded. Future success implies inversion already at time t.

This is necessary, not sufficient for a proposed full transcript. The
same numerical multiset must actually be transported through all cuts;
one cannot choose an independent topological ordering at each cut.

Fresh pure exploration in scratch_root_gray_prefix_acyclic_probe.py finds
for m=4: 1712 actual success patterns and3312 patterns satisfying every
prefix DAG test, both with maximum9. Thus even the complete family of
these DAG tests does not characterize the true numerical process.

There is an explicit recursively defined relaxation with3^J edges on
ambient m=2^J: retain the two child blocks completed by the earlier XOR
half and one of the two blocks of the later XOR half, recursively in
each retained block. It passes every prefix DAG test for m=8,16,32,
with27,81,243 edges respectively. These finite tests are not asserted
as an all-size proof. The m=8 case has27 relaxed edges whereas the
previous exact ordinary-input calculation excludes27 actual successes.
The missing constraint is actual numerical conservation, not a missing
edge in the prefix DAG. We do not infer a Gray lower or upper from this.

## Actual completion has a conserved median partition

Completing one whole bipartite component preserves its exact numerical
multiset and puts its smallest half on sources, largest half on sinks.
Its pivot interval [max source,min sink] is therefore an actual median
gap of that same multiset. While only future cross-role gates run,
max source can only decrease and min sink can only increase: the pivot
interval expands. External interactions exchange real keys, so a later
component has its inherited, rather than independently chosen, multiset.

After the two earlier parity child components are completed, at most
ONE numerical off-diagonal orientation can still contain inversions.
Indeed, if both orientations had inversions, with child extrema l_i=
max L_i and r_i=min R_i, we would have

    l_0 > r_1 > l_1 > r_0 > l_0,

contradicting child separation l_i<r_i. The active orientation may change
with the inherited child populations, but is not a fresh arbitrary pair
of child inputs. This does NOT imply one swap per physical vertex: a
site can carry successive different keys. The previously withdrawn
constant-fee claim remains withdrawn.

The live positive target is a joint interleaving / pivot-transport price
for those inherited populations across the full recursion. Independent
three-child maxima, per-key logarithmic fees (excluded by the sparse
unit block), low active-graph arboricity (also excluded), and independent
prefix topological orders all discard essential shared information.
