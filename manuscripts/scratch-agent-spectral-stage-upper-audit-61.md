# Independent audit of the spectral-height stage upper

The deterministic interface in `scratch-agent-spectral-stage-upper-61.md` checks out. If the old prefix contains `m` and gaps `m+a_j`, every old-prefix ideal has residue heights satisfying

```
ell_(r+a_j mod m) <= ell_r + 1 + 1_{r+a_j >= m} <= ell_r+2.
```

The predecessor used in this contradiction is always inside the finite array, including unaligned top cutoffs. Summing one-sided increments over residues gives zero, so positive and negative parts are each at most `2m`; the translated edge L1 norm is at most `4m`.

For the symmetric residue walk, the indicator Rayleigh calculation gives `lambda <= 2h`, where `h` is translated conductance. Discrete coarea around a median gives centered height L1 at most `8m/lambda`. Comparing each rank-threshold ideal with the physical prefix gives `2 E_t <= 8m/lambda + m`; summing the exact footrule coarea identity yields

```
F(x) <= N*m*(8/lambda + 1).
```

On a complete `q` pass, chain inversion count is at most the relative footrule. Physical endpoint displacement is at most `F(x)+F(y)`, and every inverted exchange is footrule nonincreasing, so `F(y)<=F(x)`. Therefore `q W_q <= 2F(x)`. These statements hold for every fixed old-prefix output, not only a selected source.

The finite verifier passes 20 exact conductance graphs, 10,132 ideal states, and 34,406 complete numerical passes. The asymptotic spectral small-ball argument is separate from those finite checks; its pigeonhole obstruction is also valid, giving `lambda=O((ln m)^(-1/8+o(1)))` for `r~16 ln m/ln ln m`, so a constant single-band spectral gap cannot be obtained by improving constants.

A direct band amortization using only `F` monotonicity does not improve the stage sum. For a band `q in [m/2,m)`,

```
sum_q W_q <= (4/m) sum_q F_before(q)
            <= (4*r/m) F_entry,
```

which is the same order as paying the `O(N/lambda)` stage bound separately for `r` gaps. Zero-footrule-drop swaps show why monotonicity alone cannot be converted into a useful drop charge.
