# A linear joint budget for every inversion-covering properly colored graph

2026-10-14. Root alone. All-size theorem, not Lean-verified. Extends
395's complete independent-edge result to arbitrary proper color
grouping using397's deterministic batch rebate. The missing-edge
geometry remains the general open gate.

## Precise hypothesis: cover the fixed input's cross inversions

Let L and R be fixed disjoint slot sets of sizes P,Q, containing one
fixed input of distinct numeric ranks. A fixed bipartite graph G has
edges properly colored, so every color is a physical matching. Each
color is processed once, in a uniformly random permutation chosen
before this input's execution. Every gate sends its minimum left and
maximum right. The graph and word distribution are input-independent.

Assume this input satisfies the inversion-cover condition:

    for every u in L,v in R with x_u>x_v, edge(u,v) belongs to G.

This is a condition on which fixed inputs the SAME graph supports,
not permission to construct a different graph during a run. It holds
for ALL inputs when G is complete. It also permits initially ordered
missing edges, which remain ordered forever: left values only fall
and right values only rise. Consequently every CURRENT cross inverse
edge is available in G at every actual prefix. Already processed
edges are also permanently ordered. All feedback from other actual
gates is retained.

Let Phi be395's joint weighted-inversion potential, equivalently397's
threshold harmonic inventory. For a real color pass let S be its
currently successful matching, and let its nonnegative batch rebate be

    R_S=Phi(x)−Phi(T_S x)−sum_(e in S)delta_e(x) >=0,

where delta_e is the single-swap Phi drop evaluated at that SAME
pre-pass state. The graph need not be geometrically complete; only
its current inversion set is complete relative to this input.

## Conditional martingale, exact rebate identity and linear bound

At any exposed color history, let r be the number of unprocessed
colors. The next global color is uniform over those r colors, including
inert ones. Its successful S_d partition ALL current cross inversions,
because inversion cover persists.395's complete-edge Bellman identity
therefore gives

    E[|S_next|−sum_(e in S_next)delta_e | history]=0.

Since the actual Phi drop is the sum of those single-edge drops plus
R_S, accumulated successful shifts W_t plus Phi(x_t) plus the
ACCUMULATED ACTUAL batch rebates B_t is a martingale:

    M_t=W_t+Phi(x_t)+B_t.

These are the rebates of the actual selected colors, evaluated at
their actual pre-pass states. They are not hypothetical independently
worst batches, nor a sum of per-threshold suprema. Terminal Phi is0:
every graph edge has been processed and every missing edge was ordered
initially and stayed ordered. Finite expectation thus yields exactly

    E_COLOR W + E_COLOR B = Phi(x_0),
    E_COLOR W <= Phi(x_0)
      <= 2r0−h_(r0)+r0(h_(s0)−h_(r0)) < P+Q,

where r0=min(P,Q)>0, s0=max(P,Q). With an empty side all terms vanish.
The inequality is uniform over ALL inputs satisfying inversion cover.
No independence between color gates, vertex trajectories or ranks is
assumed. The law is a permutation of colors, not independent edge
priorities: the proof explicitly averages the full color matching.

The leading linear coefficient1 against the total P+Q active slots is
sharp in the broad theorem. Give each edge of a balanced complete K_mm
its own color and place all high ranks left and all lows right. Then
R_S=0 at every one-edge pass, E W=Phi=2m−h_m, so E W/(P+Q)->1.
393 supplies a legal sparse macro embedding of this edge-color case;
its surrounding dummy slots are not counted as active K_mm vertices.

This extends395: independent random EDGE order is only the zero-batch
special case. For any proper coloring of a complete bipartite graph,
ALL inputs now have the same linear Phi upper. Coloring can correlate
many gates without breaking the proof; its actual nonnegative rebates
account exactly for its expectation improvement over Phi.

## Literal macroband subclass, with arbitrary internal disorder allowed

For the standard macro graph L_i,R_j iff i<=j, inversion cover is
exactly the initial condition

    L_i<R_j whenever i>j.

The halves can be internally unordered. Execute every ordinary gap
H+d,d=0,...,H−1 once in uniform random color order. Each is a complete
two-element-chain insertion pass. Under the displayed condition,

    E_WORD W <= Phi(x_0) <=2H−h_H<2H.

At termination every cross pair, including the missing lower triangle,
is ordered. Neither internal half is asserted sorted and the macroband
alone need not sort the full array.

399's D_H descending odd/even input satisfies this condition: for i>j,
2H−1−2i <2H−2−2j. Thus the broad joint theorem independently supplies
a linear upper for that entire geometric subclass;399's exact mean H
and distribution are stronger facts for its one special input family.
The paired ASCENDING odd/even input of395 violates inversion cover,
as does the half rotation for H>1. They are not counterexamples to
this theorem. General macro inputs, including401's larger attaining
witnesses, need the explicit signed missing-edge debt from397.

## Completion is safe analytically, not a free actual-algorithm step

If missing initially ordered edges are analytically inserted and given
any proper colors, they remain inert and leave this input's actual
numerical states and successful fees unchanged. A new all-inert color
can be restricted out of a uniform permutation; adding an inert edge
to an existing color is valid only if that color remains a matching.
No unknown active background is suppressed or frozen.

For an input violating inversion cover, completing the graph adds
real eligible gates and changes the process. One cannot use the
complete-color upper for that different process as an upper on the
original macro cost without a new comparison theorem.391 already
warns against analogous freezing arguments. The theorem does not
bound397's missing-edge export or terminal reserve outside its cover
hypothesis.

## Independent audit and full-objective boundary

The verifier independently computes direct weighted-inversion Phi,
literal numerical full-color transitions and actual matching rebates.
Complete bounded colored graphs use several proper colorings, including
singleton edges and dense cyclic matchings. Sparse macro inputs meeting
the cover condition are checked separately; every complete small word
and its actual accumulated rebates is used in the expectation identity.
No old verifier or optimizer is imported.

The result is a broad genuine COLOR joint budget, not just a formal
identity or a finite pattern. It still supplies no linear expectation
for arbitrary macro inputs, no general full-band transfer, and no
deterministic word good on all inputs. Main matching worst-case bounds
and secondary uniform-INPUT expected TOTAL NlogN remain OPEN/ACTIVE.
WORD probabilities and dense comparison scans remain separate from
that secondary total-time target.

Completed audit:1010 complete-graph numeric inputs,3356 inversion-
covered sparse macro inputs and140 independently enumerated sparse
graph/input cases;5546 conditional color drifts,333094 exposed-prefix
martingale checks,85186 complete color-word histories and4556 exact
expected-rebate identities. Thirty larger complete-color states and
50 descending-parity cover parameters are bounded crosschecks. The
all-size theorem follows from the cover invariant and exact conditional
drift, not extrapolation from these tests.
