# Cubic degree is necessary and sufficient for the sharp local rank-count potential

2026-10-11. Root analytic obstruction and explicit attaining certificate. No Lean verification or universal no-potential theorem. This concerns the exact3/4-sorted rank-count graph and its unweighted insertion move cost. The full optimal Shellsort problem remains open.

## 1. The potential class and target

Normalize the three rank counts a=(a0,a1,a2) by subtracting their minimum. The fifteen feasible states satisfy a1<=a0+1,a2<=a1+1,a0<=a2+2. Adding a rank in one admissible color and renormalizing gives thirty directed transitions. Its exact gross move fee is

    G_r(a)=sum_(s>r)(a_s-a_r)_+ + sum_(s<r)(a_s-a_r-1)_+.

This is the same physical3/4-sorted insertion interface whose sharp asymptotic coefficient is4/3, with an explicit fifteen-state potential and actual periodic attainers.

Consider ANY polynomial Q(a) of degree at most two invariant under a->a+c(1,1,1), with arbitrary real coefficients. Its nonconstant part is a linear combination of

    (a0-a1)^2,(a0-a2)^2,(a1-a2)^2,a0-a2,a1-a2.

Allow also an arbitrary function F of the rank phase (a0+a1+a2) mod3, and an irrelevant additive constant. This includes anisotropic quadratic forms, every linear difference correction, and every three-phase correction. Suppose

    G(a->b)<=lambda+Phi(b)-Phi(a),
    Phi(a)=Q(a)+F(sum(a) mod3)

holds on every actual admissible rank transition. No assumption that terminal potentials vanish is needed for the lower below.

## 2. Six legal transitions force lambda>=3/2

Use these three two-edge paths; each has move fees0,3:

    (0,1,1) -> (0,1,2) -> (0,0,1),
    (2,0,1) -> (3,0,1) -> (2,0,0),
    (2,2,0) -> (2,3,0) -> (1,2,0).

All six edges obey the exact admission constraints and occur on actual rank-count histories. Write their starts U and ends V. Summing each of the five displayed polynomial features over V gives exactly its sum over U. For the linear features this also follows because sum V - sum U=-(1,1,1). The phase residues of both U and V are the same multiset{0,1,2}. Therefore

    sum_(three paths)[Phi(end)-Phi(start)]=0.

Summing the six edge inequalities yields

    9<=6lambda,
    lambda>=3/2.

This is an exact finite dual certificate for every member of the stated continuous coefficient class. It does not rely on floating-point infeasibility, sampling coefficients, or assuming a positive-definite energy.

## 3. The quadratic bound is itself sharp within that class

An explicit potential achieving lambda3/2 on all thirty legal edges is

    12Phi(a)=-3[(a0-a1)^2+(a0-a2)^2+(a1-a2)^2]
             +2(a0+a1-2a2)+f(sum(a) mod3),
    (f(0),f(1),f(2))=(0,4,2).

Direct substitution gives12G<=18+12Phi(next)-12Phi(current) on each edge. Its origin and all three possible finite terminal states have potential zero. Thus it proves W<=3N/2 for every3/4-sorted array. Together with the six-edge lower,3/2 is the exact best constant in this quadratic-plus-phase class.

The fifteen-state, genuinely nonquadratic potential from section279 proves W<=floor(4N/3), and the explicit periodic input has W/N->4/3. The strict gap is therefore

    best quadratic-plus-phase coefficient3/2 > true local coefficient4/3.

This does not exclude every smooth function, higher-degree polynomial, history-dependent potential, or a richer rank/residue state. It identifies a precise obstruction to replacing the existing discrete state potential by a conventional quadratic energy on the same counts.

## 4. An explicit cubic achieves the sharp rate

Set x=a0-a2, y=a1-a2 and s=(a0+a1+a2) mod3. Define

    18 Psi(a)=4x^3+2y^3-3x^2 y-12x^2-15y^2+15xy-6x-7y+g(s),
    (g(0),g(1),g(2))=(0,-4,-2).

On all thirty actual edges, direct integer substitution gives

    18 G <=24+18 Psi(next)-18 Psi(current).

The origin has Psi0. The terminal states for input length N mod3 equal0,1,2 have Psi0,-1,-4/3 respectively. Therefore

    W_1<=4N/3-epsilon_(N mod3),
    (epsilon0,epsilon1,epsilon2)=(0,1,4/3).

Integer rounding is allowed after this inequality. The cubic bound achieves the true asymptotic rate4/3, certified by the previously constructed periodic attainer. Thus, within translation-invariant polynomials plus arbitrary three-phase corrections, degree3 is the minimum degree needed for the sharp rate. Degree0/1/2 lie in the excluded quadratic class; the displayed degree3 suffices.

This is a polynomial formula for one fixed finite-state interface. It does not prove a fixed-degree polynomial suffices for growing k, a long nondivisor history, or the global optimal Shellsort bound.

## 5. Implication for the research direction

At the local3/4-sorted bottleneck, a quadratic energy loses a factor9/8 before any temporal or rank-scale summation. Extending such an energy globally cannot recover that local coefficient without additional structure. In contrast, the explicit finite-state potential distinguishes the six-edge aggregate endpoint configurations despite their equal quadratic moments and rank-phase multiset.

This is evidence for retaining at least a nonquadratic state function or an equivalent higher-order description; in this particular interface the explicit cubic already provides it. It is not itself an asymptotic global lower or a proof that only one unusual potential representation can work. The verifier uses exact integer feature sums and edge inequalities only.
