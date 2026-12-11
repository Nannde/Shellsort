# Actual cross-runner traffic and complete-pass coarse-energy increases

2026-10-28. Continuation of DC, using the SAME mixed periodic histories.
This identifies the exact charges after the conserved-prefix cutoff and
refutes treating the coarse banks as globally monotone. It does not prove
the missing diagonal move lower or solve unrestricted Shellsort.

## DT1. One real exchange changes runner means by its raw key span

Let the current affine period be R, take D=2^s|R and L=R/D, and define

    mu_c=(1/L)sum_(i=c modD in one period)v_i,
    B_s=L sum_c mu_c².

Consider one successful matching exchange at physical i,i+g, with raw
key span d=X(i)-X(i+g)>0. The displacement changes are exactly -d at i
and+d at i+g, with the second coordinate understood periodically. If
a=i modD and b=(i+g) modD differ, the exact updates are

    mu_a'=mu_a-d/L, mu_b'=mu_b+d/L,
    B_s'-B_s=2d(mu_b-mu_a)+2d²/L.                   (DT1)

All other means stay fixed. If a=b, every mean and B_s stay fixed.
The values mu_a,mu_b,d are the ACTUAL pre-exchange values. Simultaneous
matching edges may share a runner residue even though their physical
endpoints are disjoint; to sum DT1, update means chronologically or
include the cross terms in their aggregate increments. Using entry
means for every micro-exchange would in general be incorrect.

For the dyadic hierarchy, if g=2^a times an odd integer, precisely the
levels s>a can change. This is an exact restriction on which scales the
move affects, but it is not a unique scale assignment: the same move
can change several finer levels. DC8's orthogonal energy decomposition
does not turn those temporal changes into disjoint payments.

## DT2. Exact traffic identity and a valid whole-history lower

At level s, define the chronological L1 mean traffic by

    V_s=(L/2)sum_(actual moves)sum_c |mu_c'-mu_c|.

DT1 proves the exact identity

    V_s=sum_(moves with D not dividing g) d.         (DT2)

For a complete zero-charge affine history ending at the identity,
the triangle inequality yields the valid same-original lower

    sum_(moves with D not dividing g)d
       >=(L/2)sum_c |mu_c(initial)|.                (DT3)

For our rectangular original the right side is explicit by DC5:

    (R/(2D)) sum_c |v_(s,k)(c)|.

This is a RAW KEY-SPAN lower, not a successful-move lower. A single
move with large d can supply much of it. Even after choosing fixed
nonnegative weights w_s, the correct combined inequality is

    sum_s w_s (R/2^(s+1))sum_c |mu_c(initial)|
       <=sum_actual_moves d * sum_(s>valuation2(g)) w_s. (DT4)

The right side makes both potential losses visible: the key-span factor
d and overlapping scales. Removing either requires an additional proven
bound or a different charging scheme. Neither is supplied by initial
charge conservation or by the matching property alone.

## DT3. Coarse energy can increase at a COMPLETE pass boundary

On the actual R16,k4 rectangular source, run the exact mixed priority
word with cores1,5,11. Immediately before the gap108 pass, its displacement
vector is

    (210,130,52,-28,-104,104,120,72,
     0,-80,-160,-240,100,20,-58,-138).

The complete pass makes4 successful exchanges, each with raw span2,
and leaves

    (208,128,50,-30,-104,104,120,72,
     0,-80,-160,-240,102,22,-56,-136).

For D8,L2, the coarse energies at these TWO COMPLETE CHECKPOINTS are

    B_3(before)=76840, B_3(after)=77320.              (DT5)

Thus B_3 increases by480 while ordinary sorting proceeds. The full raw
quadratic energy drops by4*(2*108*2)=1728. The internal term of DC6
therefore drops by2208, supplying both the total drop and the increase
in the coarse term. There is no contradiction with DC: its conservation
applies when active gaps are D-multiples, whereas108 is not divisible8.

This witness is reached from the explicit original through its actual
full higher-priority prefix. Its JSON saves all earlier gaps, entry,
exit and fees. It is not an arbitrary reachable-state relaxation and
does not rely on an intermediate insertion state whose old orders fail.
The increase at complete endpoints already disproves a claimed global
monotonicity of these banks on this candidate.

## DT4. The exact temporal ledger must include energy increases

For complete checkpoints let Gain_s be the sum of positive B_s changes,
and Loss_s the sum of the negatives with sign reversed. At final identity,

    Loss_s-Gain_s=B_s(initial).                      (DT6)

Gain_s need not vanish, by DT5. This equation itself does not say that
Gain_s increases the number of moves: each contribution still has the
span-dependent expression DT1. It shows exactly what a proof using
'initial stock consumed once' would omit.

The conclusion is limited. It excludes monotone-bank accounting and
unweighted interpretation of DT3, not every multiscale transport proof.
A successful argument must either assign disjoint actual move labels
and control their key spans, or prove a sufficient bound on this same
history's signed replenishment. The previously recorded canonical
rank/residue labels may be an interface, but their occupation bound
cannot be assumed from the labels' existence.

## DT5. Verification and scope

The independent checker runs6 complete periodic originals,1544 actual
successful exchanges,8236 exact exchange/scale update checks and2393
complete-pass scale checks. For25 complete original/scale pairs it
verifies DT2--3 and the exact Gain/Loss telescope DT6. All pass. The
gap108 counterexample is independently replayed from its saved original
through the full preceding priority requests, not initialized at its
expensive entry state.

The audit concerns affine raw labels. Its mean energies are not asserted
equal to those of finite rank-compressed arrays. The actual moves can be
transferred by RF only after a useful periodic move bound has been proved.
No such new uniform bound is established here; CT's diagonal obligation
and the active all-schedule objective remain unresolved.
