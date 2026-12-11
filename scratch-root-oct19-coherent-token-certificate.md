# One original-token order certifies the whole proposed transcript

2026-10-19. An exact diagnostic for continued joint-history research.
The comparison-poset principle is standard; it is not claimed as a new
asymptotic theorem or a stopping result. It replaces no actual numerical
population by separately chosen intermediate inputs.

For any fixed finite comparator word and any proposed success mask,
start a distinct formal token at every physical input site. At each gate
(i,j), let a,b be its current tokens. A proposed success records b<a
and exchanges the tokens; a proposed failure records a<b and leaves
them. Accumulate ALL these constraints on the ORIGINAL tokens in one
directed graph, oriented from smaller to larger.

The mask is realizable by an ordinary distinct-rank input if and only if
this single graph is acyclic. Necessity follows from the original key
values. For sufficiency, assign ranks by any topological ordering. By
induction every comparison has precisely its recorded outcome, so the
actual token positions are exactly the ones used to construct the graph.
This is stronger than independently choosing a topological order at
each time cut; those independent choices need not transport the same
keys through their intervening exchanges.

The fresh pure scratch_root_oct19_coherent_mask.py returns either an
actual realizing input or a directed cycle with the corresponding gate
times. It writes no frozen output. A separate fresh exhaustive check
compared all2,16,65536 masks at m=1,2,4 with all actual ordinary input
patterns, respectively2,12,1712, and obtained exact agreement.

For the previously considered fixed-orientation three-child relaxed
Gray masks, even the m=4 mask of9 selected edges is not realizable
(other9-edge masks are realizable). At m=8 the27-edge relaxed mask has
a cycle on original tokens11,2,13. The strict constraints come from
successful gates (2,11) at time3, (4,11) at time19, and (0,11) at time24
(zero-based times). The same recursive selection at m=16,32 has
analogous three-token cycles. All-prefix physical DAG tests accept
these masks, so those tests lose the original-token conservation.

The continuing positive obligation is to convert real shared ordering
constraints or their transport into a small wholeword fee. A feasibility
oracle, a forbidden proposed pattern, or a finite mask maximum does not
prove such a fee. In particular no general O(m log m) mixed Gray bound
or improved all-N Shellsort order follows from this note.
