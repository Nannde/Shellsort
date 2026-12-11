# Cut-rank transport gives a pass-independent additive finite spectral window

2026-10-15. Root alone. Strengthens441's finite-to-spectral window by
using ORIGINAL numerical-rank transport instead of repeated temporal
locality. Reuses307's arbitrary-whole-word adjacent-label Lipschitz
theorem,432's actual direct-sum move additivity,430/439 spectral
completeness, and standard numerical-semigroup first moments. No
priority claim for rank block standardization or limit arguments.
Not Lean-verified. This does NOT solve the unknown asymptotic optimum.

## An exact input relabeling, before any word is executed

Partition the physical positions of ANY ordinary permutation x into
k consecutive blocks, with arbitrary positive lengths n_1,...,n_k.
Let x_j be each block's local rank compression, and let y be their
direct sum: keep each block's relative order but give block j its
corresponding consecutive interval of global ranks in block order.

The numerical label permutation taking x to y has Kendall inversion
distance EXACTLY

    Cross(x)=#{i<j in DIFFERENT blocks:x_i>x_j}.

Indeed numerical labels in the same physical block preserve order;
labels in different blocks reverse their relative order exactly when
they formed a cross-block inversion in x. Thus the label permutation
is a product of precisely Cross(x) adjacent NUMERICAL-label swaps.
It is not an assertion that physically sorting x costs Cross(x).

For EVERY fixed gap word Q, any order/repetitions/pass count,307 and
432 therefore give the SAME-input whole-word bound

    |W_Q(x)-sum_j W_Q(x_j)|<=Cross(x).            (1)

No stage maxima or actual intermediate arrays are replaced. y's
different rank blocks never exchange successfully, so its entire
move cost is the sum of the local costs, even when a global g-chain
crosses multiple block boundaries. Comparison costs have additional
record-boundary fees432 and are not asserted additive here.

## The boundary is paid by the initial retained holes, once

Suppose x holds a cofinite positive semigroup S, conductor c>=2.
Define the finite first-hole moment

    A(S)=sum_(h>=1,h notin S)h <=c(c-1)/2.

Across any one fixed physical cut, an initial inversion's lag h must
be a hole of S; there are at most h pairs of that lag crossing that
cut. Each cross-block inversion crosses at least one cut. Hence

    Cross(x)<=(k-1)A(S).                         (2)

Some pairs may be counted at multiple cuts, which only weakens the
upper. This is an INITIAL rank-label transport charge for the WHOLE
word, not a claim that future per-cut traffic never recycles. The
constant has NO factor of Q's length. Earlier117's first-hole moment
is reused as arithmetic; the new role is in(1)'s input-cost transfer.

In fact this proves an entirely FINITE almost-additivity theorem. For
the SAME fixed whole Q and its actual retained-input maxima,

    B_Q(n)+B_Q(m)<=B_Q(n+m)
                   <=B_Q(n)+B_Q(m)+A(S).        (2a)

The lower uses the direct sum of independently attaining n/m inputs,
which is ONE compatible (n+m)-input because the blocks' rank intervals
are ordered. The upper splits ANY (n+m)-input at that cut and applies
(1)/(2). This special block construction legitimately combines the
sources; it does not authorize independently chosen STAGE extrema.
The error remains independent of order, repetitions and pass count.

## Uniform finite-to-spectral convergence, independent of passes/periods

Fix S and ANY finite Q, including nonterminal prefixes. Let

    B_Q(n)=max_(FixS on n positions) W_Q,
    rho_Q=430's whole-word maximum rank-cycle mean.

Then for EVERY n>=1,

    B_Q(n)<=n*rho_Q<=B_Q(n)+A(S).                (3)

For the first inequality, repeat a maximizing n-input as a direct sum
of k blocks. All S orders hold, its actual whole-word moves are
kB_Q(n), and430's limiting leading bound at length kn gives
B_Q(n)/n<=rho_Q as k grows. Equivalently this direct sum defines an
S-sorted affine source of period n. A period need not be a multiple
of minS; the rank cycle can have the larger joint period439.

For the other direction choose439's critical periodic affine source
X, whose TRUE finite restrictions have W_Q(x_L)=rho_Q*L+O_(X,Q)(1).
Take L=kn and split x_L into its k equal physical blocks. Each local
rank-compressed block holds S and has cost at most B_Q(n). Equations
(1)/(2) give

    W_Q(x_(kn))<=k B_Q(n)+(k-1)A(S).

Divide by k and let k grow; the finite source boundary disappears,
giving the second inequality. No Q-dependent constant survives in(3).
The proof does not identify infinite output restrictions with finite
passes. It uses439's already paid actual finite boundary only inside
a legitimate limit for one fixed Q/source, and obtains a uniform final
bound for ALL Q. There is no need to find or bound the critical period.

There is also a purely FINITE proof, requiring no periodic dictionary:
iterate(2a) to get kB_Q(n)<=B_Q(kn)<=kB_Q(n)+(k-1)A(S), then use430's
proved limit B_Q(L)/L->rho_Q and let k grow. Thus(3) remains justified
without assuming any source-period completeness or periodic boundary
approximation.439's construction gives a separate interpretation.

Thus finite all-entry upper B certifies rho_Q<=(B+A(S))/n at ANY n,
with no empty-core condition. An upper bound on B alone is enough for
the upper; the lower needs the actual maximum or an attaining input.
The helper's status remains CONDITIONAL: it does not turn sampled
finite costs into the required all-entry budget B.

This also improves430's uniform phase upper to B_Q(n)<=n*rho_Q for
arbitrary n, not merely rho_Q*q*ceil(n/q). The earlier bound remains
valid and frozen, but its q-padding slack is unnecessary for moves.

## Optimize ALL conditional words without losing uniformity

For n>=2,431 says a finite conditional sorting optimum is attained by
a word ending1 that also sorts the same retained class at all lengths.
The alphabet of holes is finite; repetitions/retained gaps and the tail
after first1 can be removed pointwise. Let OPT_W,S(n) be this finite
optimal worst move cost, and mu_S=min_Q rho_Q. Since(3)'s constant is
the SAME for every Q, minimizing gives the uniform exact window

    OPT_W,S(n)<=n*mu_S<=OPT_W,S(n)+A(S).          (4)

This is quantitative convergence for the full all-word conditional
optimization, not an exchange of a nonuniform limit and a minimum.
There may be different minimizing words at different lengths; the
window still holds because its boundary charge is word-independent.

Raw comparisons do not satisfy the analogous pass-independent additive
window: on an already sorted input, Q=(1 repeated t times) has finite
C=t(n-1), while its leading density is t, a gap t. Even after canonical
deletion, records at actual local block boundaries must be retained.
The following scan-paid transfer avoids that incorrect simplification.

## A sharper global reverse bridge with no short-word premise

For S=<q,q+1>, q>=2, the Apéry representatives are r(q+1). Its holes
in residue r are r,r+q,...,r+(r-1)q. Summing these progressions gives

    A_q=q(q-1)(q^2-1)/6,
    c_q=q(q-1), n_q=A_q+2c_q=Theta(q^4).         (5)

The first moment is classical semigroup arithmetic, not a new lower.
Let T_W,T_C be the ORIGINAL unrestricted optima at each finite size.
Restrict an ORIGINAL optimal sorting word at n_q to the S-sorted
entrance, delete S-retained gaps/repetitions pointwise, and keep order.
The surviving whole word ends1, so it sorts this entrance at all
lengths. Its finite actual W is at most T_W(n_q), and(3) gives

    T_W(q)/q<=mu(q)<=T_W(n_q)/n_q+A_q/n_q
                              <T_W(n_q)/n_q+1.  (6)

The lower is the previously proved432 direct-sum bridge. No bound on
the move-optimal word's pass count is needed AT ALL here.

For an ORIGINAL comparison-optimal word at n_q, its canonical retained
restriction has finite W<=B=T_C(n_q), surviving gaps<c_q and hence
t<=B/(n_q-c_q). Standard C<=W+tn remains paid. Equations(3)/(5) yield

    T_C(q)/q<=nu(q)
      <=(B+A_q)/n_q+B/(n_q-c_q)
      <=3 T_C(n_q)/n_q+1, for ALL q>=2.          (7)

Here n_q>=2c_q and A_q<n_q. No Pratt preliminary upper, asymptotic
short-word premise or sufficiently-large-q exception is required.
Deletion remains justified ONLY on retained inputs; no actual original
prefix acquisition is declared free. The forward construction441 at
original length N=q uses vacuous q/q+1 orders and still applies.

Thus441's equivalence for polynomial-rescaling-stable logarithmic
targets remains valid, now with a word/period-independent additive
window and an all-q reverse comparison bridge. It still does not
compute T,mu,nu or provide a desired asymptotic word. The hard all-input
finite budget/spectral occupation remains to be proved.

## What this changes for the research interface

The independent standalone audit checks25180 exact original rank-block
distances,86260 same-whole-word cost/additivity inequalities,128096
retained cut budgets,180 independent raw-rank finite maximum windows
(10977 states),15 ALL-canonical-word optimum windows,300 true comparison
record-boundary identities,502 growing-parameter first-moment/reverse-
size formulas and5 raw comparison counterchecks. It also checks640
finite almost-additivity inequalities on all available small size pairs.
No frozen old verifier driver is run or modified. Finite tests validate
the implementation; the theorem is(1)/(2) plus430's proved leading limit.

Boundary propagation per pass301/441 is safe but is not necessary for
whole-word COST comparison. By paying an ORIGINAL input rank transport
once, we preserve all actual future shared-orbit cancellations307
automatically. A long schedule is no longer penalized merely because
a finite verification window has no repeatedly eroded protected core.
This is a faithful finite-size optimization interface; checking the
finite maximum itself can still be exponentially difficult.

All-divisor-atom/Green/Carleson structures can now aim at a finite
window all-input certificate plus this fixed cut budget, rather than
an exponential source period or a t-dependent margin. Uniform INPUT
means are not transferred by choosing worst blocks/phases; the secondary
expected TOTAL question remains separate OPEN. No final matching
worst-case bound, cheap acquisition schedule or Lean verification is
claimed. Goal remains ACTIVE.
