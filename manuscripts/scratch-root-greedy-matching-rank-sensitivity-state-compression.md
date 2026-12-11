# Actual rank traffic equals coupled greedy-matching sensitivity

2026-10-14. Root alone. Exact actual-history encoding and Markov
state compression, not a constant sensitivity bound or a final
complexity theorem. Not Lean-verified. Uses306 threshold differences,
391 role/depletion balances and ordinary finite conditional probability.
No priority claim for binary matching or classical coupling identities.

## Binary thresholds are genuine greedy matchings

Consider the H-macroband on2H positions, or any once-per-color
fixed-role proper-colored bipartite min/max process. Project numeric
ranks below a threshold to LOW and the other ranks to HIGH. A binary
successful gate connects an initially HIGH left source to an initially
LOW right sink. Afterwards that source is LOW forever and that sink
HIGH forever. Each physical vertex participates in at most one binary
success. Thus the selected edges form exactly the greedy matching
obtained by processing the SAME color order on the initial eligible
bipartite graph and removing matched vertices.

For the actual macroband the underlying graph is the bipartite chain
graph: left index i, right index j, edge i<=j colored by diagonal j-i.
An initial threshold set I specifies sources L\I and sinks R intersect I.
Let M_I(pi) be its selected greedy matching under the actual word pi.
No graph or word is chosen independently for each numeric input stage.

## One rank changes one initial graph vertex; its differences make ONE path

For numeric rank a initially at v, compare the adjacent threshold
sets I (ranks<a) and I union {v} (ranks<=a). If v is left, this
deletes ONE source vertex; if v is right, it adds ONE sink vertex.
The two binary arrays remain nested and differ at exactly one current
position z, namely the actual marked rank's physical position.

At a gate away from z both matchings either select the same edge or
both reject it. At z there are only two differing possibilities:

- marker1_L versus lower0_R: only M_I selects the edge, and the
  marker moves left->right; this is the larger-endpoint alpha credit.
- higher2_L versus marker1_R: only M_(I+v) selects the edge, and
  the marker moves right->left; this is the beta movement.

Background2_L>0_R edges are selected by BOTH matchings and retained
as common matched edges. They do not disappear from the real process.
As proved in391, the marker never revisits a departed slot. Induction
therefore shows that the symmetric difference of the selected edge
sets at EVERY prefix is one SIMPLE alternating path from v to z,
or empty if the marker has not moved. All common matching edges
are disjoint from that path. There are no extra cycles or independently
chosen paths. In particular

    alpha_a(pi)=|M_I(pi) minus M_(I+v)(pi)|,
    beta_a(pi)=|M_(I+v)(pi) minus M_I(pi)|.             (1)

Summing alpha over the SAME numeric input's rank revelation path
gives its actual macroband moves. A universal constant expected
directional matching sensitivity for these chain graphs would imply
a linear expected macroband budget. That sensitivity bound is NOT
proved here; general randomized greedy matching results require
matching premises, especially the shared COLOR law instead of
independent random edge priorities.

## Cardinality changes alone lose arbitrarily much traffic

The two matching cardinalities differ by ell(0)-ell(T), so by at most1.
Their directional edge recourse in(1) can nevertheless be linear.
Take odd H=2m+1, input with descending odd ranks on the left and
descending even ranks on the right, and marked numeric rank a=H.
Its three-color state is

    (2 repeated m,1,0 repeated m | 2 repeated m,0 repeated m+1).

Execute diagonals0,1,...,2m in ascending order. At even diagonal2r,
only the lower threshold selects the critical edge
(L_(m-r),R_(m+r)); at odd diagonal2r+1, only the upper threshold
selects (L_(m-r-1),R_(m+r)). All other binary gates at that threshold
are inert. The marked rank visits the whole alternating path, with

    alpha=m+1=(H+1)/2, beta=m=(H-1)/2,
    |M_I|-|M_(I+v)|=1,
    symmetric-difference path length=H.               (2)

This is an all-m, literal standard macroband history. It rejects
bounded directional recourse from matching size difference alone,
or a deterministic constant credit for every rank. It does not
reject a constant EXPECTATION under uniform colors: this particular
bad ascending order has probability1/H! under that law. The existing
quadratic macroband counterexample193/195 is consistent with(2).

## Remaining color HISTORY is unnecessary for the exact binary-state law

There is an additional exact compression that differs from389's
first-collision event DP. In one greedy matching, a color already
processed CANNOT contain any edge between CURRENT unmatched vertices.
Both endpoints have never been matched, so they would have been
eligible when that color was processed; since its gates are a matching,
that edge would have been selected then, a contradiction.

This holds for each of the two coupled protocols. Consequently the
set C(state) of colors with any currently eligible edge in EITHER
protocol consists entirely of unprocessed colors. The unmatched
vertex sets can only shrink, so colors outside C(state) are permanently
inert. Conditional on the actual exposed word prefix, all remaining
colors are uniform; ignoring ONLY these permanently inert colors
leaves a uniform next color in C(state).

Thus the exact future law is determined by the two current binary
arrays (equivalently one LOW mask and one marker position), without
a remaining-color subset. Histories with different processed inert
colors but the same current state have the same future event law.
This is uniformity of the first GLOBAL active color. It is NOT
uniformity of the marker's first future partner: background colors
in C(state) must still be processed and can change its route, as391's
freezing counterexample shows.

Write f(I,z) for expected remaining alpha. Its exact recursion is

    f(I,z)=0 if C(I,z) empty,
    f(I,z)=average_(c in C(I,z)) [alpha_c(I,z)+f(I_c,z_c)], otherwise. (3)

Each transition runs the FULL color on both binary arrays, retains
common background matches, and records lower-only edges. The sum
of the unmatched vertex counts of the two matchings strictly decreases,
so the state graph is acyclic. The implementation uses exact Fractions,
memoization and explicit state/time bounds; a limit returns UNKNOWN
without an exact objective value. It is still exponential in general
vertex subsets, but has removed the redundant factor of color-history
states and does not enumerate H! words.

This is an analysis of a word sampled BEFORE the input. Selecting
the next effective active color is an exact conditional simulation,
not a new adaptive Shellsort algorithm. The actual word still executes
all its inert passes and pays their comparisons. Cost-free analytical
restriction here concerns binary successes and marked MOVES only.

## Bounded evidence with retained feedback

The new DP recovers391's exact H1..7 marginal attaining witnesses.
The H7 witness with expected alpha167/120 needs45 memoized binary
states. Four selected larger masks at H8,10,12,14 give exact credits
1751/1344,2427109/1814400,328023961/239500800,1012799/768768, using
61,116,200,355 states respectively. These are FOUR PARTICULAR
initial masks, not exhaustive maxima or an all-H constant theorem.
The small state counts reflect those instances, not a polynomial
general worst-case guarantee.

Independent tests compare(3) to complete word enumeration at bounded
sizes and compare conditional prefixes sharing a current state. They
also verify all path edges against ordinary numeric rank trajectories,
and the all-m family(2). No source/input is changed between color
passes. No independently worst rank maxima are added as an attained
whole-input cost.

## Next work toward the full objective

The general macroband linear expectation gate is now a precise
random-color greedy chain-matching directional sensitivity problem,
or its amortized version along ONE actual rank-input path.391's
joint pools explain the background competition, and(3) retains it.
Possible bounds must use chain geometry and color correlations;
freezing background, keeping only matching size, or importing random
edge-order lemmas without proof would change the process.

A solution of this gate would still require387's full-word transfer
conditions, cross-band rank compatibility and a deterministic word
choice against all inputs;386's unconditioned fixed-lambda risk
boundary remains. No matching worst-case bound is asserted here.
The user's secondary uniform-INPUT average TOTAL NlogN question
remains open; all probabilities above are WORD probabilities and
full macroband/full-support scans remain quadratic.

## Independent verification scope

The verifier imports only the NEW binary-state algorithm under test.
References process ordinary numerical arrays, independent lower/upper
greedy edge sets, all bounded color words and conditional suffixes.
It checks every symmetric-difference path, marker fees, no eligible
processed colors, state-law compression and explicit UNKNOWN behavior.
It imports no old kernel, optimizer or frozen verifier. Unbounded
identities follow from the coupling and monotone unmatched sets,
not finite extrapolation of small credit values.

Completed independent audit: 26116 ordinary adjacent-threshold word
histories, 156100 gate/path/matching checks, 78148 no-eligible-processed-
color checks, 1252 complete small entry states and 25796 small rank-word
histories; 4808 conditional-prefix future laws and 4108 agreements across
different histories sharing a current state. The deterministic linear
recourse family has 65 parameter checks; all 11 selected exact DP reports
are checked, with no UNKNOWN report treated as a value. A deliberately
forced search limit separately confirms UNKNOWN with no objective value.
