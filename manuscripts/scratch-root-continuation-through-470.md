# Root continuation through §470

2026-10-16. Main/ledger/README/roadmap registered through §470; goal ACTIVE. Safe aggregate: 1073 paired unique formula tags, 1087 matching hashes, zero controls/mismatches.

## §470 weighted fold occupation

For a first active odd gap q and suffix Q, the exact signed edge recursion is
A_(qQ)(e)=|d_q(e)|+A_Q(E_q(e)),
with d_q=floor((e+(q-1)/2)/q) and E_q=(-1)^d(e-q d). Summing over the same finite edge window [1,m] gives
Sigma_m(qQ)=D_m(q)+sum_v n_(m,q)(v) A_Q(v),
where n_(m,q)(v) is the actual number of first-fold preimages and D_m(q) is the first quotient action. The identity is exact for signed residuals, repeated gaps, odd/even finite windows, and arbitrary suffixes.

Independent verification passed 9,600 weighted identities, 1,171,200 signed edge checks, and 2,599 finite-window checks. New result not Lean verified.

This is the intended rank/residue occupation interface: suffix traffic is weighted by the actual fold preimage multiplicity. The remaining hard step is a multiscale lower or upper bound on these multiplicity-weighted occupations, compatible with §433 signed deficits and §468 joint-poset constraints. Main unrestricted matching and uniform-random-input expected TOTAL remain open.


## Further binary calibration after §470

Exact odd-radix folds confirm the pure-three alignment. For Q_(b,k)=(b^(k-1),...,b,1), the bounded-action radii at k=1..6 are:
b=3: 1,4,13,40,121,364;
b=5: 1,2,7,12,37,62;
b=7: 1,2,3,10,17,24;
b=9: 1,2,3,4,13,22.
Larger odd radix creates a half-band mismatch and is worse. Full odd-gap words also show repeated action on the same edges, so signed-digit capacity alone cannot yield a moves upper. These are exact forward calibrations, not a new registered asymptotic theorem.

## Exact min-Sigma versus worst functional calibration

All-subset exact searches through m=22 found minimum total edge action Sigma_m roughly linear (for example Sigma_20=44 and Sigma_22=51), with sparse words such as (17,7,3,1) and (15,7,3,1). Their exact worst functional V is larger but still about 2--3 times m (V_20=58, V_22=69). Thus the weighted occupation sum in §470 can be linear while the prefix-plus-tail worst functional remains a separate constraint. Any moves upper/lower proof must control the full §273 V functional, not only Sigma.

## Sparse Sigma versus V calibration

Exact forward evaluation of representative sparse words:
(63,61,27,21,9,3,1) at m=103 has max edge action5, Sigma336, V423;
(237,81,27,9,3,1) at m=358 has max edge action6, Sigma1427, V1827;
pure-three (243,81,27,9,3,1) at m=364 has max edge action6, Sigma1458, V1863.
The close V values show that reducing total occupation alone does not improve the prefix-plus-tail worst functional; the next bound must control where high-action edges occur.
