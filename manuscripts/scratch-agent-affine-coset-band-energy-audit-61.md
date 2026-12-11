# Audit of affine-coset band energy draft

Independent audit; no frozen verifier or manuscript edits.

## Algebraic checks

For q congruent to 1 modulo d, the periodic recurrence is consistent. Direct source tests at (d,m,q)=(16,64,33),(16,64,17),(32,128,65) give

    E(v)-E(v') = 2q sum_(a,k) (v_a-v_(a+k)-kq)_+.

The gap decrement bound Delta<=2m/r and k<d imply S<=d Delta L and E-E'<=4m^2 d L/r. The initial triangular variance is d(d^2-4)/48. The pi-a correction and m>=4d,d>=16 yield E_0>=m^2 d^3/64. The final piecewise-linear slope bound q<=65m/128, together with the exact discrete interpolation correction (1/6) sum_a(v_(a+1)-v_a)^2, gives E_final<=m^2 d^3/96.

Therefore the drop m^2d^3/192 and aggregate length bound sum_j L_j>=r d^2/768 have the correct constants.

## Finite locality and scope

For X_i=i+v_(i mod d), an inverted partner in a q-chain is within 2V positions because X_i>X_(i+kq) forces kq<2V. The rank-compressed finite restriction has raw/rank displacement bounded by V in the checked profiles (the draft uses the safe F<=2nV). Two such 2V margins before and after each pass give the 4rV interior margin. With n>=64(r+1)V, the protected interval contains at least n/(4d) complete d-periods, so the numerical lower n r d/3072 follows.

The theorem is a one-band same-input statement. The padding argument gives a single-stage mean-only obstruction of order N(r+psi^2), but separate affine profiles for different bands cannot be added. Any multiband lower needs one rank assignment with all earlier prefixes inert or an explicit transition coupling; the draft does not claim this.

The constrained-coset weighted-spectral compatibility note supplies only existence of words satisfying spectral/AL3 conditions and a slowly growing common modulus. It does not make the affine source simultaneously realize several band lower bounds, nor identify a lexicographically first tuple.

The independent verifier verify_agent_affine_coset_band_energy_61.py passed. Its certified finite-margin row is n=262144,m=512,r=8,d=4,V=256, with W=523520 >= 8192/3. Larger diagnostic rows are explicitly marked as not meeting the conservative n>=64(r+1)V margin; they are not used for the analytic claim.
