# Half-cover necessities and an unavoidable static-source blind spot

2026-10-14. Root alone. Analytic all-order necessities plus a method
boundary forcing a return to actual time histories. Not Lean-verified.
Reuses384 ball construction,372 held-order payment, Report13's
all-gap move-optimal representative and187's closed atoms. Those
ingredients are explicitly prior results, not newly claimed.

## What the half-cover radius really forces on ANY word

Let Q be ANY legal input-independent sorting word on N keys, support S,
arbitrary order/repetitions. Assume worst successful shifts W*<=NU,
U>=1. Fix2<=d<=N/2 and M=d-1. Impose ALL E={g in S:g>=d} in the
common residue cone, with s_g=g mod d,c_g=floor((g-1)/d). Let
q=floor(N/d)>=2,t=1+ceil(log2d), and let L be the capped cost to
reach MORE than half the residues: the(floor(d/2)+1)th smallest
directed distance from0, with infinity capped at q.

384 constructs ONE actual finite source held at ALL E and having
Inv>=qd^2L/(128t).372 pays every success at gap<=d-1. Thus

    W*>=qd^2L/[128t(2d-3)]>qdL/(256t).                 (1)

Since N<(q+1)d and q>=2, qd>2N/3 unless N is a whole period, where
qd=N. The safe necessary condition is

    L<=384t U,                                         (2)

improved to L<=256tU when d divides N. No execution cut, descending
assumption or omission of later larger gaps is used.

Set B=floor(384tU). If q>B, condition(2) implies L<q, so MORE than
d/2 residues must be reachable with total edge allowance cost<=B.
Because all imposed gaps are>=d, every nonzero residue shift has
positive integer allowance>=1; g=d contributes zero shift only.
This is a genuine weighted additive reachability necessity on the
ENTIRE support, not merely a requirement that many gaps exist.

## Exact arithmetic inventory of cheap generators

Compress equal residue shifts to their smallest allowance, a safe
equivalent reduction. Let R_B be the nonzero shifts whose costs<=B,
with r_B=|R_B|. Every residue reachable within costB has a nonnegative
count vector (n_s) satisfying sum_s c_s n_s<=B. Therefore

    #reachable residues <=
       #{n_s>=0:sum c_s n_s<=B} <=binom(B+r_B,r_B).      (3)

The first count can be computed as the cumulative coefficient of
product_(s in R_B)(1-z^c_s)^(-1) through degreeB. It counts
representations, not distinct residues; modular collisions can only
reduce actual reachability. Each retained shift is realized by a
supported gap d<g<=d(B+1), and exact multiples of d do not help.
The proposal W*<=NU consequently needs

    #weighted count vectors>d/2,
    binom(B+r_B,r_B)>d/2,                               (4)

whenever q>B. This cannot be upgraded to a cost upper just because
the generator count passes. Different thresholds impose simultaneous
necessities on ONE support, not additive source move costs.
The factorlogd and constants in this test are inherited from384's
approximation; no improvement of Poonen's comparison baseline is
claimed. The weighted residue condition can distinguish arithmetic
redundancy hidden by a raw support count.

## Complete support makes this whole static mechanism weak

Now let S={1,...,N-1}. For ANY threshold1<=M<N, any ordinary finite
input initially sorted at ALL g>M has no inversion at physical
distance>M. Its total inventory is therefore at most

    Inv(x)<=sum_(a=1)^M(N-a)=NM-M(M+1)/2.

Every lower certificate in the initial-held-large-order mechanism
uses Inv(x)/(2M-1), and hence

    Inv(x)/(2M-1)<=N                                   (5)

for every M (M=1 is immediate; M>=2 has M/(2M-1)<=1). This bound
holds for ALL ordinary input shapes, not only affine, integer-cone,
triangle or set-distance sources. Optimizing all periods, thresholds,
characters, residues and shapes of this SAME mechanism, then taking
MAX, still cannot exceedN on complete support. Different sources
cannot be summed without a new common-time construction.

The result is a ceiling on THIS particular inversion/success-span
certificate, not on actual word movement. A source held at large
orders could still execute far more work than its generic inversion
payment predicts. Such a stronger actual history argument is exactly
outside the blind mechanism described by(5).

## The same support really can cost quadratic moves

Take N=2H (or pad a sorted final singleton) and the actual ordinary
input A_H=(1,3,...,2H-1,0,2,...,2H-2). Execute the FULL descending
word N-1,N-2,...,1. All gaps>H are inert.187's exact closed-atom
identity at gap h on A_h is

    W_h(A_h)=h,
    F_h(A_h)= singleton directsum (A_(h-1)+1) directsum singleton.

No cross-block inversions exist, so the next h-1 gap acts only on
the remaining atom. On ONE genuine whole input,

    W_desc(A_H)=sum_(h=1)^H h=H(H+1)/2=Theta(N^2).      (6)

Each successful exchange swaps adjacent numeric ranks and removes
just one ordinary inversion. The success budget cannot be inferred
from a single initial maximum gap; it is the time-ordered shrinkage
of successive actual protected atoms that forces this cost.

Equation(6) is an application of187, not a new claim to have found the
descending all-gap counterexample (also known in169). Here it is used
to prove that full knowledge of static support capacity still misses
large REAL history costs, even on an architecture with no sparse
inventory or phase-diversity escape left.

## Why this blind spot matters for the UNIVERSAL move optimum

Report13 proves that adding any missing gap immediately before the
final gap1 cannot increase moves on any input: one complete pass
cost plus its remaining ordinary inversions is at most the entry
inversions. Existing orders are preserved, so repeated gaps are
move-inert and can be deleted. Thus, for each finite N, a global
worst-move optimum has a representative executing EVERY gap exactly
once, with1 last. This is a move-only statement; its scans are quadratic.

Hence a universal super-NlogN move lower MUST cover complete-support
words. By(5), it cannot be obtained solely by maximizing this initial
held-large-order inversion/success-span mechanism. This limitation
applies even with an exact optimizer of ALL its finite input sources.
It does not exclude the final superlinear lower, or exclude dynamic
rank inventories, prefix-fixed cut certificates with real later maxima,
closed atoms, or history-dependent potential budgets.

For a possible positive move construction, complete-support orders
are legitimate candidates; their scanning cost prevents them from
being comparison or average-TOTALtime candidates. The goal remains
separate for successful shifts and comparisons. For the main movement
question the next indispensable issue is the ORDER of the full support,
and one common input's traffic across that order.

## Concrete next test, with no theorem claimed in advance

A natural input-independent ordering to investigate is descending
dyadic bands, but an arbitrary permutation of the gaps WITHIN each
band. It retains all gaps and pays their scans, while avoiding the
unit-step running-minimum decrease that makes(6) quadratic. A random
band permutation samples ONE common word before inputs; it is not
an adaptive gap chosen from the current array. A finite exact test
can maximize actual whole-word moves over all input permutations and
compare band orders; it must not use only static source certificates.

No all-N upper, exponential risk budget, derandomization or average
input result is asserted for this order family here. The user's
secondary uniform-input average TOTAL O(NlogN) problem is not answered
by a full-support word: EVERY input already pays sum_g(N-g)=N(N-1)/2
comparisons. The randomized-word experiment concerns main MOVE costs.

## Independent verification scope

The verifier checks half-cover costs and weighted count vectors with
integer residue reachability, exact finite source inventories and
their actual payment, exhausts held-large-order finite permutations
at small N to verify(5), and runs the literal full descending atom
histories with adjacent-rank success checks. It does not import old
constructors, kernels or verifiers. All-order/infinite-family scope
comes from the analytic proofs, not a finite observation extrapolation.

Completed independent proof audit:576 weighted count-vector checks,
56 uniform-generator bounds,632 exact half-cover reachability cases
and3348 necessary-constant checks. On all permutations through N=8,
84238 held-large/threshold instances meet the complete-support ceiling.
There are128 literal descending full-support atom histories through
N=256,16384 complete passes and357760 actual adjacent-numeric-rank
shifts, totaling1583072 comparisons. The quadratic histories explicitly
reuse187's all-H structure; no newly claimed discovery of that example.

The subsequent UNREGISTERED exact band-order laboratory completed118
words across N=2,...,9 and19417256 literal whole histories (ALL inputs
and ALL orders in that band family). The independent Python check
fully cross-exhausts63656 histories through N=7, then checks ALL118
reported worst witnesses and3072 sampled histories at N=8,9. These
scopes are separate: Python samples are not called another exhaustive
upper proof. The C++ enumeration is complete at the bounded N only.
