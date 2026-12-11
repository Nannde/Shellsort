# Moving-support LCA reserves: an exact cross-swap ledger and sharp window bridge

2026-10-10. Independent proof and audit; shared main unchanged.
Child rank-band occupation need not be frozen. Ancestor cross swaps can
be charged together with internal swaps, at an optimal factor-two cost.
This removes one feasibility gate from the protected-window theorem;
it does not by itself construct the large common reserves needed to
close Poonen's log-log gap.

## Fixed rank tree, moving physical supports

Fix one permutation of distinct ranks 0,...,N-1 and one binary tree on
the ordered ranks. Each internal node u is a contiguous rank interval
B_u=[lo_u,hi_u), split at mid_u into two consecutive child intervals.
At any actual state x, define

    J_u(x) = #{i<j: x_i in right child, x_j in left child}.

The node's physical support may change during the trajectory. For every
state, each ordinary inversion has a unique rank-tree LCA, so

    sum_u J_u(x) = Inv(x).                          (D1)

The tree is fixed across time; no independent per-stage rank assignment
or uniform initial-rank assumption is used.

## Exact single inverted-swap ledger

Consider a successful swap at physical positions i<j, gap g=j-i,
with endpoint ranks a=x_i>b=x_j. Let v=LCA(a,b). Let s count interior
positions k in (i,j) with x_k in B_v, and let r count those with
b<x_k<a. Define Delta_u=J_u(before)-J_u(after).

Then the complete change vector has the following form:

* At v, Delta_v=1+s.
* For each interior token c in B_v with b<c<a, exactly one proper
  descendant reserve decreases by one: LCA(b,c) if c is in v's left
  child, and LCA(a,c) if c is in its right child.
* For each interior token c in B_v with c<b or c>a, exactly one proper
  descendant reserve increases by one: LCA(b,c) or LCA(a,c), respectively.
* Interior tokens outside B_v change no reserve; all proper ancestors
  of v and unrelated nodes have zero change.

Multiple token contributions at the same descendant node are summed,
so a node may have cancellation between its gains and losses.

Proof: at v the two endpoints are a binary 1,0 exchange on the current
B_v subsequence. Its binary inversion decrease is their subsequence
index distance, 1+s. For a third interior rank c, swapping the endpoints
changes its relative order with each endpoint. Exactly one of these two
pairs has descendant LCA when c is in B_v; the other has LCA v. The
sign of its descendant change is determined by whether c lies between
a,b in rank order. If c is outside B_v both pairs have the same ancestor
LCA and cancel. Tokens physically outside (i,j) keep their relative
order with both endpoint ranks and contribute nothing. This proves all
statements directly, allowing moving node supports.

Consequently

    sum_u Delta_u = 1+2r,
    sum_u (Delta_u)_+ <= 1+s+r <= 2g-1.              (D2)

The first identity is the ordinary inversion decrease. The second is a
positive-depletion budget: even when reserves are transported between
nodes, their total positive reduction is bounded by the swap span.

## Multiwindow theorem without child protection

For each node u choose any finite collection of pass windows [s,t),
with no overlap between windows belonging to the same node. Different
nodes' windows may overlap. The state at a boundary is the actual state
before that pass. For a window w at node u, put

    D_w = J_u(entry_w)-J_u(exit_w).

Let q_w>0 be a proved upper bound on the gap of every successful swap
inside this window for which Delta_u>0. There is no requirement to bound
swaps that leave J_u unchanged or increase it. A safe static choice is
the largest gap used by any pass in the window. A sharper choice is a
bound on all possible reserve-reducing ancestor and internal swaps.

Then, on this one actual trajectory,

    sum_w (D_w)_+/q_w <= 2 M_total,                 (D3)

and hence

    M_total >= (1/2) sum_w (D_w)_+/q_w.             (D4)

The same conclusion holds with signed D_w instead of its positive part,
but negative-depletion windows can simply be discarded. If each chosen
window completes its binary node word, D_w=J_u(entry_w).

Proof: telescope within a window. Its positive net drop is at most the
sum of its positive single-swap drops. At one successful swap of gap g,
each active node with positive Delta_u has 1/q_w<=1/g. Same-node windows
do not overlap, so the weighted depletion charged at this swap is at
most (sum_u (Delta_u)_+)/g <=2-1/g<2 by (D2). Sum over all successful
swaps. No frozen child boundaries, disjoint physical channels, or
assumed independent inversions are needed.

The no-overlap condition is exact: arbitrary repeated identical windows
at the same node would repeat the same reduction and invalidate the sum.
Nonoverlapping windows permit temporal reserve regeneration at the same
node; the later actual entry reserve, rather than an unverified initial
copy, is what may be charged again.

## Actual future birth-band specialization

Before its birth pass, a future K_h has fixed occupation P_h and its
actual internal trajectory equals its restricted sorting word. Apply
(D1)--(D4) to any fixed ordered rank tree inside this band. Child supports
can move within P_h and ancestor swaps inside K_h are fully included.

Index P_h increasingly as p_0<...<p_{m-1}. An internal physical swap of
gap g between p_i,p_j has logical span j-i, possibly much smaller than g.
The proof works on this fixed parent subsequence, giving

    sum_node positive Delta <= 2(j-i)-1.

Therefore in (D3)--(D4) q_w can be a logical index-span bound instead
of a physical gap bound. A static bound is the largest index span among
all eligible restricted comparator edges in the pass window. No regular
mesh or arithmetic-progression assumption on P_h is needed. For a
regular mesh d this recovers the physical normalization q/d.

Independent bands' choices and initial internal orders can still be
embedded simultaneously by the existing birth-band packing theorem.
The new bridge is useful after choosing a deterministic actual internal
order and actual entry/exit windows. It has no per-band maximization
oracle in its proof. However it does not claim that every initial static
edge reserve survives to a selected later entry or is exhausted by birth.

For a Pratt band, the birth pass itself has no internal pair. Windows
used here must end at or before its birth-pass input; afterward its
parent occupation is no longer fixed and the restricted trajectory is
not the actual band trajectory. A full global rank tree may continue
using the physical-gap version after birth, but not the old static
P_h logical coordinates.

## The factor two is sharp, and ancestor spans cannot be omitted

For N>=3 take

    x=(N-1,1,2,...,N-2,0),     Q=(N-1,1).

Exactly one successful swap, at gap N-1, sorts the whole input. For any
ordered binary rank tree, the sum of all initial node reserves is
Inv(x)=2N-3, and all exit reserves are zero. Taking every node's single
window to be the whole word and q_w=N-1 gives

    sum_w D_w/q_w = (2N-3)/(N-1) -> 2.

Thus (D4)'s universal factor 1/2 cannot be improved without additional
conditions. The earlier protected theorem obtains factor 1 because
ancestor leakage is absent; this example shows the precise cost of
allowing it.

For the balanced rank tree with N=2^a, the root reserve drop is N-1 and
the total proper-descendant reserve drop is N-2. If one incorrectly uses
q_root=N-1 but q_w=1 for all descendants, based only on their intended
small target passes or their absence of internal swaps, the claimed
normalized reserve is N-1 while actual moves are one. No constant-factor
multiwindow bound is then valid. The ancestor gap must enter the budget
of every descendant reserve it can reduce, or be paid through a proved
additional transport constraint.

## Stronger short-window obstruction for fixed run channels

The previous A16 quotient cycle only excluded protection through gaps
36 and 18; 18 lies after the mesh27 exit, so it did not exclude a shorter
pure-power window ending at27. Here is a stronger version.

In A64, the mesh81 runs include

    run10={172,253,334,415},
    run64={64,145,226,307,388,469,550,631}.

Earlier cross-run edges

    172 ->388 at gap216 : run10 ->run64,
    307 ->415 at gap108 : run64 ->run10

both lie inside the pass interval from pure opposite-prime gap243 to
exit gap81. If these two full runs are fixed contiguous rank bands,
freezing their membership throughout that window requires incompatible
rank orders. Scaling all four endpoints and gaps by d=2^k puts the same
cycle inside A_{64d} using its zero affine branches. This gives a growing
counter to independent fixed full-run protection even for this shorter
window, including its interleaved Pratt passes.

The new theorem (D4) does not need that impossible protection: it pays
cross-run swaps at their actual ancestor spans. It also shows what must
still be supplied for a lower of order E_B: one deterministic internal
assignment with large actual entry reserves and large net depletion,
normalized by the spans of all reserve-reducing ancestor swaps in the
chosen windows. Constant-fraction static realization remains open; the
proved matching ceiling is compatible with a positive constant fraction.

## Independent validation

The verifier enumerates all ordered binary rank trees, all permutations,
and all inverted endpoint swaps through N=5, checks the entire exact
change vector and (D2), checks nonoverlapping dynamic windows including
positive-depletion-specific bounds, verifies restricted affine-band
logical-span windows, and audits both sharpness and the scaled stronger
run-quotient cycles. Successful counts are recorded after execution.

Successful audit: 1,814 exhaustive ordered-tree/rank assignments, 8,779
exact single-swap vectors, 600 complete actual trajectories, 42 affine
restricted trajectories (each pass independently checked as a full sparse
chain sort), 11,765 nonoverlapping node windows including 2,968 sharper
positive-specific gap bounds, seven sharpness cases, and eight stronger
scaled short-window quotient cycles.

