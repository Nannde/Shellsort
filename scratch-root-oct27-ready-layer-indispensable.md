# Every jump is indispensable when the ready layer is shallow

2026-10-27. A lower bound for EXACT positive-semigroup acquisition only.
This does not bound general Shellsort schedules, actual moves, or
comparisons. It makes precise one limitation of buying complete IR
layers instead of selecting a different final semigroup.

## RI1. Statement and exact coordinates

Let H=2^h, 1<=k<=h and H>=32*18^k. Start from S0=<H,H+1> and require
the final retained positive semigroup to be exactly Sk=T^k(S0).
Then all Jk=2^(k+1)-2 jump generators of the IR layer are distinct
irreducible elements of Sk outside S0. In particular every compiler
that builds this exact retained semigroup must actually adjoin at
least Jk new positive generators, regardless of intermediate order.

Put q=2^k. Index a jump by d in [1,k], odd j in [1,2^d), and its type
b in {0,1}, with b=0 for minus and b=1 for plus as in RL1. Define

    e_d=1/(2^d*3^(k-d+1)),  a_d=q*e_d,
    t_i=j/2^d+b*e_d,       r_i=ceil(H*t_i).

The grid is resolved under the stated bound. The exact corresponding
Apéry generator gi satisfies

    r_i/H=t_i+eta_i/H,       0<=eta_i<1,
    gi/H^2=e_d+epsilon_i/H,  0<=epsilon_i<3.        (RI1)

For minus, eta_i=0. These inequalities follow from the two exact
ceil formulas RL1; in particular every epsilon is nonnegative.
The numbers a_d increase by a factor3/2 at each step, with

    a_min=q/(2*3^k),    a_max=1/3.

The exact IR compiler says that H,H+1 and these jump generators
generate Sk: every nonselected Apéry minimum is a nonnegative H+1
translate of a selected minimum. Earlier-layer generators need not
be retained in this presentation, since they are already in Sk.

## RI2. Any supposed decomposition has very few jump terms

Fix one target jump g_* of depth d and type b_*. Suppose it has a
positive-generator representation

    g_* = sum_(i=1..N) g_i + uH + v(H+1),   u,v>=0.              (RI2)

Occurrences in this sum may repeat. Since each gi>=H^2 e_min and
g_*<=H^2 e_max+3H, our size assumption gives

    N <= 2*3^k.                                                (RI3)

For example 3/H<=e_min and e_max/e_min=(3/2)^(k-1), so the right
side is deliberately generous. Put lambda=qv/H and

    E=q(N+1)/H <=3*6^k/H.

Dropping nonnegative errors from the cost identity gives

    sum_i a_(d_i) + lambda + qu/H <= a_d+3q/H.                  (RI4)

Taking residues modulo H, multiplying by q/H, and using the dyadic
integer qj/2^d gives

    b_* a_d - sum_(b_i=1) a_(d_i) - lambda = integer + error,
    |error| <= E.                                              (RI5)

Here the integer absorbs both the dyadic numerators and a multiple
of q. The error is q(sum eta_i-eta_*)/H. Its sign will not matter.

The constants assumed above ensure

    E+3q/H < a_min/4,      2E<1/2,      3q/H<a_min/4.            (RI6)

Indeed E<=3*6^k/H, a_min=q/(2*3^k), so the first ratio is at most
6*3^k(3^k+1)/H, which is <1/4 for H>=32*18^k and k>=1.

## RI3. The type cannot change in a decomposition

If b_*=0, the left side of RI5 is nonpositive and, by RI4, greater
than -1/2. Thus its integer must be0, and

    sum_(b_i=1) a_(d_i)+lambda <= E.

By RI6 there are no plus terms. Also lambda<=E. With only minus
terms all rounding errors eta vanish, so the exact residue equation
makes lambda an integer. Since lambda<1, lambda=0 and v=0.
The remaining dyadic residue equation is exact.

If b_*=1, RI4 puts the left side of RI5 between -3q/H and1/3.
Its integer is again0, so sum_plus a+lambda>=a_d-E. Subtracting
this inequality from RI4 yields

    sum_minus a + qu/H <= E+3q/H < a_min.

Hence there are no minus terms. The original residue equation now
shows that the dyadic integer

    q*j_*/2^d - sum_i q*j_i/2^(d_i)

differs from a multiple of q by at most2E: one E comes from RI5
without its rounding error and one from the residue rounding itself.
Since 2E<1/2, this difference is exactly0. Thus the same dyadic
residue equation holds modulo q in both target cases.

## RI4. Dyadic parity forces the target generator itself

The exact dyadic residue equation cannot express the odd fraction
j_*/2^d using only fractions with denominators 2^(d_i), d_i<d:
multiply by2^d and reduce modulo2. Therefore at least one d_i>=d.

RI4 excludes d_i>d, since then a_(d_i)>=3a_d/2 while the entire
budget is at most a_d+3q/H and 3q/H<a_min/4<=a_d/4. There is
therefore one term of depth exactly d. After paying its a_d the
remaining budget is below a_min, so there can be no other jump term.
The dyadic residue equation forces its odd j to equal j_* (both are
strictly between0 and2^d). RI3 already forced the same type. Hence
this term is precisely g_* itself. Equation RI2 then forces u=v=0.

This proves irreducibility. It also rules out a representation with
N=0, so the target is outside S0. Distinct jumps have distinct residues
on the resolved grid, giving exactly Jk distinct indispensable gaps.

To see why irreducibility suffices, any decomposition into arbitrary
positive Sk elements can be expanded using the stated generators of
Sk. RI2 then shows that it was the trivial one-term decomposition.
Any exact-semigroup construction starting from S0 must introduce each
new irreducible as a generator at some step; positive closure cannot
produce it from other elements.

## RI5. Scope for the constructive program

For k=ceil(A log_2 h) with any fixed A, the condition H>=32*18^k
holds for all sufficiently large h. Complete layer acquisition thus
really requires Omega(2^k) distinct added orders in this regime; the
IR O(2^k) compiler has the correct order for this exact target state.
This alone gives no lower bound on complete-insertion moves, and
nonvacuous scans require a separate relation between array length
and those physical gaps. No such comparison lower bound is asserted.

A construction can escape this restriction by acquiring a different
semigroup, retaining extra small generators outside Sk, using actual
orbit properties stronger than retained positive orders, or paying
nonmatching passes. The result directs further work toward those
options; it does not exclude a better unrestricted Shellsort schedule.

The algebra lane independently checked RI3--4's residue signs,
integer separation, parity step and scope, without finding a gap.
The fresh exact checker tests new target irreducibility at
(h,k)=(10,1),(14,2),(18,3), satisfying the theorem threshold, in
addition to the wider small-grid diagnostics in RL. It also checks
the displayed constant inequalities with exact rational arithmetic
for k=1,...,100. These checks support the written proof; finite
tests do not replace its quantifiers.
