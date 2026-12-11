# Audit of normalized radius births and far traffic

For a token with home `a`, define `d=|p-a|` and `d'=|p'-a|` across a complete pass. The birth term is

```
beta_a=(d' + |p'-p| - d)/2 >= 0.
```

Far wrong-way motion beyond the current gap radius `q` is bounded by positive variation of the hinge `(d-q)_+` for that token. For a fixed q, the aggregate hinge potential is convex-Monge and nonincreasing under inversion swaps, but this controls only its net drop; positive tokenwise variations can cancel across ranks.

When the checkpoint radius changes from `q_prev` to `q` with `q_prev/q<=2`, the radius-birth increase per token is at most `q_prev-q`. Therefore

```
A/q <= N*(q_prev/q-1) <= 2N*ln(q_prev/q),
```

and summing over shrinking radii gives `O(N ln N)`. This normalized estimate does not bound same-radius far positive variations. The frozen coset far-traffic diagnostic exhibits large far beta with tiny aggregate footrule depletion, so spectral tail depletion alone cannot close the far term.
