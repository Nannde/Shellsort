# Exact (2,1) tail and a closed growing attainer

2026-10-10. Independent scratch; shared manuscript unchanged.

## Exact tail identification

For any permutation x, let `y=F_2x`, and let `R=kappa_2(x)` be actual
gap-2 insertion moves. Both parity chains of y are sorted, so all its
ordinary inversions lie between the two parity chains. If `x_i` counts
odd-chain tokens of smaller rank than even-chain token i, their physical
predecessor count is i. Thus the ordinary inversion count is

\[
 S=\sum_i|x_i-i|.
\]

The even token's rank minus its physical position is `x_i-i`, so its
absolute displacement counts precisely those cross inversions. The odd
tokens' absolute displacements count the same inverted pairs once again.
Consequently

\[
 \boxed{\operatorname{Inv}(y)=F(y)/2=S,\qquad
        \kappa_2(x)+\kappa_1(y)=R+S.}                 \tag{1}
\]

This is the actual complete `(2,1)` tail cost, rather than a conservative
terminal proxy. Ordinary gap-1 insertion has exactly one move per
ordinary inversion.

For the actual sorted-prefix history of gaps `(2k+1,2k)` at `D=4k`, every
compatible assignment makes both prefix passes no-ops. Therefore on
this history class the entire actual four-gap word

\[
 (2k+1,2k,2,1)
\]

has move cost exactly `R+S`. The quadratic deficit theorem in
`scratch-agent-growing-partial-pair-joint-gain-61.md`, with alpha=1,
is accordingly a strict gain for the actual complete conditional tail.
It does not include the possibly nonzero prefix costs on arbitrary
inputs outside this observed history class.

## Analytic attainer for the finite exact-value conjecture

For every `k>=1`, give tokens their ranks according to this explicit word:

```
odd first-layer tokens: 2k-1,2k-3,...,1;
for a=k-1,k-2,...,0: append 2a, 2k+2a+1;
even second-layer tokens: 4k-2,4k-4,...,2k.
```

The actual observed arcs are `r<r+2k` and `r<r+2k+1` when the latter
endpoint exists. Each odd first-layer token precedes every second-layer
token. Each even first-layer token precedes its own even second-layer
token and immediately precedes its required odd second-layer successor.
Thus every observed arc is satisfied and both prefix passes are no-ops.

In either parity chain all first-layer tokens occur in decreasing list
index, followed by all second-layer tokens in decreasing list index.
Every pair of its known two-token lists therefore contributes exactly
two inversions. This gives

\[
 R=4\binom{k}{2}=2k(k-1).                             \tag{2}
\]

The parity rank word is `O^k (EO)^k E^k`. The predecessor counts of
the postpass even tokens are

\[
 x_i=\min(2k,k+i),\qquad0\le i<2k.
\]

All are above the physical diagonal, so

\[
 S=\sum_{i=0}^{2k-1}(x_i-i)=\frac{3k^2+k}{2}.         \tag{3}
\]

Its exact complete four-gap move count is therefore

\[
 \boxed{R+S=\frac{7k^2-3k}{2}.}                      \tag{4}
\]

This proves the proposed quadratic formula as a lower bound for every
k, with an explicit polynomial-time rank construction. It requires no
rank-grid optimization. In particular, it proves the actual global
four-gap worst case is at least `(7/32)D squared-O(D)`; the prefix
costs on this witness are zero.

## The still-open matching upper

The previous finite diagnostics through `k=6` agree with equality in
(4), but that equality is not proved here for all k. A sufficient
matching upper certificate would be

\[
 S\le d+\frac{k(k+3)}2,
 \qquad d=3k(k-1)-R.                                \tag{5}
\]

Its equivalent form is precisely `R+S<=(7k squared-3k)/2`.
The general partial-pair/height inequality gives a weaker square-root
tradeoff and does not imply (5). The current polynomial interfaces are
the history-corridor boundary compression for a fixed routing and the
exact marked-cut budget. To close (5), their coefficients must be
combined under the common parity routing; optimizing each independently
would erase the needed deficit.

Restricting to R-maximizing local blocks is also insufficient for the
exact value. Those restrictions do admit a polynomial two-chain corridor,
but they discard the attainer (2), whose reward loss is `k(k-1)`.
The useful upper must price that loss against the terminal area as in (5).
At present this is the precise open status. The partial-pair cut bound
counts an overlapping pair once, while terminal area sums occupation
over thresholds; its square-root estimate loses the placement and
lifetime information needed for coefficient matching. A prospective
linear charging proof would inject terminal inversion pairs beyond
`k(k+3)/2` into local pair deficits, preserving their once-only capacity.
No such injection or sufficient polynomial joint-flow certificate is
proved in this note. The closed lower construction and exact tail
identity stand independently of that missing upper.

## Verification

`verify_agent_exact_two_one_tail_61.py` constructs the word for arbitrary
k, checks all actual prefix arcs and both no-op pass replays, verifies
(2)--(4), and runs the final gap-1 pass to identify the exact actual tail.
It also checks (1) on random permutations without imposing the prefix
history. No exponential rank-grid scan is used.

The run passed the explicit construction for `k=1,...,200`, including all
actual prefix arcs, both no-op replays, and the literal final gap-1 pass.
It also passed 1,280 arbitrary permutations of lengths 1 through 64 for
the exact tail identity. Root independently ran the verifier successfully.
The earlier `k<=6` full-grid backtraces were used only to recognize the
closed word, and were not extended to larger k.
