# Three held anchors give a persistent square-root K-column population cap

2026-10-19. Consequence for actual original numeric intervals. This
does not bound their population in a newly requested rough runner.

Let the actual permutation hold K-1,K,K+1, with K>=2. For one
numeric threshold tau, write n_r(tau) for its binary K-runner LOW
front, using the exact infinite sorted-vacuum extension. For every
interior pair of column residues r,r+1 the K+1 order and K-1 order
give

    |n_(r+1)(tau)-n_r(tau)|<=1.

At the cyclic boundary the row carry changes the center by one;
the difference of any two threshold fronts cancels that common carry.
For an original numeric interval I of D keys, its K-runner populations

    k_r=n_r(upperI)-n_r(lowerI)

are therefore nonnegative integers summing to D and satisfy

    |k_(r+1)-k_r|<=2, cyclically.                    TA1

If M=max k_r and M<=2K, at least floor(M/4)+1 cyclic sites have
k_r>=M/2, up to an absolute endpoint adjustment, so D>=c M^2.
For general M, the finite circumference contributes the uniform
alternative M<=C(D/K+sqrt D). Thus

    max_r k_r <= C [D/K+sqrt D].                     TA2

This includes D much larger than K^2, where a pure sqrtD bound is
false because a uniform population vector can have height D/K.
The old K order remains held throughout every future legal complete
gap word. Held-occupation majorization then makes max_r k_r
permanently nonincreasing. Hence the TA2 entry certificate can be
reused at ALL subsequent complete pass endpoints without reissuing
a fresh independent maximum.

The square-root term does not constrain the actual requested
g=K+a runner population to sqrtD. For example k isolated I-sites in
k well-separated K-columns have K-population0/1 (allowed by TA1),
yet can all lie on one g-runner. The old held poset can leave them
incomparable. Thus TA2 must not be inserted as a k<=sqrtD premise
in PE for a different new core. It is a persistent old-residue
certificate for possible future pair-path/context arguments.
