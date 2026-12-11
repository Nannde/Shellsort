# Independent audit of weighted-band spectral upper

The weighted interface has `Z_b<=2`, `w_k=2^{-k}/((k+1)^2 Z_b)`, and `t=2 sqrt(ln ln m)`. For `k<=b=floor(t/(4 ln 2))`,

```
ln(1/w_k) <= ln 2 + k ln 2 + 2 ln(b+1) <= t/2,
```

so a weighted energy below `delta=e^{-t}` forces every first-band energy below `e^{-t/2}`. The low-order Hoeffding estimate, high-order `15r/16` small-draw estimate, and independent band product produce fixed-character failure `exp(-2L/ln 2)`; union over the `m` characters gives `m^{1-2/ln 2}`, summable over dyadic bases. The finite-N construction therefore needs only a positive-probability joint event: fix lower bands beyond a sufficiently large cutoff, union-bound the summable spectral and AL3 tails, and lexicographically choose a finite tuple.

For arbitrary physical `N`, complete windows are classified by `2^{b(m)+1}m<=N`; missing near-top windows have `u<=b_N` and the stated geometric naive sum. Top `q>=N/2` chains have at most four entries; their total capacity is `O(N)` per pass. The triple margin in the AL3 retention argument is positive for `M>=256`; direct integer checks agree with the displayed `M/8-1` lower margin.

The weighted Dirichlet obstruction is consistent: simultaneous pigeonholing over `R=O(KL/ln L)` first-band coordinates gives the first-weight energy `O(exp(-2L/R))`, while the tail is `O(2^{-K})`; with `K~sqrt(ln L/(8 ln 2))`, both terms are `exp(-Theta(sqrt(ln L)))`. This rules out a constant gap for this weighted interface, not for arbitrary full-prefix amortization.
