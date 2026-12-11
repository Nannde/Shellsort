# The growing-parameter main-coordinate bill in a compound carry construction

2026-10-19. Active positive construction research. This checks one possible
way to exploit the recent rational-geometric construction; no new global
Shellsort bound follows. It is not a reason to end the research.

The external construction is Bo Liu, arXiv:2609.29881v1, section 4 and
appendix A, <https://arxiv.org/html/2609.29881v1>. Its fixed-parameter
upper bound remains a polynomial bound and does not improve Pratt.
Here only its explicit compound first-coordinate formula is used.
No claim is made that its hidden parameter constants are uniform.

For coprime A>B>=2 and m>=2, put

    w_i=A^(i-1) B^(m-i),   i=1,...,m.

The exact Frobenius value of their compound numerical semigroup is

    F_m=(B-1) sum_(i=2)^m w_i-w_1
       = (B-1) [A^m-A B^(m-1)]/(A-B)-B^(m-1).       (CS1)

For fixed A,B it is legitimate to write this as O_(A,B)(A^(m-1)).
But if A/B remains in a fixed compact interval strictly above one,
and A,B grow, the uniform scale is

    F_m=Theta(A^m),                                  (CS2)

with constants depending only on that compact interval (and after
absorbing the finitely bounded small parameters). This is already
visible at m=2, where F_2=AB-A-B.

The first coordinate in the exact denominator-clearing construction
is Q=A X, with Q=k B^m-D and bounded slope Dd/Q. Thus Q is comparable
with k B^m at large d. The sufficient use of the full compound
conductor X>F_m alone requires the scale

    k >= const A (A/B)^m.                            (CS3)

This precedes the additional margin for rounding carry coefficients.
Consequently repairing the final unit residual using only O(log A)
binary-offset companions cannot by itself remove the A factor in
this particular proof path. It only attacks the separate residual
stock. No fixed-parameter O formula has been made uniform for free.

CS3 is a requirement of this full-conductor sufficient argument,
not a lower bound on the true multiplier conductor. A positive
alternative remains to find representable X below F_m in the actual
target interval, or to buy additional main directions and reduce
the compound profile. Both must retain their actual acquisition price.

There is a concrete shared-DAG formulation. If A=2B+1, then

    w_(i+1)-2w_i=A^(i-1)B^(m-i-1).

These positive difference directions form the next smaller compound
row. They are not retained orders merely because both parent weights
are held: additive semigroups do not permit subtraction. On a real
gap z represented by such a direction, the old neighboring directions
give Bz and Az; acquiring z is a genuine <B,A> folding problem.
For B=2^ell, replacing its price by O(ell) fundamental passes would
silently assume precisely the still-open paid compression. A new
construction could share these difference-row folds, but independent
generic Pratt folds recover the quadratic logarithm.

This identifies an actual constructive object to investigate: the
whole jointly acquired difference-row DAG and its exact quotient
genus, rather than the fixed-parameter carry formula or an unpaid
subtraction. No improved comparison or move exponent is asserted.
