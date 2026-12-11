# Price regularization by the positive parent DAG

Later refinement: DR6 in
scratch-root-oct26-denominator-free-chronological-rounding.md directly
pays the compiler's horizontal and vertical errors by additive
parent-DAG coefficients. PR1--5 remain valid, but price modification
is no longer necessary to remove inverse prices from the sufficient
construction criterion. Do not charge both transformations by default.

2026-10-26 solo continuation. Unregistered, not Lean verified.
This is a paid code transformation and sufficient global-construction
interface. It does not prove existence of short growing codes.

Let a checked chronological circular code have positive prices alpha_i,
earlier parent subsets P_(i,k), k2/3, and a finite final cover of height C.
Define rational numbers in chronological order

    p_i=max(1, max_(k=2,3) sum_(j in P_(i,k)) p_j/k),
    L=max_cover_U sum_(i in U)p_i.                  PR1

For C<1 the cover has a nonempty subset, so L>=1. For any epsilon>0
replace every alpha_i by beta_i=alpha_i+epsilon*p_i, keeping all
positions, parent subsets, and cover subsets. Every old parent
certificate remains valid:

    sum_P beta_j+rho <= k alpha_i+epsilon*k*p_i=k beta_i.

Every old terminal arc can still cover its entire old extent at height
C+epsilon*L, because its subset price increased by at most epsilon*L.
Thus the transformed code has

    C_new=C+epsilon*L,   A_new=sum1/beta_i<=t/epsilon. PR2

No greedy metric is silently restarted: this is a deterministic
transformation of a full chronological certificate, with all its
requests preserved. Some requests may become redundant; the true
integer compiler skips them only when their orders are held.

Choose epsilon=C/L. Then the new height is2C and

    A_new<=t*L/C.                                    PR3

Combine PR3 with denominator-free DR1--5: on ANY integerq>=2,
there is a real ordinary prefix of at most t passes, with all parents
paid, and conductor

    c<=2q(q+1)C(1+tL/(qC))(1+tL/((q+1)C))-q+1.     PR4

For using the original CC checker, assume C<1/2 so2C<1. Larger C
is a finite starting-scale issue; the general interval checker can
also handle heights>=1. This is not a change to the underlying proof.

## A sufficient target with no denominator or minimum-price condition

Suppose computable codes exist for C~2^-k with

    t=O(k²/(log(k+2))^delta), 0<delta<=2,
    t*L=O(C^-1/2).                                  PR5

After regularization A_new=O(C^-3/2). Choose dyadicq~C^-3/2.
PR4 gives conductorO(q^(4/3)), alltpasses paid. The EXISTING
slowly-varying bootstrap yields complete all-N total cost
O(Nlog²N/(loglogN)^delta). PR5 is not proved here.

In particular a polynomial bound on L in t would make the second
condition automatic for a polylogarithmic t. This is weaker than
requiring a direct lower bound on every original alpha_i. Very small
original prices can be tolerated when their positive dependencies
have controlled propagation coefficients.

If every supplied k-parent subset has at most k elements, induction
gives p_i=1, so L<=t and tL<=t². This bounded-cardinality condition
is a sufficient certificate property, not an assertion about all
fundamental acquisitions or the current greedy code.

For general codes PR1 can grow rapidly. In a formal acyclic dependency
system that takes all earlier indices in a2-parent subset, the
recurrence can grow exponentially. That formal system is NOT claimed
to be realizable as a cheap circular code. Nevertheless no generic
polynomial L bound is assumed without proof.

The concrete constructive task is now: build short circular covers
while controlling their positive parent-DAG coefficients. This retains
the all-N ordinary move/comparison/scan objective through a proved
compiler, but does not solve that task by renaming the missing bound.

Fresh verify_root_oct26_code_price_regularization.py checked15full
regularized-code/integer-modulus pairs, all with independent final
Dijkstra, plus128ordinary complete passes paying149028moves and
1119144comparisons. The saved3/6/12/30/32source codes had p_i=1,
with maximum covering cardinalities2/3/4/5/6. This is finite
certificate evidence, not a universal property of arbitrary codes.
