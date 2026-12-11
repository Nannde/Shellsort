# A matching certificate budget for every swap whose lower anchor is still live

2026-10-11. Independent all-scale analytic lemma for the actual recursive
input; no frozen file or shared manuscript edited.

Use the recursive rank tree on W_h=M_h-A_h from
`scratch-agent-pratt-recursive-green-length-lower-61.md`. Every recursive
node N has ideal T_N, cutoff c_N, offset o_N, and one anchor at residual
0. Let r_N be the anchor's original rank. Its initial physical position
is M_h-o_N. There are exactly h nodes and anchors, and the map
N -> r_N is a bijection onto all original ranks.

For an actual swap at gap q>h with higher rank a on the left and lower
rank b on the right, classify it as live-anchor if q>c_{N_b}. Here N_b
is the original node whose anchor is rank b. This classification concerns
the endpoint's own anchor node, not the pair's original-rank LCA.

Let L_h and E_h^live count respectively all live-anchor swaps and the
nongreen live-anchor swaps. Let G_h^live count live-anchor Green swaps.
The actual recursive trajectory obeys the exact certificate bound

\[
 L_h=G_h^{\rm live}+E_h^{\rm live}
 \le\sum_N(|T_N|-1)=C_h.                         \tag{1}
\]

Its weighted live-anchor transport has the companion bound

\[
 \sum_{\text{live-anchor swaps}}q
 \le\sum_N\max T_N
 \le\frac{h(M_h-h)}2
 =\sum_{\text{Green swaps}}q.                    \tag{2}
\]

These inequalities are about actual successful comparisons. They do
not sum stage optima, count every eligible gate as active, or assume
that a retired rank interval remains autonomous.

## Proof

At every phase q>c_N, the original rank interval of N is autonomous
on its fixed physical support

\[
 P_N=\{M_h-o_N-t:t\in T_N\}.                     \tag{3}
\]

This is exactly the prebirth autonomy of the recursive construction.
The anchor rank r_N is the minimum rank in this interval. Consequently
every actual swap involving it while N is live moves it strictly left:
a successful comparison moving it right would require a smaller rank
in that autonomous interval. Its successive occupied positions are
therefore distinct elements of the |T_N|-point support (3), beginning
at its maximum M_h-o_N. It participates in at most |T_N|-1 such swaps,
and their gap sum is at most max T_N.

Each live-anchor swap has a unique lower endpoint b and therefore a
unique paying anchor node N_b. Summing these bounds proves the first
inequality in (1) and the first inequality in (2). No swap is charged
twice. In particular, any higher endpoint a of an actual swap must
already have its own anchor node retired:

\[
 q\le c_{N_a}.                                   \tag{4}
\]

For the remaining weighted estimate, each offset o_N is an element
of W_h, and all offsets occur once. Every descendant offset o_N+t
is also in W_h, so max T_N<=M_h-h-o_N. Affine complement symmetry
gives

\[
 \sum_N o_N=\sum_{w\in W_h}w=\frac{h(M_h-h)}2.
\]

Thus

\[
 \sum_N\max T_N
 \le h(M_h-h)-\sum_N o_N
 =\frac{h(M_h-h)}2,
\]

which is the exact weighted Green budget. This proves (2).

## The remaining activation class

Every actual nongreen swap belongs to exactly one of two classes:
the lower rank's own anchor node is live, or both endpoint ranks'
own anchor nodes are retired. Let E_h^dead denote the latter count.
Then

\[
 E_h=E_h^{\rm live}+E_h^{\rm dead},\qquad
 E_h^{\rm live}\le C_h-G_h^{\rm live},
\]

and therefore

\[
 W_h(\pi_h)
 \le 2C_h-G_h^{\rm live}+E_h^{\rm dead}.          \tag{5}
\]

Since C_h=Theta(hS), the entire live-anchor class already has a
matching architecture upper. An additional logarithmic factor, if
the recursive input has one, must occur in the both-retired-anchor
class. Formula (5) does not bound that remaining class.

This split differs materially from a live-versus-retired LCA split.
At h=64 the extra swap with ranks 1,0 and q=81 has live lower anchor
0 (cutoff 64). The other five extra swaps have both own anchor nodes
retired, including some pairs whose LCA is the still-live root. The
long-gap witnesses in
`scratch-agent-pratt-recursive-long-extra-counter-61.md` both have
live lower anchor nodes: their lower ranks' cutoffs are 1536 and
52488, respectively, below their actual gaps 2187 and 65536. Thus
those witnesses lie in a class controlled by (1)--(2), despite
refuting the proposed short-gap support restrictions.

## Verification

`verify_agent_pratt_live_anchor_budget_61.py` uses the independent
actual orbit interface. It verifies each live anchor stays in its
fixed support, every actual live-anchor movement goes left, every
higher endpoint's own node is retired, all per-node position visits
are distinct, and both per-node and aggregate bounds hold. The
analytic argument is uniform in h; finite audits test the exact
implementation and the distinction between the two retirement notions.
