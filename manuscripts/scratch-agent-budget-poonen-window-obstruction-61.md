# A subtarget comparison budget does not force an applicable coarse Poonen source

2026-10-11. Independent infinite-family limitation proof and verifier.
Frozen notes and the shared manuscript are unchanged. This addresses the
mandatory-budget reduction, not the already audited universal comparison
lower, and not a claimed upper for actual Shellsort moves.

Use base-2 logs for the parameterization. Put A=log2 n. The target scale
n A^2 agrees with n ln^2 n up to an absolute constant. The mandatory key-
comparison budget for standard complete insertion passes is

\[
 \mathcal B(Q)=\sum_{q\in Q}(n-q).
\]

## Infinite normalized schedule family

For an integer s>=5 let

\[
 A=2^s,\quad n=2^A,\quad K=\lfloor A/s\rfloor,
 \qquad
 Q_n=\{2^a3^b<n:a\ge0,\ 0\le b\le K\},           \tag{1}
\]

processed in strictly descending order. Then

\[
 \boxed{\frac{nA^2}{6s}\le\mathcal B(Q_n)
              \le\frac{2nA^2}{s}\le nA^2.}        \tag{2}
\]

Thus B=Theta(n log^2 n/log log n)=o(n log^2 n). This is below the matching
comparison target, so the obstruction is not merely full Pratt already
paying its target by overhead.

Proof of (2): for each b<=K there are at most A binary exponents a, giving
at most A(K+1)<=2A^2/s gaps. This proves the upper. Since s>=4, K<=A/4,
and 3^K<2^{2K}<=2^{A/2}. For every b<=K and 0<=a<=A/2-2 the gap is below
n/4, hence below n/2. There are (K+1)(A/2-1)>=(K+1)A/3 such gaps and each
costs at least n/2 mandatory comparisons. Also K+1>A/s. This proves the
lower with the stated constants. Distinct (a,b) give distinct gaps.

The usual normalization rules do not eliminate this family:

* There are no repeats or gaps at least n.
* Its first 1-pass is its last pass, so there is no later suffix to delete.
* No new gap is a nonnegative sum of earlier gaps: it is smaller than every
  earlier positive gap.
* More strongly, no pass is universally a no-op after its prefix. For any
  current q, put rank 0 at position q and put all other ranks increasingly
  on the other positions. This permutation is h-ordered for every h>q:
  an earlier h cannot point from a nonnegative position into position q.
  Its prefix therefore does no swaps, yet (0,q) is inverted and the q-pass
  performs a successful exchange.

The last assertion is an actual-input nonredundancy witness for each pass,
not merely a semigroup statement. It does not mean one input makes all
passes costly simultaneously.

## Factor-two intervals fail the existing applicability threshold

Take any real interval [beta,gamma) with 2<=beta, gamma<=n, and gamma>=2beta.
Let r be its number of scheduled increments and a1 its least increment.
Then

\[
 \boxed{a_1<r^{9r}.}                               \tag{3}
\]

Thus no such interval satisfies the r^(9r) threshold in Poonen's Lemma 18.

To prove (3), it suffices to count the factor-two subinterval [beta,2beta).
For each 0<=b<=min(K,floor(log3 beta)), choose the least binary exponent
a>=0 with 2^a3^b>=beta. This gives a distinct gap below 2beta. The b=0
choice also proves a1<2beta.

If 3<=beta<3^K, put m=floor(log3 beta)+1. Then r>=m>=2 and

\[
 a_1<2\beta<2\cdot3^m<m^{9m}\le r^{9r}.
\]

The middle inequality is immediate for m>=2, since m^{9m}>=2^{9m} and
(2^9/3)^m>2. If 2<=beta<3, the interval contains at least two gaps (2,3
when beta=2; 3,4 when beta>2), while a1<=3. Again r^{9r}>a1.

If beta>=3^K, there are at least K+1 choices, so r>=K+1. Because K+1>A/s
and s>=4,

\[
 \log_2(K+1)>s-\log_2s\ge s/2,
 \qquad 9(K+1)\log_2(K+1)>\tfrac92 A>A.
\]

Therefore r^{9r}>= (K+1)^{9(K+1)}>2^A=n>a1. This completes (3) for every
interval, independently of its order in the actual schedule.

This demonstrates the precise budget limitation: even after normalization
and even with overhead o(n log^2 n), the numerical budget does not force
one multiplicatively coarse interval to satisfy the existing local source
threshold. The dense logarithmic occupancy can be arranged in a narrow
exponent rectangle, without the full Pratt overhead.

## Ceiling for this particular local certificate

For the existing Section-10 construction, choose an interval [beta,gamma),
set ell=ceil(gamma), and apply Lemma 18 to its r>=1 increments when all
its hypotheses hold. The audited binary-reserve refinement supplies the
numerical move certificate

\[
 c\,\frac{n\ell}{\beta r^2},\qquad c=2^{-17}.
\]

By (3), every applicable interval with beta>=2 must have gamma<2beta.
Consequently ell/beta<2+1/beta<=5/2, and its supplied certificate is at most
(5c/2)n. For beta<2, the lemma's first-increment and length conditions
likewise keep ell bounded: beta<=1 includes the invalid increment 1;
for 1<beta<2 the first increment is 2 and ell<=a1^(1+1/r)/2<=2.

Thus the single-interval Lemma-18 certificate is O(n) on this infinite
subtarget-budget family. Empty intervals cannot yield large record ratios
either: Q_n contains every binary power below n, so consecutive gap ratios
are at most 2. A one-jump closed-atom source nH/q is therefore O(n).

Disjoint consecutive rank-ordered copies of the local interval sources
still supply only n times the largest per-position coefficient; distributing
physical mass cannot turn this linear certificate into a sum of full-n
certificates. That is the independently audited mass constraint from
`scratch-agent-poonen-multiscale-source-scope-61.md`.

These are ceilings on **specified lower-certificate methods**, not upper
bounds on actual Shellsort cost. The schedule may have much larger actual
worst cost. It may also admit a stronger source construction using selected-
gap geometry or actual routing. The existing Lemma-18 statement's failure
here does not say a better Frobenius theorem is impossible.

## Implication for common-source and rank-flag work

The budget B controls how many passes lie below a fixed fraction of n; it
does not supply the arithmetic sparsity or source protection/completion
needed by a rank flag. The example exhibits both bounded adjacent record
ratios and failure of every coarse Lemma-18 interval, with fully normalized
word and subtarget overhead. It therefore blocks deriving a matching
comparison lower solely by extracting one coarse local witness from B.

The old all-large-gap/block barriers cannot simply be stacked: they limit
the fine witness's total initial inversion inventory and exclude sufficiently
coarse reserves, regardless of the mandatory budget. The moving-support
payment lemma removes one accounting gate, but does not construct one
compatible source of the needed magnitude. A matching proof must improve
the local r^-2/threshold lemma using extra arithmetic information, or build
and pay a genuinely multiscale common source. Nothing in (1)--(3) excludes
such an upgrade.

This note does not prove that r^-2 density is sharp, nor that r^(9r) is a
necessary condition for every possible source. It proves that the B-budget
alone cannot ensure applicability of the presently audited lemma at a
coarse scale, even on a strict subtarget-budget family.

## Independent verification

`verify_agent_budget_poonen_window_obstruction_61.py` enumerates the exact
schedule and integer mandatory budget for s=5,6,7,8. It audits every possible
real factor-two window through the breakpoints q and q/2 and representatives
between them, checking the density and the failed threshold. Smaller
instances independently check every pass's actual nonredundancy witness.
The infinite statements follow from the inequalities above, not a finite
fit. Audit totals are recorded after running it.
