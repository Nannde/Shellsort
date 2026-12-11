# Whole-suffix service: a real signed-history interface, and its limit

2026-10-28. Reused existing CB coupled-bank theorem, now recorded as the
main-direction consequence relevant to the deletion/refund problem. No
new all-schedule theorem is claimed. The original source is
`scratch-agent-oct27-joint-geometry-final-pass-service.md`; no old checker
is modified.

## WS1. One actual entry, arbitrary suffix

Use the CB parameter family: $q=2^K$, $D=q^2$, and declared length
$n=64K^2q^3$. Let $Phi$ be the coupled rank-coupon bank at an actual
entry after ANY fixed ordinary prefix. The prefix can be rough,
nonmatching, repeated, or contain the proposed deletion rewrites. No
fresh input is selected after seeing this entry.

Let $Q$ be ANY fixed suffix that sorts every original sample and whose
effective nonvacuous gaps are at most $G$. Its order and repetitions are
arbitrary. The established same-history bank inequality is

    Phi_entry <= [8(K-1)(2G-1)/q] E[W_Q]/n + 3/(8K).   WS1

When $G<=q/(16K)$, this gives

    E[W_Q] >= n[Phi_entry-3/(8K)].                     WS2

The expectation is over the SAME original CB input law throughout the
prefix and suffix. There is no per-pass worst-input choice and no reset
of rank labels.

## WS2. Why the bound is exact for the stated suffix class

At the suffix entry, let $I_E$ be the ordinary global inversion count of
the actual sample $E$. Every successful insertion shift at gap $g$ is an
inverted transposition whose ordinary inversion decrease is
$1+2t<=2g-1<=2G-1$. Since $Q$ ends sorted,

    I_E <= (2G-1) W_Q(E).                             WS3

The hypothetical gap-one insertion on this same entry would use exactly
$I_E$ successful shifts. It is not inserted into $Q$ and contributes no
scans or comparisons to the suffix bill. The CB coupled bank theorem
bounds its law-average by

    Phi_entry <= [8(K-1)/(nq)] E[I_E] + 3/(8K).       WS4

Equivalently, in the already normalized notation used by the source,
combining the bank estimate with WS3 gives WS1. The source theorem's
normalization is retained verbatim; this note does not replace its
coupled-rank derivation with an independent marginal estimate.

Thus WS1 is a true whole-suffix statement: it remains valid for an
arbitrary interleaving of nonmatching gaps, provided all effective gaps
are below the declared cutoff $G$.

## WS3. What this contributes to the main deletion problem

Suppose a reverse deletion leaves a suffix below the cutoff. If many
rank coupons remain at its entry, WS2 forces the retained suffix to pay
actual successful shifts. This lower-bounds ONE suffix execution, not
the signed cost difference of TWO deletion histories. The earlier draft
reversed WS4 and overstated this as direct refund control; both claims
are withdrawn. The source WS1/WS2 bounds remain unchanged.

It also confirms the correct order of quantifiers needed for the main
objective: choose the fixed word before the original input, follow one
actual prefix, and then charge the actual suffix on that same entry law.
Independent maximizers for different deleted passes would be invalid.

The theorem does NOT cover arbitrary suffixes with gaps near $q$, and it
does not control the earlier large-gap prefix that may already consume
the bank. The remaining constructive obligation is therefore concrete:
either prove that large-gap acquisition and cleanup pay the same bank,
or transfer the coupons into another monotone inventory before entering
the WS2 cutoff. The previous unsigned $X_i$ estimates and the two-move
amplification example show why this transfer cannot be assumed.

## WS4. Reproducibility and boundary

The source's fresh checker tested21 rough-prefix/final-pass instances with
11,245,948 actual final shifts and nine additional mixed suffixes with
4,886,429 shifts. It independently counted each entry inversion and
verified the pointwise $(2G-1)$ multiplier before applying the bank bound.
These are finite inequality checks; they are not substituted for the
declared CB asymptotic parameters.

WS1--2 are a useful signed-history interface for the main objective, not
its solution. The unrestricted all-schedule worst-case complexity remains
ACTIVE/OPEN.
