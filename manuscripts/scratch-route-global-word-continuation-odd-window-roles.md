# A genuinely fixed-role graph for the complete static odd window

2026-10-17, unregistered positive phase reduction. This specializes the
old fixed-role argument to the new static odd-window word. It does not
claim a linear Gray fee or a global complexity improvement.

At a true recursive node let d=2e and R=bd+1. The completed even child
has conductor C in its own physical chain coordinate. Therefore the
actual array holds EVERY EVEN gap>=2C and, with retained oddR, EVERY ODD
gap>=2C+R. Put K=max(C,R), and let G be any
subset of the ODD integers in[K,K+d), each visited at most once. This
includes all noninert odd passes in the static-window construction.

For any two g,h inG, their sum is even and at least2C, hence genuinely
held. Consequently no two initial inverted G-edges can form a directed
two-edge path: such a path would imply an inversion at the held gapg+h.
The initial inverse G-graph therefore has fixed source and sink roles,
with unused vertices isolated. For each single color its edges are a
matching. These are actual ordinary comparisons, not a graph relaxation.

The same graph remains valid through all COMPLETE passes. Consider a
previously ordered candidate pair(l,u), of odd gaph, during a complete
matching pass of odd gapg. If only one endpoint changes in a way that
could create an inversion, the relevant old preimages have even gapg+h,
which is held. If both change adversely, the left value came from
k=l-g and the right value came fromv=u+g. Their old preimages have odd
gaph+2g>=3K>=2C+R, which is held too. Every other change only improves
the pair's order. This covers the simultaneous matching update, without
assuming every individual swap preserves the even orders. All these
pair and triple-sum orders persist at complete pass checkpoints. Thus every
later success is an initially inverted edge; source-slot values only
decrease and sink-slot values only increase.

Each actual g-pass is a matching because2g and3g are genuinely held by
the constructor. The full ordinary odd phase is EXACTLY the once-per-
color min/max process on this ONE initial fixed-role bipartite graph.
Ordered pairs omitted at entry stay inert, including pairs absent from
the candidate graph. In particular a named key cannot revisit a source
or sink physical slot during the phase; positions, not runner residues,
are the units of that statement.

This proof uses the sum closure of ALL pairs AND triples of supported
odd colors. The odd triple-sum barrier is essential when both endpoints
of an ordered pair change in the same complete pass. The even barrier
alone does not justify the conclusion.
It does not infer fixed roles merely from each pass separately holding
2g and3g. The least-fundamental variant need not satisfy this common
even threshold, and the lemma must not silently be applied to it.

Uniformly randomizing these odd colors now legitimately admits the old
fixed-role harmonic bound, giving O(Nlog d) for this phase. That bound
alone yields O(Nlog^2q) across the actual recursion and is not the
desired gain. The useful remaining question is whether its particular
Gray difference order, the true q/R constraints, or a shared cross-node
budget pay the excess over an O(N) baseline. Comparisons and scans
remain separately charged even when graph edges are inert.
