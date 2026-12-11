# Actual rank-window defect without numeric-residue alignment

2026-10-27 solo continuation from TO. Unregistered, not Lean verified.
This uses the existing exact ordinary two-chain tent fold (TF1--4), not
a new claim of that fold identity. It supplies an actual-input cost
interface for the rough step, replacing TO's special rank allocation
premise for ONE merger. The whole-word small-defect bound remains open.

## WD1. All thresholds of one actual ordinary two-sorted array

For a two-sorted ordinary chain of length n and each numerical threshold,
let e be its even LOW count minus odd LOW count, and u=2e-1. Include
both exterior thresholds. Successive values of u differ by2; there are
exactly n rank edges, each attached to one original numeric key.

Take an odd q whose3q-order is genuinely held. The simultaneous actual
q-pass is matching and sends every threshold to

    F_q(u)=u                       for |u|<=q,
    F_q(u)=sign(u)(2q-|u|)          for q<|u|<=3q.

Its image lies in[-q,q]. For an original rank edge with endpoint values
u,v, define R=max(|F_q(u)|,|F_q(v)|). This is an odd positive integer.
The post-pass edges are the actual inherited edges, not independently
chosen thresholds or a fresh source.

Now execute all powers3 STRICTLY below q in descending order to1.
Every pass has its actual double/triple orders and is matching. Its
rank-edge radii never increase, and an edge can contribute to the
threshold-variation fee only when the current gap is smaller than R.
Write L3(R)=ceil(log3R), with L3(1)=0. Existing TF3's exact variation
accounting then gives

    W_coarse+cleanup <= n/2 + (1/2)sum_edges L3(R).   WD1

No alignment of global numeric residues with physical parity is used.
The entire original array may have an arbitrary two-chain interleaving.

## WD2. Only the actual outside-window population pays the long tail

Choose1<=E<=q and let B_E be the number of inherited rank edges with
R>E. Then

    2W <= n[1+L3(E)] + B_E[L3(q)-L3(E)].             WD2

An edge has R<=E precisely when BOTH its original endpoints lie in
the three windows

    [-E,E], [2q-E,2q+E], [-2q-E,-2q+E],

intersected with the actual domain[-3q,3q]. Thus the rough pass can
simultaneously collapse central, positive-offset and negative-offset
populations. The fee is about actual numerical-rank EDGES; counting
threshold points alone or weighting by exchanged rank span is not the
ordinary move count.

This explicitly broadens the positive RC/SA mechanism: a constant
affine offset is sufficient for a concentrated path, but unnecessary
for WD1--2. Irregular paths can be handled at their actual defect cost.
No bound on B_E is assumed solely from2-sortedness or a mean offset.

## WD3. A fully paid all-n check of the interface

The pure tool scratch_root_oct27_rank_window_word.py uses one fixed
baseline word: for a descending through powers2 from the largest below
N to1, take m=ceil(N/a), choose the smallest odd q>=ceil((m+1)/3),
and execute a*q then a times the descending powers3 below q.

At stage entrance the actual array is2a-sorted from the preceding
completed stage (or vacuously at the top). Within EVERY physical a-chain
the actual threshold height has |u|<=m+1<=3q. Therefore the required
3q-order is real; the rough and cleanup passes are actual matching
passes. The stage ends a-sorted. All uneven finite chain lengths are
included, with a total of N original rank edges at the stage.

This gives the valid same-input whole-word upper

    W <= (N L)/2+(1/2)sum_actual_stage_edges L3(R_edge),
    L=ceil(log2N).

All comparisons satisfy C<=W+scans and all scans are paid. The word
has O(log^2N) passes. The verifier checks exact folded paths against
literal complete insertion and stage/whole-word bounds on108ordinary
histories,504stages,23258moves. It makes NO small-defect assumption.

## WD4. Do not pursue a false small-defect theorem for this baseline word

This completed-binary baseline still has Theta(Nlog^2N) worst moves.
Here is the reason, using existing merger/barrier machinery rather than
independently summing incompatible inputs.

For one even-length merger n=2m, take t=floor(log3 q), s=3^t and
e=(s-1)/2. Give the two sorted physical chains the ordinary rankword

    B^e (AB)^(m-e) A^e.

Its entire threshold path has absolute height at most2e+1=s<=q, so
the coarse q-pass is INERT. The m-e repeated AB pairs each supply two
rank edges with absolute endpoint heights s-2,s. Through the subsequent
powers3 these become3^(t-1)-2,3^(t-1), then the analogous pair at every
lower level. Every one of the t active passes charges one successful
move per repeated AB pair by the exact TV formula. Thus

    W_merger >= (m-e)t = Omega(nlogn).

Here q=Theta(n), e<=q/2, so m-e=Omega(n). The completed even-prefix
barrier has the already-proved cost/output independence (section271):
every prescribed two-sorted suffix entry admits a prefix-maximizing
ordinary preimage. Therefore these stage lower bounds add compatibly
through the binary hierarchy, giving Omega(Nlog^2N) on dyadic N.
The standard upper gives the other direction for THIS baseline.

Literal merger runs n32..1024 confirm coarse moves0 and the displayed
same-source lower; the asymptotic proof is the explicit rankword above.
This is not an unrestricted Shellsort lower and not a stopping result.

The usable positive output is WD1--2 on actual irregular rank paths.
The next construction must share the outside-window occupation across
an interleaved history or postpone full barriers with a paid transfer.
It must not assert that this particular completed-binary baseline has
O(NlogN) window occupation, nor substitute mean heights for edge counts.
