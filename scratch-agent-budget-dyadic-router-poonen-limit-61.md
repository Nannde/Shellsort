# Subtarget budgets with gcd-breaking routers: a precise limit of coarse local sources

2026-10-11. New independent analytic limitation proof and actual-source
audit. No registered note or verifier edited. This refines the bare
truncated-Pratt example: that bare family has a strong common-divisor
source, so failure of the formal Lemma-18 threshold alone is not a limit
of every branch of Poonen's construction.

Use base-2 logs. For s>=5 put A=2^s, n=2^A, K=floor(A/s). Define

\[
 Q_n^0=\{2^a3^b<n:a\ge0,\ 0\le b\le K\},
 \quad
 Q_n=Q_n^0\cup\{2^a-1:2\le a<A\},                \tag{1}
\]

with strictly descending order and duplicates removed. The added odd
gaps will be called dyadic routers. Their number is O(A) and their
mandatory comparison overhead is O(nA).

## Budget and normalization

For standard complete insertion passes, B=sum_{q in Q}(n-q). The bare
rectangle proof gives nA^2/(6s)<=B(Q_n^0)<=2nA^2/s. Adding at most A
routers costs at most nA<=nA^2/s. Thus

\[
 \boxed{\frac{nA^2}{6s}\le B(Q_n)
         \le\frac{3nA^2}{s}\le nA^2,
 \qquad B(Q_n)=\Theta(n\log^2 n/\log\log n).}       \tag{2}
\]

This is o(n log^2 n). The schedule has no repeats, no gap>=n, and no suffix
after its first 1-pass. Every current gap is smaller than all earlier gaps,
so it is not in their positive additive semigroup.

Each pass is also actually nonredundant: for current q, put rank 0 at
position q and every other rank increasingly elsewhere. This is ordered
for every h>q but has x_0>x_q. All previous passes are no-ops and the q-pass
swaps. Thus the usual static gap-preservation simplifications leave this
family intact. Different q use different witnesses; no all-pass lower is
claimed from this observation.

## No applicable coarse formal Lemma-18 interval

For any [beta,gamma) with beta>=2, gamma<=n, and gamma>=2beta, let r be its
number of increments and a1 its smallest. Then

\[
 \boxed{r^{9r}>a_1.}                               \tag{3}
\]

Adding routers only raises r or lowers a1, so the bare rectangle proof
applies. For completeness, choose one binary multiple of every 3^b<=beta,
b<=K, in [beta,2beta). If 3<=beta<3^K, this gives r>=m=floor(log3 beta)+1
and a1<2beta<2*3^m<m^{9m}. If beta>=3^K, r>=K+1 and
9(K+1)log2(K+1)>(9/2)A>A, so r^{9r}>n>a1. The case 2<=beta<3 contains
two small increments and also fails. This proves (3) without order or
trajectory assumptions.

This remains true after local additive-generator pruning within the
cutoff beta. Every scheduled q in [beta,2beta) is indecomposable as a sum
of two or more positive generators each at least beta. Any such generating
description must retain q itself. In particular the Lemma-16 reduction
b_i=a1+(a_i mod a1) leaves these members unchanged, since q<2beta<=2a1.
Removing repeated or generated local gaps therefore cannot lower the
effective r below the factor-two count used in the proof. This does not
cover virtual generators below beta: adding those changes the protected
cutoff and the short-gap payer argument.

Every formally applicable Lemma-18 interval therefore has gamma/beta<2.
For ell=ceil(gamma), the existing binary certificate c n ell/(beta r^2)
is at most (5c/2)n, c=2^-17. Its r^-2 factor may be pessimistic, but B alone
has not made the existing theorem applicable at a large ratio.
For 1<beta<2 the first available increment is 2; the formal lemma's length
condition gives ell<=2^{1+1/r}/2<=2, also a bounded ratio. A cutoff beta<=1
whose protected interval contains 1 would require an already sorted source.

## Coarse local gcd shortcuts are also removed

The gcd branch of Lemma 16 is stronger than its stated threshold in a
special case: if all the local increments have gcd d>=2, an alternating
block-residue construction supplies quadratic block inversion density
without needing a1>=r^{9r}. The bare rectangle has this property far
above 3^K, since its odd gaps stop there. That must not be ignored.

In Q_n, every interval [beta,gamma) with beta>=2, gamma<=n, and gamma>=4beta
has gcd 1. Choose p to be the least binary power at least beta+1. Then

\[
 \beta\le p-1<p<4\beta\le\gamma.
\]

Indeed p<2(beta+1)<=3beta<4beta for beta>=2, including beta=2 where p=4
and p-1=3. Since beta<=n/4, p<n, so its exponent is at most A-1 and at
least 2; p-1 is one of the added routers. The interval contains the
coprime consecutive pair p-1,p, with neither on its excluded upper end.
Thus

\[
 \boxed{\gcd\{q\in Q_n:\beta\le q<\gamma\}=1
                    \quad(\gamma\ge4\beta).}       \tag{4}
\]

Any interval with gcd>=2 is narrower than a factor of 4. Even the maximal
possible binary inversion stock in ell-blocks is at most n ell/4, so the
same short-gap payment with ell=ceil(gamma) gives only O(n) per local source
at that bounded ratio. This is a ceiling for this gcd/block certificate,
not a claim that all sources on a gcd-1 interval are small.

There is also no hidden global gcd branch at a useful cutoff: for every
2<=beta<=n/2-1, the whole large-gap prefix includes n/2-1 and n/2, whose
gcd is 1. If beta>n/2-1, even a full binary stock at most n^2/4 divided
by this payer bound is O(n). For the small boundary 1<beta<2, any interval
reaching 3 already contains coprime gaps 2,3; a gcd>=2 interval must end
at or below 3 and has bounded ratio. If beta<=1 and the interval contains
the mandatory gap 1, a fixed-image source has no inversions. Thus neither
small-beta conventions nor a global-prefix gcd restore a coarse certificate
of either specified type.

Likewise every adjacent record ratio is at most 2 because all binary powers
are present. A one-jump closed-atom certificate nH/q is O(n). Distributing
physical mass among disjoint rank-ordered copies supplies at most n times
the largest local per-position coefficient, hence cannot sum full-n
certificates across scales.

## One common binary reserve is actually routed away cheaply

There is an exact same-input trajectory showing why it is insufficient to
use the large even-gap prefix's global parity reserve without accounting
for the added router. Put m=n/2 and use the binary word (1,0)^m. Its ordinary
binary inversion inventory is m(m+1)/2=Theta(n^2).

The largest odd router is h=m-1. All gaps above it are even: 3^K<2^{2K}
<=2^{A/2}<m-1, and all other odd routers are smaller. Every even gap fixes
the parity word. Therefore the initial binary word reaches h unchanged.

The complete h-sort changes it to

\[
 0^{m-1}\,1\,0\,1^{m-1},                         \tag{5}
\]

using exactly n/4+1 successful exchanges. To check this, the h-chains
beginning at positions 0 and 1 have length three, with words 101 and 010;
each uses one exchange. All other chains have length two, and precisely
the even-starting chains are 10. Counting them gives n/4+1. The resulting
word has exactly one inversion, at the adjacent positions m-1,m.

Every later gap>=2 fixes (5); the final 1-pass uses one more exchange. Hence

\[
 \boxed{\text{cross-threshold swaps paying the parity source}
            =n/4+2=O(n).}                          \tag{6}
\]

This can be made a distinct-rank same input: give odd positions the low
ranks increasingly, even positions the high ranks increasingly. Threshold
projection commutes with complete gap sorting, so the crossing count in
(6) is unchanged even if internal low/high rank comparisons incur many
additional moves. In fact the h-pass itself has exactly its stated crossing
swaps; earlier even passes are completely ordered on this refinement.

Equation (6) is **not** an upper on total moves of that permutation or
the schedule. It proves that this particular common binary source loses
its stock through O(n) long-router payments. The denominator in a claimed
short-gap reserve bound cannot omit h simply because almost all high gaps
share the even image.

## What the budget reduction does and does not force

This family survives repeats/redundancy/first-1 normalization with subtarget
mandatory overhead. It has no large adjacent jump, no coarse interval
satisfying the formal Lemma-18 threshold, and no coarse local gcd shortcut.
A natural full-mass parity source is explicitly paid cheaply by a router.
Therefore these particular one-window, one-jump, or unprotected parity
source deductions do not follow from B<=n log^2 n alone.

This is not a universal obstruction to common rank flags. A new source
could use the actual arithmetic and routing while discarding Poonen's
all-large-gap/block barrier. Nor does it establish sharpness of r^-2 or
necessity of r^{9r} for every possible Frobenius witness. Those local losses
require a stronger theorem or different compatible source, not just the
numerical B budget. The actual worst comparison cost of Q_n may greatly
exceed its mandatory overhead.

## Independent audit

`verify_agent_budget_dyadic_router_poonen_limit_61.py` computes exact budgets
for s=5,...,8. It audits all real factor-two and factor-four windows via
the rational breakpoints q,q/2,q/4 and representatives between them, checking
the failed formal threshold and the explicit coprime pair. Separate smaller
actual distinct-rank trajectories verify every crossing count in (5)--(6)
and every pass's nonredundancy witness. All four exact large-parameter
families passed: 11,081 distinct gaps,
23,078 factor-two threshold-window audits, and 23,046 factor-four coprime
window audits. There were 468 added routers. Six independent actual
distinct-rank parity trajectories n=16,...,512 paid 264 crossing swaps
with exactly the formulas above; 130 separate pass nonredundancy witnesses
also passed. Total distinct-rank moves were recorded only to distinguish
them from crossing payments, not used for any asymptotic upper.
