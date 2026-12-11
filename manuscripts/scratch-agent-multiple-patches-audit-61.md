# Independent red-team audit of multiple spectral patches

2026-10-10. Audited `scratch-agent-multiple-spectral-patches-61.md`; no shared
main-text changes. No mathematical error found in its stated upper,
fixed-n matched lower, visibility-count lower, prime skeleton, or growing-n
overhead claim. The following records the scope and boundary checks.

## Actual upper and fixed-n lower

The disjoint-band hypothesis guarantees patch i is entirely below the
completed preceding patch, so preservation plus footrule monotonicity really
supplies the stated incoming `O(D M_{i-1})` budget. Hibbard bridges may be
interleaved with a patch; bounding the entire interval from the preceding
completion by the same incoming budget is valid and does not double-charge
actual moves. Overcounting a bounded number of gaps in an upper is harmless.

For post-final Hibbard target `h<M_last<=D/5`, both preceding generators
`2h+1` and `4h+3` are legal and retained. Their conductor
`8h^2+4h` makes eligible inversion lags at most `8h+3`, giving the stated
`D(8h+3)` cap. The split at `sqrt(M_last)` is valid also when it falls below
the retained minimum p0: then all retained terms use the other side and the
geometric sum remains bounded by the same expression. The digit/tail entry
uses the retained p0 and `2p0+1`, as in main §123.

For fixed n, all scale and logarithmic balancing identities are exact. The
target p chosen below `sqrt(M_last/2)` has block length `p^2<M_last`; every
patch gap has no internal block edge, every cross-block rank pair is in
correct order, and the old §97 witness is fixed by earlier Hibbard gaps.
Thus this is a same-input actual lower, not an inference from upper caps.
`M_last/p0^2 -> infinity` ensures the target is retained. Copying the blocks
and using `floor(D/p^2)>=D/(2p^2)` gives the stated constant lower. All fixed-n
constants can depend on n; they are not uniform growing-n theorems.

## Visibility frontier and safe square-root prime cover

For a target `p=2^k-1`, a band capable of touching the protected block must
have `M<p^2` and `2M>p`. Relaxing to `y/2<k<y+2` is safe. If a new interval
covers the next uncovered integer `F+1`, then `y<2(F+1)` and its upper
covered frontier is less than `2F+4`. Greedy ordering can skip intervals that
do not touch this next integer; they cannot advance the contiguous frontier.
The safe recurrence gives

`F_n<=2^n(k0+3)-4`,

which proves the claimed Omega(loglog D) necessary patch count. This does
not sum lower witnesses or require simultaneous realization at all targets.

The prime skeleton uses the safe lower target exponent
`k>=ceil(K/2)+1`. In particular, when K is even, using just `k=K/2` would
be wrong because `(2^(K/2)-1)^2<2^K`. The extra 1 in the current note avoids
that problem: its inequality `2^K<(2^k-1)^2` holds for all stated k.
Bertrand supplies a prime strictly between `2^(K-1)` and `2^K` for the large
exponents in question.

Consecutive upper exponents `K_next=ceil(K/2)` abut the next target window
with no missing integer. At the last patch, `K_last>=k0`, so
`M_last>2^(k0-1)>4096 K_budget L`. Meanwhile p0 is at most `2L-1` by its
§108 definition, hence `M_last>2p0` with ample room. All bands are disjoint
for sufficiently large D: `2M_next<2^(K_next+1)<=2^(K-1)<M_current` once
K is at least 4. The top prime is below `sqrt(D)+1`, eventually below D/5.

The skeleton is only a visibility cover. Its degree sum is O(L), but that
does not imply a cheap actual patch orbit or near-linear full schedule.

## Growing-n baseline comparisons

For the continued balanced optimizer with `n=o(L/log L)`, adjacent log scale
separation is `(ln D-2 ln ln D)/(n+2)`, which tends to infinity faster than
`ln L`. Constant-factor prime choices therefore preserve band disjointness,
and `M0=o(D)`. The sum of log scales is Theta(nL), with all scales sufficiently
large to use Report74's Theta(log M_i) cardinalities.

Deduplication against Hibbard gaps cannot destroy this lower: a factor-two
band contains at most a bounded number of Hibbard gaps, so at most O(n)
patch comparisons are removed, against Theta(nL) remaining patch gaps.
Disjoint bands have no interpatch collisions. Since every such gap is below
D/2, standard linear insertion has at least `D-h>D/2` comparisons even with
zero swaps. Mandatory overhead is therefore Omega(D n L).

This overhead statement is correct for that scale architecture and range
of n. The note correctly does not transfer it to all spectral-patch
architectures; the halving-log skeleton has sum of scale logs O(L) instead.

## Independent diagnostics

An inline exact-rational check verified the power and log balancing identities
for n=1,...,40. An independent exact-integer loop verified safe square
inequalities, contiguous integer coverage, and
`sum K_i<=2K0+number_of_patches` for lower exponents 4,...,39 and upper
exponents from the lower through 299: 10,026 cases, all passed. This differs
from the originating note's chosen 9,252-case range and is an additional
check, not a disputed count. No finite diagnostic substitutes for the
size-independent proofs above.
