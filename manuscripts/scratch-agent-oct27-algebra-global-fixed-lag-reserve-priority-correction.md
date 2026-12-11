# Existing fixed-lag monotonicity corrects the GS recharge wording

2026-10-27. Priority and scope correction, not a new theorem.

The stock in GS is exactly the ordinary fixed-lag hinge

    M_q(x)=sum_(i+q<N)(x_i-x_(i+q))_+ = L_q(x).

Its nonincrease under EVERY complete gap-sort is already established in
the registered sections503/504 and restated in section517.1 of
`scratch-root-dense-band-digit-drift.md`, section1. The proof is the
existing Monge rearrangement applied to the ordinary array and its
aligned shift. It is not a new consequence discovered by this agent.

Consequently the two statements in
`scratch-root-oct27-shared-reserve-punctured-acquisition.md` saying that
an intervening arbitrary complete pass can replenish this SAME M_q are
incorrect. With q fixed, arbitrary intervening complete passes cannot
recharge M_q. They only consume additional nonnegative stock. Thus the
strict GS inequality W_g<=M_q(before)-M_q(after), whenever its genuine
cross-order premises hold, can be summed over ANY selected collection
of such passes in the full history; all other complete passes can be
dropped by monotonicity. The same fixed q can be used again later
without purchasing a fresh copy of its initial reserve.

This strengthens the bookkeeping scope, not the numerical initial
bound: M_q can still be quadratic on a true 2q-held input, as the GS
four-block example proves. Changing q is also a genuinely different
stock and has no automatic free transfer. Sections519 and ML remain
the authoritative already proved random-word and finite-law results;
this correction does not close the deterministic worst-case fee.

No old verifier or registered source is rerun or changed here. The
informal new enumeration was only a diagnostic that led back to the
existing registered theorem, and is not presented as a fresh result.

## IR. Interleaved fixed-center reserve theorem

Fix an actual original input, a complete insertion word, a center q>0,
and any checkpoint t0. Choose any subsequent pass indices J such that,
at each chosen pass with gap g_j, 0<q<g_j and both g_j-q,g_j+q are
genuinely held before that pass. GS2 gives

    W_j <= M_q(x_j)-M_q(x_(j+1))  for j in J.

All unselected complete passes also have nonnegative M_q drop by the
old section503/504/517.1 theorem. Therefore, at every later final time T,

    sum_(j in J, t0<=j<T) W_j + M_q(x_T) <= M_q(x_t0).  (IR1)

The set J need not be contiguous. No 2q premise is needed just to state
IR1: its selected-pass cross-orders already imply 2g_j, and hence the
GS analytical-round proof applies. If a terminal q-pass is to be priced
from the remaining reserve using DA1, its real entry must additionally
hold 2q. The same history and same center q are used throughout.

Moves of unselected passes are not omitted from the SORTER price; they
must be paid by another legitimate term. Actual scans and comparisons
of every selected or unselected pass remain literal. IR1 is therefore
a reusable joint subledger, rather than a full sorting-cost bound.
