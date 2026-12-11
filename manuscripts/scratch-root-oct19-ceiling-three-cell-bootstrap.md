# Ceiling moduli give a three-cell all-N bootstrap, including powers of two

2026-10-19. Unregistered conditional improvement of the already-paid
compression bootstrap. The missing compression MOVE fee is still missing.
This note does not assert a new achieved Shellsort asymptotic bound and is
not a stopping result. It removes an unnecessary extra coarse-cell factor.

## CB1. Choose the modulus ABOVE the square-root target

Suppose a computable compression word P_q is available for powers of two q,
on every ordinary length initially holding q,q+1. Assume its actual shifts
are at most m p(q), and its output holds a computable cofinite semigroup
with conductor O(q). All prefix fees are included in p. The existing
finite-window extraction has padding K_q=O(q).

For target N choose the SMALLEST power of two q>=sqrt(N). Then

    sqrt(N)<=q<2sqrt(N),       q^2>=N.

Every coarse cell q^u(q+1)^v of total degree at least two is vacuous.
The only possible nonvacuous cells are q+1, q, 1. Execute the same
genuine paid macro U_q, in that order, on their local chains. At q+1
and q its two parents are vacuous; at 1 both parents have truly been
completed. Thus this is a legal complete all-input sorter, not a free
assumption of the parent orders.

The local macro is the original P_q followed by an already constructed
ordinary sorter at source length n_q>K_q. Finite-window extraction gives

    D(N)/N <= 3 [p(q)+D(n_q)/(n_q-K_q)].                 CB1

The factor is 3 for powers-of-two moduli as well as for all-integer moduli.
The earlier below-target sparse-modulus choice used factor 6 when k=2;
that loss is unnecessary. Choosing q above the target does not spoil
recursion: n_q=q^s<N eventually for every fixed 1<s<2.

Consequently p(q)=O(log^b q), b<2, already gives an exponent beta<2
provided one chooses 1<s<2 sufficiently close to 1 and

    max(b, log(3)/log(2/s)) < beta < 2.

This does not prove the prefix hypothesis. In particular the new SR
uniform conductor bound supplies its O(q) postcondition, but NOT p(q).

## CB2. A near-linear source reaches the critical three-cell exponent

Let alpha=log_2(3). If the paid prefix satisfies p(q)=O(log^b q) with
some fixed b<alpha, choose

    n_q=ceil(q log^2(q+2)).

For large q this is greater than K_q and less than N. Write t=log N.
Along a recursion branch its next logarithm t' obeys

    t/2 <= t' <= t/2+2log(t+2)+O(1),
    n_q/(n_q-K_q)=1+O(1/t^2).

The recursion depth is log_2(t)+O(1), uniformly in N. For a direct proof,
take h(t)=t-A log(t+2)-D with a sufficiently large fixed A>4. For a
fixed sufficiently large base threshold, h is positive and increasing,
and h(t')<=h(t)/2 at every nonbase step. Also t'>=t/2. These two bounds
give upper and lower recursion-depth estimates differing by O(1).

The products of the padding factors 1+O(1/t_j^2) along any branch are
bounded by an absolute constant: backwards from the fixed base,
h(t_j) grows at least geometrically. The unrolled toll at level j is
at most a constant times 3^j t_j^b. Using t_j<=C t/2^j while nonbase,
and b<alpha, their sum is O(t^alpha); the base term 3^depth is of the
same order. Hence this conditional construction proves

    D(N)=O(N (log(N+2))^log_2(3)).                       CB2

Every recursive source word is constructed at a smaller ordinary N.
All three physical macros, initial compression, finite-window padding
and all N are paid. Comparisons/scans require an independent pass-count
bound; CB1--CB2 concern successful shifts only.

The remaining positive obligation is a real p(q)=O(log^b q), b<log_2(3),
or another fee sufficient for CB1. The live SR origin-bank program aims
at O(log q), which would satisfy that obligation. Neither this conditional
bootstrap nor arithmetic conductor closure substitutes for that proof.

## CB3. The initial anchor ratio need not be one

The construction also works with retained parents q,R_q where

    R_q=B(q)*q+1,       B(q)>=1 integer.

Suppose a genuinely paid compression P_q starts on EVERY Fix(q,R_q)
ordinary input, costs at most m*p(q), and outputs a computable semigroup
of conductor O(R_q). Finite-window padding is then K_q=O(R_q), using
the genuinely retained q. Choose q as before above sqrt(N), and execute
U_q on coarse cells R_q,q,1, omitting vacuous cells >=N. Every cell of
degree at least two has size at least q^2>=N. The parent orders of the
first two cells are vacuous; both parents are really completed before
cell1. Thus the SAME factor3 recurrence holds, with the new P_q and K_q.

If B(q) is at most a fixed power of log(q+2), use

    n_q=ceil(R_q*log^2(q+2)).

For all sufficiently large N this is less than N, its padding factor
is 1+O(1/log^2 q), and its logarithm is log q+O(loglog q). The CB2 proof
therefore still gives the critical exponent alpha=log_2(3) whenever
p(q)=O(log^b q), b<alpha. The input word may be precompiled with this
larger B; the input never chooses it. Initial and later node ratios
are all at least B(q), so a proved large-ratio admission could be used
from the beginning rather than paying shallow ratio-one nodes.

More generally B(q)=q^{epsilon+o(1)} has log-source contraction
(1+epsilon)/2. A fee p(q)=O(log^b q) would give any exponent beta>b
with 3*((1+epsilon)/2)^beta<1. Such a beta<2 exists for fixed
epsilon<2/sqrt(3)-1, provided b is below that beta. R_q<N and n_q<N
then hold eventually; finitely many small targets are explicit bases.

These are additional constructive parameter choices, not a proved
large-ratio MOVE fee. Holding a larger second anchor is a weaker entry
restriction, and its acquisition by the actual coarse parent macros
remains paid. Neither the change of B nor narrow physical clusters
implies a per-node constant move bound.
