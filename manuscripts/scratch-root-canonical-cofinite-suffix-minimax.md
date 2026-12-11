# All legal suffixes on a fixed cofinite image: finite spectral minimax

2026-10-15. Root alone. Reuses Report01's preservation, Report03's
retained additive image, Report13's once-only normal form, and430's
same-input whole-suffix transfer/cycle-price theorem. No priority claim
for normal forms, numerical semigroups, or finite minimization. Not Lean-
verified. The original unrestricted Shellsort matching goal stays OPEN.

## An exact canonicalization that also preserves a paid actual prefix

Fix retained positive generators A with gcd(A)=1 and q=min A>=2.
S=<A> is cofinite. Let H_S={g>=1:g not in S} be its FINITE hole set,
with1 in H_S. For N>=2 let Q be ANY legal input-independent gap word
sorting every A-sorted ordinary input, with arbitrary repetitions,
order and pass count. Then Q must contain1: the input(1,0,2,...,N-1)
holds EVERY gap>=2 and is fixed by every such pass.

Construct kappa_S(Q): truncate immediately after the first1; delete
each gap in S; delete each occurrence of a previously executed gap.
The remaining word is an ordered subset of H_S\{1}, followed by1.
Its order is inherited from Q, not sorted numerically. Every deleted
pass is a true zero-move pass on every allowed actual entry:

- A gap in S is already retained at entry and preserved by later sorts.
- A repeated gap is held since its first occurrence and preserved.
- After the first1 all keys are sorted, so every later pass is inert.

Removing these passes changes no array seen by a surviving pass. If
D(Q) is the multiset of deleted occurrences, for EVERY same entry x,

    W_Q(x)=W_kappa(x),
    C_Q(x)=C_kappa(x)+sum_(g in D(Q))(N-g)_+.       (1)

The second equality follows because an already g-sorted array needs
exactly(N-g)_+ standard insertion comparisons for its g-pass. It is
not the false arbitrary-pass C=W+scan identity.

If an ACTUAL earlier word P has imposed A, exactly(1) holds on each
original input for(P,Q) versus(P,kappa). P's actual fees are identical
on both sides and remain included. Thus canonicalization is safe for
paid prefixes too; only the later conditional price optimization below
excludes P. It does not assume an independent worst-case output of P.

Let K_S be all these canonical words. If h=|H_S|, then

    |K_S|=sum_(j=0)^(h-1)(h-1)!/(h-1-j)!.         (2)

For a particular N, holes>=N are vacuous and may be dropped; treating
them as noops gives exactly the same optimum as legal gaps<N. N=0,1
has zero optimum. If q=1 the entrance is already sorted and K_S consists
only of the empty word. This handles the degenerate cases separately.

## Exact all-length minimax over ALL schedules in this entrance class

For nonnegative alpha,beta define

    OPT_(S;alpha,beta)(N)=min_Q max_(x holds A)
                             [alpha W_Q(x)+beta C_Q(x)],

where Q ranges over ALL full-sorting fixed words, including words
depending on N. Equality(1) proves the EXACT finite reduction

    OPT_(S;alpha,beta)(N)
      =min_(Q in K_S) max_(x holds A)[alpha W_Q(x)+beta C_Q(x)]. (3)

Each inner maximum is one430 finite-transfer matrix entry. For a joint
objective use its capped comparison graph with the SAME edge's cost
alpha*G+beta*Cedge. Do not add separately attained move/comparison maxima.

Let rho_Q be430's exact maximum whole-Q rank cycle mean. For a fixed Q
with t=|Q|,430's record bound D_Q=sum_g lcm(q,g) gives on EVERY entry

 (alpha+beta)W_Q+beta*tN-beta*D_Q
     <= alpha W_Q+beta C_Q
     <= (alpha+beta)W_Q+beta*tN.

Together with the all-N rank path/cycle bridge, its worst-input leading
coefficient is(alpha+beta)rho_Q+beta*t. Since K_S is FINITE, the constants
can be maximized over its members. Hence, for FIXED A,alpha,beta,

    OPT_(S;alpha,beta)(N)=Lambda_S(alpha,beta) N+O_(A,alpha,beta)(1),
    Lambda_S(alpha,beta)
       =min_(Q in K_S)[(alpha+beta)rho_Q+beta|Q|].  (4)

This covers all legal N-dependent suffix families, not merely an a priori
fixed short word. For rational weights the coefficient is rational and
attained by a fixed canonical word. Pure moves minimize rho_Q; pure
comparisons minimize rho_Q+|Q|. For positive weights, nondominated pairs
(rho_Q,|Q|) describe the complete finite leading-cost tradeoff.

This is a complete conditional spectral variational characterization,
not an efficient optimizer for growing A or the original empty-entry
problem. The finite alphabet and its factorial number of words can grow
with the global input scale. Conditional O(1) constants cannot then be
declared uniform or prefix acquisition dropped.

## Independently certified complete small entrance optimizations

For A={3,4}, the holes are{1,2,5}; there are5 canonical words. The
complete nondominated(movePrice,passCount) set is

    (4/3,1), represented by Q=(1),
    (1,2), represented by Q=(2,1).

Thus over ALL sorting suffix schedules for this entrance,

    OPT_moves(N)=N+O(1),
    OPT_comparisons(N)=(7/3)N+O(1).                (5)

For A={4,5}, the holes are{1,2,3,6,7,11}; there are326 canonical words.
The complete nondominated pairs are

    (5/2,1), represented by Q=(1),
    (3/2,2), represented by Q=(3,1),
    (5/4,3), represented by Q=(6,3,1).

Consequently, over ALL sorting suffix schedules,

    OPT_moves(N)=(5/4)N+O(1),
    OPT_comparisons(N)=(7/2)N+O(1),
    OPT_(W+C)(N)=5N+O(1),                        (6)

with representative optimizers(6,3,1), (1) or(3,1), and(3,1), respectively.
The optimizers differ by objective; the separate OPTs are not implicitly
attained together on a single word or a single input.

For arbitrary nonnegative alpha,beta in the4/5 case, the exact leading
variational formula is

 min{(5/2)alpha+(7/2)beta,
     (3/2)alpha+(7/2)beta,
     (5/4)alpha+(17/4)beta}.                      (7)

The three-pass word wins against(3,1) exactly when alpha>3beta, ties
at equality, and otherwise(3,1) suffices. At alpha=0 the one-pass(1)
ties(3,1). This is derived from SAME-input weighted costs via(4), not
from adding separate worst-input costs.

The larger unused gap6 matters for moves. Restrict suffix gaps to<5
(e.g. a suffix forced to descend below previously executed4/5) leaves
only{1,2,3}. Its best cycle mean is7/5, from(3,2,1), strictly above
the unrestricted conditional optimum5/4. Thus this restriction loses
a factor28/25 in leading worst moves for this entrance. It does not
prove any corresponding loss for original all-input global schedules.
The6-pass may be placed before3,1 even though the entry already holds
the smaller gaps4,5; the retained class does not prohibit larger gaps.

## Proof certificates and boundaries

The bounded new optimizer enumerates EVERY canonical word or returns
UNKNOWN with no claimed minimum. Each reported rho is accompanied by
an exact all-edge rational potential and an attaining actual rank cycle.
The independent verifier rebuilds geometry with the empty word and
recomputes EVERY word/edge fee by literal numeric insertion on an
ordinary input realizing that marked rank. It checks every saved dual
inequality and cycle against these independently measured costs, as
well as completeness of the hole alphabet and word enumeration.

Audit431 independently certifies all331 words (5 for3/4 and326 for4/5)
by45790 literal numeric edge charges,331 all-edge-dual plus tight-cycle
certificates,4965 independent finite raw-rank objective maxima,
65845 complete-entry deletion identities and300 same-original paid
prefix identities. There are116 exhaustive small legal sorting-word
checks,6 canonical minimax enclosures,12 weighted frontier checks,
5 explicit UNKNOWN limits and the q=1 already-sorted case. The earlier
unregistered exploratory431 JSON is not used as proof or imported.

Small exact values do not supply the missing growing-scale estimate.
What now remains in this route is to control the minimization in(4)
uniformly for retained constraints actually acquired by a paid prefix,
and to transfer the prefix and suffix on the SAME original input across
all scales. Extra held orders change the graph/alphabet and must be
included. The original matching lower/upper bounds, all divisor atoms,
actual occupation/Green budget, arbitrary-n construction and the
secondary uniform-random-INPUT expected TOTAL question remain OPEN.
