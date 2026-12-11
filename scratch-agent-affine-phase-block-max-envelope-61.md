# A phase-block max envelope inside the old rising image

Independent anchor_61 continuation, 2026-10-11. This is a discrete counting lemma. It does not by itself close the actual multiband orbit: transferring the same block norm through the two shoulder edges remains a separate requirement.

Let a cyclic weakly unimodal vector have one rising physical path with consecutive vertices `v_0,...,v_P` and complementary falling path of length `L=d-P`. Normalize a negative pass `q` by

\[
w_j=j-(v_j-v_0)/q,\qquad E=w_P=P-R/q.
\]

Assume rising gradients lie in `[0,2q]`. Thus the rising phase steps lie in `[-1,1]`, and its image interval `I=[min w,max w]` has width less than `d`. The falling phase path joins `E` to `d`, has steps at least one, and suppose its steps are at most `2+epsilon`, with `epsilon>=0`.

Define the maximum **forward** rising-phase excursion

\[
A=\max_{i<j}(w_j-w_i)_+.
\]

For any two distinct sorted phase vertices `x<y` inside `I`, let `n` be the number of consecutive sorted circular phase gaps between them. Since `I` projects injectively to the residue circle, this count is unambiguous. Then

\[
(y-x)-n/2\le\max\{A/2,\ 2+\epsilon d/4\}.
\tag{PB1}
\]

The phase vertices here include both old rising and falling vertices, each counted once on the circle. Common endpoints of the old arms are assigned to the rising path. All count lower bounds below concern vertices strictly inside `(x,y)`.

## A unit-step crossing count

A path with steps of absolute value at most one that crosses a phase interval of length `s` has at least `ceil(s)-1 >= s-1` strict interior vertices. A monotone path with steps at most `h` has at least `s/h-1` strict interior vertices in an interval of length `s` intersected with its full image. The latter remains true when the interval is clipped at a path endpoint and only internal vertices of the full path are counted.

## Forward-passage branch

Suppose there are indices `i<j` with `w_i<=x` and `w_j>=y`. Then `y-x<=A`. The rising path alone contributes at least `ceil(y-x)-1` strict interior vertices, so `n>=ceil(y-x)`. Consequently

\[
(y-x)-n/2\le (y-x)/2\le A/2.
\tag{PB2}
\]

No endpoint discrepancy or falling-grid error appears in this branch.

## Backward-passage branch

If the forward passage does not exist, every visit of the rising path to `[y,infinity)` precedes every visit to `(-infinity,x]`. Both kinds of visit exist because `x,y` lie inside `I`. Take the last upper visit followed by the first lower visit. The intervening backward crossing gives at least `s-1` strict interior vertices, where `s=y-x`.

The rising prefix from `0` to the last upper visit and the rising suffix from the first lower visit to `E` are disjoint from that main crossing. They contribute at least `a-1` and `b-1`, respectively, when their covered interval lengths are positive, where

\[
a=(y-\max(x,0))_+,\qquad
b=(\min(y,E)-x)_+.
\]

For a zero length the valid count is zero, so retaining the weaker `a+b-2` lower is harmless.

If `E>=0`, then `a+b>=s`. Thus there are at least `2s-3` strict interior rising vertices, giving `n>=2s-2` and defect at most one. This is already below the reset branch of (PB1).

Suppose `E<0`, and let `J` be the length of `[x,y] intersect [E,0]`. Then `a+b=s-J`. The two falling phase lifts `[E,d]` and `[E-d,0]` cover `[x,y]` once outside `[E,0]` and twice inside it; their total covered length is `s+J`. The interval `I` lies inside their union: `I` contains `0,E` and has width less than `d`. Because the block width is less than `d`, the two lifts never count the same old internal falling vertex twice.

The two monotone falling lifts therefore contribute at least `(s+J)/(2+epsilon)-2` strict interior vertices. Adding the three disjoint rising portions and the internal falling vertices gives

\[
n\ge 2s-J-4+(s+J)/(2+\epsilon).
\]

Writing the last term as `(s+J)/2 - epsilon(s+J)/(2(2+epsilon))`, using `J<=s<d`, yields

\[
n\ge2s-4-\epsilon d/2,
\qquad s-n/2\le2+\epsilon d/4.
\tag{PB3}
\]

Together (PB2) and (PB3) prove (PB1).

## Affine block-deficit interpretation

In a complete negative pass, an output physical rising block corresponding to sorted phase span `s` and `n` gaps has increment `q(n-s)`. Its deficit relative to slope `q/2` is therefore `q(s-n/2)`.

If the old whole rising path obeys the cumulative block cone

\[
(Q/2)(j-i)-(v_j-v_i)\le D_{old}
\]

and `Q>=2q`, its forward excursion satisfies `A<=D_old/q`. Hence every output rising block whose two phase endpoints lie inside `I` satisfies

\[
D_{new}\le\max\{D_{old}/2,\ 2q+d\eta/4\},
\tag{PB4}
\]

where `eta=q epsilon` is the excess old falling-gradient cap above `q`. In the actual band, `eta` is controlled by the preceding positive mesh decrement. This is a max envelope, not an additive recurrence. The old-data branch has no mesh-error charge.

The existing opposite-pass core-copy geometry places the **trimmed new rising core** inside `I`. Thus (PB4) applies to all its blocks. A proof for the whole new rising path, or a compatible shoulder-adjusted block norm that the regular mesh preserves, is still needed before claiming a permanent arm floor. This note does not assume that requirement.

The independent verifier `verify_agent_affine_phase_block_max_envelope_61.py` checks (PB1) with exact integer arithmetic on arbitrary nontriangular affine windows. Its audit is reported separately. Finite checks are not a replacement for the count proof.
