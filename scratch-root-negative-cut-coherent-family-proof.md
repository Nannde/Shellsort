# A negative-cut block gate for the known coherent periodic family only

2026-10-14. Unregistered analytical follow-up after §367. No Lean
verification. The actual balanced all-input/finite-boundary upper is open.
This note explicitly reuses the coherent affine trajectory proved in §345
and the balanced pass-count parameters of §347. It is not a new schedule
or an upper over arbitrary inputs.

Subsequent result in this SAME continuation: registered §368 rejects the
uniform negative-cut T/m gate on a different actual prefix-fixed finite
triangle family. The family-specific periodic bound proved here and all
finite ledgers remain valid, but the proposed all-input gate is FALSE.
Registered §369 further converts that triangle's inversion reserve to
a super-NlogN actual-move lower for this balanced architecture. Its
comparison-target upper remains open. Do not resume this gate as if the
only missing step were proving it from the present finite evidence.

## Revised timing

The rejected gate in §367 cuts at EVERY positive dyadic anchor. Instead,
use cuts AFTER negative anchors q_j=2^(H-jK)-1 at sampled burst levels
jK, j>=1, and finally at gap1. The first conceptual scale is N=2^H;
at each nonterminal cut the new scale is m_j=q_j+1. Every actual sample,
positive anchor, negative anchor and its fee between cuts stays in the
block. A block starts just AFTER its preceding cut, so no gap is counted
twice. The final gap1 has terminal scale1 and terminal potential0.

The proposed periodic block price per physical position is

    w_B + tau_after/m_after - tau_before/m_before,           (1)

where w_B is the actual periodic move density and tau is the periodic
density of the TRUE (2,1) tail. No periodic quantity is asserted to equal
the cost of a finite restriction.

## Bound on a bounded periodic tail

If an integer lift has offsets |v_i|<=V and distinct keys, every chain
inversion at gap q has physical length lq<2V. Thus its successful-shift
density is at most floor(2V/q). Canonical complete chain sorting preserves
the offset cap V: sorting its values against the increasing reference
chain is a sup-norm nonexpansive quantile operation, equivalently each
rank cutoff stays between the two cutoffs translated by V.

Consequently a complete gap2 pass has move density <=V, its output
retains cap V, and the following gap1 pass has density <=2V. Therefore

    tau(v)<=3V.                                             (2)

This deliberately coarse estimate is sufficient. It is an upper on the
periodic tail density of this bounded lift; it does not price finite
boundary keys of an array restriction.

## One full coherent original trajectory

Let H>=64, balanced K=max{k:k*2^k<=H}, B=2^K, R=ceil(H/K), d=B/8.
Let J=floor(H/(2K)), m_j=2^(H-jK), q_j=m_j-1 for1<=j<=J. Choose a
single original ramp by the backward recurrence

    A_(J+1)=0, A_j=2q_j-A_(j+1),
    v_r=A_1*(r-(d-1)/2).

The already-proved coherent trajectory has exactly one active fold in
each of the first J cut blocks: its final q_j pass sends slope A_j to
A_(j+1), with actual periodic move density (d-1)/2. Every other gap of
the original word is inert; all later blocks after q_J are entirely
inert with zero tail. This holds for every independent choice of gaps
in the balanced sampling cells, not only the fixed seed.

Immediately AFTER cut q_j, for j<J,

    V_after<=A_(j+1)(d-1)/2<=m_(j+1)(d-1),
    tau_after/m_j<=3(d-1)/B.                               (3)

For j=J the tail is0, so the same upper remains valid.

## The actual block has enough distinct paid passes

Each active cut block includes the sampled band of its preceding burst
scale m_(j-1), with m_0=N. At these first J levels the band width is
at least 2^(H/2+K-1)>R, so all R cells yield distinct actual gaps.
At most one of them can be the previously executed negative anchor
m_(j-1)-1 and thus lie outside the open-left block. Its new final cut
q_j is strictly below the sampled band and is an additional distinct
gap. Hence the TRUE deduplicated block pass count obeys P_B>=R.

The cell gaps and anchor counts are not added independently; possible
coincidence at the preceding negative anchor is explicitly subtracted.
All remaining positive/negative anchors only increase P_B.

Dropping the nonnegative entry reserve from (1), and using (3), gives

    (block price)/P_B
      <=[(d-1)/2+3(d-1)/B]/R
      <=1/16+3/(8R)<=11/128<1/8,                           (4)

since R>=B=8d and R>=16. Every post-J block has price0. Thus a single
constant1/8 pays the revised negative-cut periodic gate on this ENTIRE
known growing family, for all H>=64 and all allowed cell choices.

This is an analytic statement on one previously constructed adversarial
family. It is stronger than merely recognizing small ratios at finitely
many coordinates, and weaker than the needed all-input gate. It shows
that fixing the timing can remove the §367 idle reprice on these orbits.

## Evidence and unresolved obligations

`scratch-root-balanced-negative-cut-normalized-tail-probe.py/json` tests
nine specified FULL original periodic histories: four hierarchical,
three coherent, and two old-prefix-distance nonlinear sources. The source
is initialized once and every actual original candidate gap is executed.

`verify_root_balanced_negative_cut_normalized_tail.py` independently
reconstructs each word and uses online lift/residue rectangle counts,
rather than the discovery affine kernel's offline dominance computation.
It imports no constructor/kernel/laboratory/old verifier. All nine whole
histories,9366actualpasses,458additional tail passes,952780online
coordinates and220exact block ledgers passed, including the exact signed
telescoping identity. The largest observed price/pass ratio is below0.263
across these nine sources, but that is not an all-input bound.

Dataset SHA256:
61ea30b27e1d50924311b04284fc5afcce5fb833730e6d021470f84834bbce56.

The analytic bound (4) concerns the coherent subfamily only and does not
follow from or purport to cover the larger finite observations. Neither
(4) nor those nine histories controls arbitrary nonlinear rank/residue
states, all divisor atoms, or the finite boundary reserve. §348's generic
4V² correction is too large on some of these saved sources; one cannot
silently transfer their periodic gate to the finite standard algorithm.
The next test must include finite actual inputs and paid boundary behavior
before promoting a revised gate to a general upper. Final unrestricted
matching bounds, and especially the move optimum, remain unresolved.
