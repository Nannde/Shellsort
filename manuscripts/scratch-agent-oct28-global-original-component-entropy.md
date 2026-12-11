# Original-key interaction components give an outside-free fine entropy witness

2026-10-28. A further positive simplification of LS/OD for a FIXED
original packet. Use the connected components of the actual historical
I/I interaction graph as supports. They form a genuine partition of
the original packet at every checkpoint; there are no copied overlapping
supports within this analytical witness. Internal redundant interactions
are retained as an explicit separate actual fee.

This does not prove the desired small redundant fee for a concrete word.
It records a simpler exact target than arbitrary support-overlap mass.

## OC1. The actual historical original-key graph

Fix I of k original named keys. Starting from the empty graph on I,
after each actual complete pass adjoin exactly its entry inversion edges
whose two named keys are in I. These are the real successful insertion
exchanges between those keys. All outside exchanges remain in the
physical history but do not create artificial edges in this graph.

Let C(v) be v's current graph component. Give it the support C(v).
These supports are either equal or disjoint, each contains its own
original label, and they form a partition. A complete pass merges some
old components according to its actual I/I edges; after the pass they
are the true graph components of the entire accumulated history.

The potential is

    Psi=sum_(v in I)log_2|C(v)|,       0<=Psi<=klog_2k.

This is a proof witness only: the algorithm still performs its literal
complete insertion passes, with every key's real movement retained.

## OC2. Different old components are an entropy-paid actual resource

In one selected actual pass with maximum I/I degree U>0, call a real
I/I edge NEW if its endpoints lie in different historical components at
pass entry, and OLD otherwise. Contract the old components conceptually,
but keep all actual vertices and edges for the degree bound.

For each connected union of old components formed during this pass,
let their sizes be s_1,...,s_r and S=sum s_i. Every NEW edge has endpoints
in different old components. Its number is at most

    U(S-max_i s_i).

The true potential increase on this union is

    sum_i s_i log_2(S/s_i)=S H(s_i/S)
                            >=2(S-max_i s_i).

Therefore, summing real unions,

    E_NEW <=(U/2) DeltaPsi.                           (OC1)

This is the existing FP/MP entropy mechanism applied to DISJOINT
historical components rather than current physical colours. It needs
no retained Bg-order, no strict valuation chronology and no copying
of ancestry through outside carriers. Its only input is the ACTUAL
graph's degree and its actual cross-component edges.

## OC3. Whole-history theorem with exact redundant-edge debt

For arbitrary selected actual passes with degree caps U_t,

    sum_selected E_NEW(t)/U_t <=(k/2)log_2k.           (OC2)

Since E_II=E_NEW+E_OLD, the entire packet fine fee satisfies

    sum_selected E_II(t)/U_t
       <=(k/2)log_2k+sum_selected E_OLD(t)/U_t.        (OC3)

The explicit debt is now the actual internal edges inside already
connected original-key components, rather than copied-origin overlap.
No actual exchange is omitted: every one is on one side of this exact
NEW/OLD split. Unselected actual passes can merge components as well;
keeping those true merges only increases Psi, so the displayed selected
charge remains valid with one whole-history cap. A fixed packet's
historical graph is not reset at a row boundary.

The formula is meaningful only if the OLD edges can be paid using the
specific word's geometry. Dense BF reactivation can create many such
edges, so no universal small OLD debt is asserted. Nor does connectedness
mean that every key pair already exchanged: an OLD edge may be the first
direct comparison between those two keys, after a path through others.

## OC4. Relation to sparse rotation and the remaining positive gate

For the rotated physical-cooling construction, each actual row has
the root RP/MP degree cap U=O(BR). OC2 shows that every new original
interaction component only buys its entropy once across the ENTIRE word.
To improve the full fee one needs a joint bound on E_OLD, or a finer
decomposition of large historical components into phases that prices
their reactivation by a real released stock. Original numeric rank
span/coarse transport, fixed-centre GS banks, or the coefficient-fold
output refunds are possible resources, but OC3 does not price them.

This is not a new arbitrary-word rate. Its useful positive feature is a
partition-valued witness with zero analytical origin overlap, so imported
origin copies and restriction amplification have been replaced by an
explicit set of actual redundant interaction edges.

## OC5. Fresh exact actual-graph verification

The new standalone `scratch-agent-oct28-global-original-component-entropy.py`
constructs every actual entry inversion graph, executes complete insertion,
and maintains each fixed original packet's real historical I/I graph.
Its local entropy claim is checked by the exact integer inequality
2^(2E_new) product(old_component_size)^U <= product(new_component_size)^U.
Selected and unselected actual passes both merge the historical graph,
and the single global k log k cap is verified without a reset.

Fresh audit: 952 ordinary histories, 10,000 actual complete passes,
13,185 moves, 57,601 key comparisons and 47,187 scans; 8,070 fixed
original packet histories, 84,990 packet-pass checks, 24,498 NEW and
4,128 OLD actual internal edges. All exact NEW/OLD historical-component
checks passed with exit0. This validates the theorem and its split;
it does not bound the remaining OLD edge debt at the main target rate.
