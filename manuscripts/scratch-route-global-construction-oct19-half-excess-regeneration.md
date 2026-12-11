# Exact-lag total variation and half-excess regeneration

2026-10-19. Joint continuation with root. The real-threshold extension
below completes a useful actual-fee consequence of frozen section504;
no frozen source or verifier is changed. This is not a new Shellsort
complexity order. The remaining work is to share the actual foreign
budget across the pruned TG word and its thin histories.

For an ordinary distinct-rank permutation x of length N, define

    L_(ell,r)(x) = sum_(i+ell<N) (x_i-x_(i+ell)-r)_+,
    H_(d,r)(x)   = sum_(k>=1) L_(kd,r)(x).

The section504 complete-pass monotonicity holds for EVERY REAL r,
including negative r:

    L_(ell,r)(F_g x) <= L_(ell,r)(x),
    H_(d,r)(F_g x)   <= H_(d,r)(x).                 (HV1)

## The real-threshold proof, including its boundary

For a<=b and c<=e the shifted-hinge Monge defect is

    (a-e-r)_+ + (b-c-r)_+
        - (a-c-r)_+ - (b-e-r)_+
      = length([a,b] intersect [c+r,e+r]) >= 0.     (HV2)

This identity has no sign restriction on r. Consequently two vectors
paired in the same index order cannot increase their total cost when
both are sorted increasingly in their common index classes.

To transfer this to a finite ordinary gap pass, choose an integer
M>N+|r| and use only the proof extension

    X_(i+N)=X_i+M,       X_i=x_i for 0<=i<N.

It is rank separated, not a cyclic identification of keys. Every
complete g-chain sort on a growing window acts blockwise in its bulk:
the ranks of an earlier block are all smaller than the ranks of a
later block. Within each block its output is precisely the ordinary
F_g x with the corresponding rank offset. Apply HV2 to X_i and its
shifted vector X_(i+ell), sorting both on the SAME g-index classes.
The second sorted vector equals the shift of the first in the bulk.

At the two ends the disagreement is confined to a fixed number of
partial blocks, depending on N,g,ell. Their paired rank differences
are bounded in terms of N,g,ell,M and r, independently of the number
of full blocks: the two sorted vectors have the same index-class
lengths and their truncated block boundaries differ by only the fixed
shift ell. Thus their cost discrepancy is O_(N,g,ell,M,r)(1).

A forward pair crossing rank-separated blocks has rank difference at
most N-1-M, and its shifted hinge is zero because M>N+|r|. Hence each
full block contributes EXACTLY the finite ordinary L_(ell,r), with
only a fixed boundary error. Divide the Monge inequality by the number
of full blocks and let it grow. This proves HV1 for real r. Summing
the finite collection of nonzero exact physical lags proves H as well.

There is no extra actual pass, key padding or new source input in the
algorithm. The extension is only a proof of the inequality on the
original ordinary array.

An important endpoint detail is that during the two-vector comparison
the same original key can be paired with itself. Its cost is the TRUE
hinge (0-r)_+. In particular this is 1 at r=-1. One must not replace
the hinge by an inversion fee that artificially assigns cost0 at equal
keys. At the final finite original nonzero-lag pairs the keys ARE
distinct, so the following integer-rank identities hold without ties.

## Two monotone clocks give a factor-one-half actual birth fee

Fix either one exact lag ell or one divisor frame d. Write I for its
ordinary unweighted inversion inventory, and S for its total GLOBAL
numeric rank span. On distinct integer ranks,

    H_0 = S,       H_1 = S-I,       H_(-1) = S+I,   (HV3)

with L in place of H for an exact lag. At any COMPLETE ordinary pass,
put D=I_before-I_after and s=S_before-S_after. HV1 at1 and-1 gives

    s-D >= 0,       s+D >= 0,       |D|<=s.          (HV4)

These are actual finite-state inequalities, not expected values. If
b=(I_after-I_before)_+ is the amount of unweighted inventory born,

    2 b <= (S-I)_before-(S-I)_after.                (HV5)

Similarly twice the amount of inventory death is at most the drop of
S+I. For ONE arbitrary complete-pass word, repetitions allowed,

    sum_t |I_(t+1)-I_t| <= S_entry-S_exit,
    sum_t (I_(t+1)-I_t)_+
        <= [(S-I)_entry-(S-I)_exit]/2.              (HV6)

Thus the actual SAME-frame rank excess pays all repeated unweighted
regeneration, with factor1/2 rather than the factor1 from the one-sided
clock decomposition in504.4. For a divisor frame d, passes with d|g
cannot increase I_d. Its entire birth bill may therefore be charged
only to the real H_(d,1) decreases at nondivisor passes. The exact-lag
version of HV6 does not need that additional divisor assertion.

If the whole word sorts, I_exit=S_exit=0 and the cumulative birth is
at most (S_entry-I_entry)/2. The constants do not grow with the number
of passes, the number of bands or B. Any fixed nonnegative weighted
combination of these actual accounts also telescopes once. It is not
permitted to replace their common entry by fresh worst sources.

## Sharpness and the precise remaining obstacle

Take the ordinary N6 input x=(2,0,3,4,5,1), actual gap g=3, and frame
d=2. The complete pass gives y=(2,0,1,4,5,3). Its frame inventory is

    I_d(x)=1, S_d(x)=3;       I_d(y)=2, S_d(y)=2.

One unit of inventory is really born while global rank excess falls
from2 to0. HV5 is equality, so factor1/2 is sharp even for this genuine
fundamental pass (2g and3g are vacuous). Both arrays already hold4 and6;
their d-chain inversions have COMPRESSED local span1. Hence their local
compressed rank excess is zero before AND after, despite a real birth.

This calibration is relevant to TG: an own matching-chain unit action
can be regenerated by a foreign actual pass, and its payment must retain
the global excess/acquisition account. HV6 cannot turn global ranks into
local compressed ranks for free. Its S_entry may be quadratic or worse
after summing frames, so HV6 alone is not an all-N o(N log^2 N) upper.
Pruning isolates the long support and NW1 pays a shallow thin class;
sharing the remaining global excess/inside refund across the dense core
is still required, and research continues on that actual quantity.

## Connection with the new common span bank

The subsequent joint derivation with root is recorded in
`scratch-root-oct19-binary-constant-critical-bank.md`, BC1--BC7. It
reserves half the critical fractional negative capacity, then uses a
separate globally fresh sparse-F cover. For a binary string with r
adjacent10 descents, D_h<=hr and Inv>=r(r+1)/2 force its signed critical
kernel potential <=A r-a r^2<=constant. Exact coarea over the ACTUAL
rank thresholds consequently proves

    sum_(i<j) K(j-i) (x_i-x_j)_+ <= C N.            (HV7)

This includes critical divisor-frame weight d. It is substantially
stronger than summing N separate O(N) capacities and brings GLOBAL
rank-span fees into one linear initial bank. HV6 is therefore relevant
to a common bank with a genuinely small initial upper capacity.

The remaining issue is signed production: HV6 gives nonnegative
same-lag depletion, whereas HV7 has both positive and negative K.
Multiplying HV6 by a negative coefficient reverses its inequality.
Two separate signed upper capacities also cannot be subtracted to
create a capacity for signed rank excess. The exact foreign history
and its negative inventory must remain coupled. No new asymptotic
upper follows until that coupling is bounded.
