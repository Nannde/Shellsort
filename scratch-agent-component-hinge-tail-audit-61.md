# Audit of component-hinge tail depletion

For rank home `a`, define component hinges at radius q by
`z_R(p)=(p-a-q)_+` and `z_L(p)=(a-p-q)_+`. Along a monotone token trajectory, the right and left components have opposite monotonicity; the positive endpoint variation of the relevant component is exactly the far wrong-way contribution. Thus retree's separate-component formula is endpoint-exact even when a token crosses its home; the aggregate hinge endpoint difference would lose this information.

Within a descending band `q_0>q_1>...`, put
`S_j=F_{q_j}(after_j)` and
`A_j=F_{q_j}(before_j)-F_{q_{j-1}}(before_j)>=0`.
Then the fixed-pass tail depletion is
`Delta_j=S_{j-1}+A_j-S_j`. Hence

```
sum Delta_j/q_j
 = sum (S_{j-1}-S_j)/q_j + sum A_j/q_j.
```

The first term is bounded by `S_entry/q_end` by Abel summation and nonnegativity. If `q_{j-1}/q_j<=2`, each token contributes at most `q_{j-1}-q_j` to A_j, so `A_j/q_j<=2N ln(q_{j-1}/q_j)`; the radius-birth sum is O(N) per band. A spectral checkpoint gives `S_entry<=F_entry<=C N m psi(m)`, and `q_end>=m/2`, hence O(N psi(m)) per band. This is a substantive tail bound, while the positive far component variation still requires the component ledger itself.
