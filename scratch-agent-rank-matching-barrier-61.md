# Rank-interval matching misses spectral coupling in reachable histories

2026-10-10. Main text is not edited. This note verifies a failure branch for
the proposed polynomial terminal compression of §120. The parent independently
identified the same core-reversal construction.

## Exact individual intervals, but missing joint compatibility

For a token `v` in a finite poset `P` on `D` elements, put

\[
 l_v=|\operatorname{Pred}(v)|,\qquad
 u_v=D-1-|\operatorname{Succ}(v)|.
\]

The set of ranks that `v` occupies in linear extensions is exactly every
integer in `[l_v,u_v]`. The endpoints are reached by putting all predecessors
first then `v`, or by putting `v` immediately before all its successors.
The extension graph is connected by swaps of adjacent incomparable elements;
along a path between those endpoint extensions, `v`'s rank changes only by
0 or 1, hence visits every intermediate integer. Thus these intervals are
exact single-token feasibility data, not coarse estimates.

For physical token position `p_v`, define the assignment relaxation

\[
 F_{\rm match}(\pi,P)=\max\left\{
  \sum_{v,r}|p_v-r|z_{vr}:
  \sum_rz_{vr}=1,\ \sum_vz_{vr}=1,\ z\ge0,
  z_{vr}=0\text{ if }r\notin[l_v,u_v]\right\}.
 \tag{M1}
\]

This is a maximum-weight bipartite perfect matching, with an integral optimum.
Every extension supplies a feasible integral assignment, so

\[
 F^*(\pi,P):=\max_{L\in\operatorname{Lin}(P)}
               \sum_v|p_v-\operatorname{rank}_L(v)|
 \le F_{\rm match}(\pi,P).
\]

The relaxation remains polynomial, but the next lemma identifies a structural
barrier for it.

**Core-reversal lemma.** Suppose `P` is naturally labelled (every relation
`i<_P j` has `i<j`), `pi=(0,...,D-1)`, and every vertex has at most `t`
predecessors and at most `t` successors, where `2t<D`. Then

\[
 \boxed{F_{\rm match}(\pi,P)\ge
        \left\lfloor\frac{(D-2t)^2}{2}\right\rfloor.}
 \tag{M2}
\]

**Proof.** Every interval contains `[t,D-1-t]`, because `l_i<=t` and
`u_i>=D-1-t`. Assign `rank(i)=i` on the first and last `t` positions, and
`rank(i)=D-1-i` for `t<=i<D-t`. This is a bijection: the middle interval maps
onto itself and the exterior remains fixed. The exterior assignments are
allowed because natural labelling makes the identity an extension. Every
middle assignment is allowed by the common core. Reversing an interval of
length `D-2t` has footrule `floor((D-2t)^2/2)`, proving (M2).

The constructed assignment need not extend `P`. That is precisely the
missing coupling: each requested token-rank pair occurs in *some* extension,
but all requests need not occur in one common extension.

## Reachable logarithmic loss, using the §116 spectral prefix

Take exactly the §116 family with `m` sufficiently large, `R=floor(ln m/64)`,
`D=2mR`, and the expander prefix `Q_m subset (m,2m)`. Its sorted-input state
is `pi=id` and the semigroup position poset `P=P_S`. The arithmetic count
gives `|S cap[0,D)|<sqrt(m)`. Each position has at most that many predecessor
distances and successor distances. Put `t=ceil(sqrt(m))`. Lemma (M2) gives

\[
 F_{\rm match}\ge\left\lfloor\frac{(D-2t)^2}{2}\right\rfloor
 =(1-o(1))D^2/2.
 \tag{M3}
\]

The unconditional maximum footrule is `floor(D^2/2)`, so the relaxation is
asymptotically maximal.

However all true extensions satisfy the §84 spectral upper

\[
 F^*\le3(1+\sqrt2)m(D-1).
 \tag{M4}
\]

An explicit compatible block reversal supplies the matching scale. Partition
the positions into `2R` blocks of length `m`, order their rank bands
increasingly, and reverse each block. Every gap exceeds `m`, so it is fixed
by the prefix and hence is a true extension. Its footrule is

\[
 2R\left\lfloor\frac{m^2}{2}\right\rfloor=\Theta(Dm).
\]

Thus

\[
 \boxed{\frac{F_{\rm match}}{F^*}=\Theta(R)=\Theta(\log D).}
 \tag{M5}
\]

This is an actual completed standard-Shellsort history with Theta(log D)
passes. It shows that exact individual rank intervals plus perfect-matching
coupling cannot capture the spectral logarithmic gain. No difficult optimizer
or exponential Bellman value is used: the bad matching and the good extension
are both explicit.

## Scope for individual-marginal transport relaxations

Any convex relaxation whose admissible information is only:

1. each token's rank distribution is supported on its exact interval; and
2. the token marginals sum to one at each rank,

contains the Dirac distributions of the explicit bad matching above.
Therefore its maximum expected footrule is at least (M3), regardless of
how flexibly it permits distributions within those constraints. Adding
individual convex penalties cannot produce a smaller certified upper on
the unpenalized footrule unless the penalties are proved valid inequalities
for every *joint* compatible extension; such additional validity is new
coupling information rather than individual interval support.

This scope does **not** say every conceivable use of individual marginals
fails. For example, requiring them to arise from one global distribution
over linear extensions is exact but already retains the missing global
compatibility. Pairwise precedence-sensitive assignment inequalities or
threshold ideal constraints are also outside (M1).

## A stronger no-go for uncoupled fractional threshold closures

For a threshold `s`, true extensions select a poset ideal `I` of cardinality
exactly `s`, and its Hamming distance from the first `s` physical positions
is `2s-2|I cap[0,s)|`. The fixed-cardinality condition cannot be silently
dropped while claiming an exact polynomial maximum-closure/min-cut algorithm.
A stronger explicit obstruction rules out the most immediate such
relaxations, even before testing the spectral family.

**Fractional-threshold obstruction.** For any poset `P`, use the order-ideal
polytope variables `0<=z_v<=1`, `z_b<=z_a` when `a<_P b`, and the cardinality
equation `sum z_v=s`. The threshold Hamming objective is

\[
 s+\sum_{v:p_v\ge s}z_v-\sum_{v:p_v<s}z_v
 =2s-2\sum_{v:p_v<s}z_v.
\]

For every threshold `1<=s<D`, the constant vector `z_v=s/D` is feasible,
regardless of `P`, and has value

\[
 2s(D-s)/D.
\]

Therefore independently maximizing these fractional threshold objectives
and summing yields at least

\[
 \boxed{\sum_{s=1}^{D-1}2s(D-s)/D=(D^2-1)/3.}
 \tag{M6}
\]

This holds even if `P` is the total order in physical order, for which the
true maximum footrule is zero. It is a universal quadratic failure, rather
than only the logarithmic spectral failure of rank matching.

For a finite order polytope, Lagrangian minimization over a free cardinality
price has exactly this LP as its primal by linear-programming duality:

\[
 \min_\lambda\left[\lambda s+
  \max_{z\in\text{order-ideal polytope}}
     \{\text{Hamming objective}-\lambda\sum_vz_v\}\right].
\]

The inner maximum occurs at an integral ideal and is a maximum-closure
problem, but the outer cardinality price does **not** restore integrality
of the cardinality slice. It therefore retains the lower bound (M6).
Equivalently, the fractional vector is the mixture of the empty and full
ideals with expected size `s`; it satisfies expected cardinality while no
sample has that size. This clarifies the exact defect.

Simply dropping cardinality is even weaker: the empty ideal has Hamming
distance `s`, the full ideal `D-s`, and the relaxed objective is at least
`max(s,D-s)` for every threshold.

The spectral bound applies to actual ideals with exactly the correct size,
not to these mixtures. A useful polynomial certificate needs additional
valid coupling or size-sensitive inequalities. No claim is made that
exact-cardinality ideal optimization is polynomial, or that every stronger
threshold relaxation fails.

The size-independent core-reversal proof establishes the failure branch;
the root verifier is responsible for small finite matching diagnostics.
Nothing here determines the optimal asymptotic Shellsort complexity.
