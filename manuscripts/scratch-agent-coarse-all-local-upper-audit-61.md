# Audit of the coarse all-local actual-move upper

This note checks the proposed semigroup argument for the descending all-local
word. It applies as stated when `N=2^A` (or whenever the selected top bands
guarantee the two gaps below). It is an upper on successful moves on each
actual input, not on failed comparisons.

## Prefix semigroup implication

After every complete gap pass in the prefix, the current word is `h`-sorted
for that gap `h`. If `s=h_1+...+h_t` is a sum of earlier gaps and
`i+s<N`, chaining the inequalities along positions
`i, i+h_1, ..., i+s` shows `x_i<x_{i+s}`. Therefore an inverted pair in a
current `q`-chain with lag `ell*q` must have `ell*q` outside the earlier
additive semigroup.

For `q<N/4`, let `H` be the least power of two strictly larger than `q+1`.
For `N=2^A`, `H<=4q` and `H<=N/2`. The all-local word contains both `H-1` and
`H` in the earlier prefix: for `H<256` this follows from the base block
`1,...,255`; for `H>=256`, `H-1` is `M-1` in `T_H`, while `H` is `M/2` in
`T_{2H}`. (At `H=256`, `H-1` is in the base block and `H` is in `T_{512}`.)
Thus the prefix semigroup contains `⟨H,H-1⟩`.

The exact conductor of this two-generator semigroup is
`(H-1)(H-2)`. It is enough to use the looser threshold `H(H-1)`: every
integer at least this threshold is representable. Consequently any inverted
pair has

```
  ell*q < H*(H-1) <= 16*q^2,   hence ell < 16*q.
```

This is a physical/chain-span statement. It is not a bound on the difference
between the two rank values, which can be as large as `N-1`.

For each left endpoint there are at most `16q` admissible right offsets, so
the number of inverted pairs (and therefore successful insertion moves) in
the complete `q` pass satisfies `w_q <= 16*N*q`. It is incorrect to justify
this by saying that there are at most `N` inverted pairs; there can be
`Theta(N*q)` such pairs.

For any `q`, partition positions into residue chains. Each chain has at most
`N/q+1 <= 2N/q` elements, so its inversion count is at most
`n_r^2/2`. Summing gives `w_q <= N^2/q` (for `q<=N`).

## Dyadic summation

In the all-local word, the band `[2^j,2^{j+1})` has at most
`O((j+1)/log(j+1))` distinct gaps for large `j`; the finitely many gaps below
256 contribute only `O(N)`. Split at `J=floor(log_2 N/2)`. For `j<=J`, sum
`16Nq` over each band; for `j>J`, sum `N^2/q`. Geometric domination gives

```
  sum_{j<=J} O(N*2^j*j/log j)
  + sum_{j>J} O(N^2*2^{-j}*j/log j)
  = O(N^(3/2) * log N/log log N).
```

The word has only distinct gaps, so this sum counts actual passes, not failed
comparison opportunities. It is a coarse source-specific upper and makes no
claim of tightness or universality over other schedules.

## Boundary warning

For arbitrary non-power-of-two `N`, `H<=N/2` and availability of `T_{2H}`
can fail near the top boundary (e.g. `N=509,q=127,H=256`, where `2H>N`).
Either state the result for powers of two, add a top-band construction, or
handle the residual `q` range separately. Tiny examples also fail the raw
inequality (`N=13,q=3,H=8`).
