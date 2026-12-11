# Destroyable terminal stock: rank holes, exact merge uptake, and a conditional diameter bound

2026-10-11. New analytic note and independent verifier. Registered files are
imported for geometry only and are unchanged. This isolates the stock term
K_h^0-K_h^act in the terminal component certificate.

## Objects and the main analytic bound

Let f map each original Green wire label r to its final physical slot. The
Green-only terminal state puts rank r at f(r), with ordinary inversion stock
K_h^0. The chronological feasible-gate component process produces a partition
P of the original ranks. For each final component A, the slots {f(r):r in A}
remain occupied by ranks A. Sorting A increasingly on these slots, for every
component, gives the minimum state z and its stock K_h^act.

For A={a_1<...<a_m}, define its initial internal stock and weighted rank holes

\[
 I_A^0=\#\{a<b\text{ in }A:f(a)>f(b)\},
 \quad
 Q_A=2\sum_{j=1}^{m-1}(a_{j+1}-a_j-1)\min(j,m-j).  \tag{1}
\]

The gaps in this formula are missing original ranks, not missing physical
slots. If d_A=max A-min A is the rank diameter and H_A=d_A+1-m is the number
of rank holes in its hull, then

\[
 \boxed{K_h^0-K_h^{\rm act}
 \le\sum_{A\in P}(I_A^0+Q_A)
 \le\sum_{A\in P}\left(m_A d_A-\binom{m_A}{2}\right)
 \le\sum_{A\in P}m_A d_A.}                         \tag{2}
\]

This is a genuine analytic inequality for arbitrary rank-component partitions
and arbitrary final slot geometry. It exposes the stock beyond component-
internal inversions as a weighted rank-hole budget. No maximum physical gap
or full-Pratt short-tail assumption is used.

## Exact sorting ledger for one final component

Sort the final components one at a time, starting from the Green-only state.
Other component sorts never move the ranks or physical slots of A. Therefore
its internal inventory immediately before its own sort is always I_A^0.

Fix an outside rank c not in A, at its current position p_c. Before sorting A
let

\[
 p=\#\{a\in A:p_a<p_c\},\qquad
 s=\#\{a\in A:a<c\},\qquad
 u=\#\{a\in A:a<c,\ p_a<p_c\}.                     \tag{3}
\]

The inversions between c and A number p+s-2u: larger ranks to c's left plus
smaller ranks to its right. Sorting A places exactly min(p,s) smaller ranks
on its p slots to c's left. Thus its contribution decreases by

\[
 \Delta_A(c)=2(\min(p,s)-u),
 \quad
 0\le\Delta_A(c)\le2\min(s,m-s,p,m-p)
                  \le2\min(s,m-s).                 \tag{4}
\]

The inequality follows from max(0,p+s-m)<=u<=min(p,s). It is valid for any
outside token position and for any current state of the other components.
If c lies outside A's rank hull then s=0 or s=m, so the change is zero.
Summing the rank-only upper over the missing ranks in each gap gives exactly
Q_A in (1). The full single-sort decrease is consequently

\[
 \boxed{\Delta_A=I_A^0+\sum_{c\notin A}\Delta_A(c)
       \le I_A^0+Q_A.}                              \tag{5}
\]

Sorting all components reaches z. Telescope (5), obtaining the first bound
in (2). Since I_A^0<=binom(m,2) and 2min(j,m-j)<=m,

\[
 Q_A\le mH_A,
 \quad I_A^0+Q_A\le\binom m2+m(d_A+1-m)
                      =md_A-\binom m2,
\]

which proves the other bounds. This argument does not double-count fresh
stock: its exact reductions telescope on a single sequence of states.

If every final component is a contiguous original-rank interval, H_A=Q_A=0.
In that case all outside contributions vanish and there is the exact identity

\[
 \boxed{K_h^0-K_h^{\rm act}=\sum_A I_A^0.}          \tag{6}
\]

Contiguity is a hypothesis, not a property established for the recursive
activation components. Already h=64 has rank holes and a positive outside
contribution, as the independent audit below shows.

## A precise conditional O(C_h) criterion

For a family h=2^A3^D with S=A+D, put

\[
 T_h=\sum_{A\in P_h}|A|\,(\max A-\min A).           \tag{7}
\]

If T_h<=K hS uniformly, then (2) proves K_h^0-K_h^act<=K hS. In particular,
the concrete structural condition

\[
 \max_{A\in P_h}(\max A-\min A)\le K S            \tag{8}
\]

is sufficient, because the component sizes sum to h. Using the established
C_h=Theta(hS), either condition yields destroyable stock O(C_h).

This criterion is conditional. Neither (7) nor (8) is proved for the full
recursive-input family. It also controls only the destroyable stock; the
ambiguous-crossing source in the earlier 2Lambda certificate, or the backward
terminal-gate source in the retree certificate, still needs its own bound.
The alternative sharper sufficient condition is sum_A(I_A^0+Q_A)=O(hS), which
can hold even when weighted diameters are too large.

## Exact uptake at one chronological merge

There is a second ledger along the component process itself. Before merging
components A,B, put every current component in its minimum arrangement on
its fixed final physical slots. A and B are internally sorted. Merging and
sorting their union changes only those slots.

Let J_AB be the inversions between A and B in the current minimum state.
For an outside rank c, define p_A(c) as A's number of slots left of c and
s_A(c) as A's number of ranks smaller than c, and put

\[
 d_A(c)=p_A(c)-s_A(c),\qquad d_B(c)=p_B(c)-s_B(c).
\]

Before the merge, the number of smaller union ranks on slots left of c is
min(p_A,s_A)+min(p_B,s_B). After sorting the union it is min(p_A+p_B,s_A+s_B).
Therefore the exact decrease at this merge is

\[
 \boxed{\delta(A,B)=J_{AB}
 +\sum_{c\notin A\cup B}
   (|d_A(c)|+|d_B(c)|-|d_A(c)+d_B(c)|).}            \tag{9}
\]

Each outside term is nonnegative. It equals twice the minimum imbalance
magnitude when d_A and d_B have opposite signs, and zero otherwise. This
is the paid overlap of opposite rank-versus-support imbalances, rather than
an independent external inversion pool.

A nonzero outside term requires c to lie inside both the rank hull of A
union B and its physical slot hull, while not belonging to the union. If
H_AB^rect counts those outside tokens, then

\[
 \delta(A,B)\le J_{AB}
             +2\min(|A|,|B|)H_{AB}^{\rm rect}.      \tag{10}
\]

All merge reductions telescope exactly to K_h^0-K_h^act. Moreover a rank
pair can contribute to J_AB only at its first common component merge: once
it shares a component it is in increasing physical order in every subsequent
minimum state. Thus

\[
 \sum_{\rm merges}J_{AB}
 \le\sum_{A\in P_h}\binom{|A|}{2}.                 \tag{11}
\]

The unresolved part of this merge route is the sum of opposite-imbalance
uptake in (9), or its rectangle upper in (10). A simple small-to-large count
alone does not close it: each outside hole can be charged at many merges,
and there is no proved uniform bound on those rank/support rectangles.

## Independent verification and scope

`verify_agent_pratt_destroyable_rank_holes_61.py` reconstructs the chronological
rank components using the fixed Green geometry from the registered terminal
stock verifier. It separately audits (9) at every merge, then starts again
from the Green-only state and sorts final components to audit (3)--(5), the
weighted-gap expression Q_A, and all inequalities in (2). Actual orbit values
are used only to check the component rank-set invariant.

At h=64, K_h^0-K_h^act=10, but sum_A I_A^0=6. The remaining 4 inversions
are genuine outside uptake, with rank-hole budget sum_A Q_A=4. The maximum
component rank diameter is 2 and the maximum hole count is 1. This refutes
the shortcut of counting only internal final-component inversions. It also
shows that actual activation components need not be original-rank intervals.

Verification passed 26 inputs: every smooth 1<h<146, plus h=243,512,729,1024.
It checked all 751 chronological merge formulas and all 2,749 independent
final-component sorting formulas, including their exact global telescopes.
The final components had 6,338 rank holes in total.

There is a concrete obstacle to proving the conditional criterion by assuming
small holes. At h=81 the maximum component rank diameter is 26 and maximum
hole count 25; at h=243 those are 165 and 143. For h=243, stock loss 934 splits
as 222 initial internal inversions and 712 actual outside uptake. The rank-only
hole budget is 3,252, substantially above that outside uptake. Thus a proof
using rank ranges alone can overpay. The exact joint support-and-rank
imbalance in (9), or the actual rectangle occupancy in (10), retains the
geometric cancellation absent from the uniform gap bound.

No finite examples are used to infer (7), (8), or an asymptotic stock upper.
