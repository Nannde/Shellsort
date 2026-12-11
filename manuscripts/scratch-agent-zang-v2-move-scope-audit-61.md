# Independent audit of Zang arXiv:2607.08997v2 and its move-only scope

2026-10-10. Primary version audited: arXiv HTML 2607.08997v2, revised
September 1, 2026, Zhenghan Zang, Improved lower bounds of the time
complexity of Shellsort. Source: https://arxiv.org/html/2607.08997v2 . The local HTML is
`tmp/primary-audits/zang-2607.08997v2.html`; MathML-to-LaTeX text is
`tmp/primary-audits/zang-2607.08997v2-clean.txt`.

This audit does not repeat the existing v1 Theorem 3 audit in
`references/zang-2026-theorem-3-independent-audit.md`. It independently
checks the core Fourier inequality and v2's density consequence, identifies
necessary boundary repairs, and distinguishes descending move bounds from
arbitrary-order claims. The paper is a preprint, not an established theorem
by citation alone. HTML theorem IDs below are stable locators.

## 1. Model and version-specific scope

Section 1.1 restricts L to a strictly decreasing gap sequence. Definition 1
(`Thmdefinition1`) defines T(N,sigma,L) as the number of **swaps**, not
comparisons. Definition 2 maps a permutation to

    p(sigma,z)=sum_(i=1)^N sigma(i) z^i.

Thus a bound on T transfers to the project's standard unit insertion
moves: realize a chain insertion by adjacent gap exchanges, whose count
is its insertion displacement. The paper never provides a theorem for
arbitrary chronological orderings of the same gap set.

The v2 Introduction correctly identifies Cypher's stronger universal
bound as applying to sorting networks only. The abstract and Theorem 6
use the threshold N/(log N)^mu. A later paragraph of the Introduction
still prints N/(log log N)^c. This is inconsistent stale prose, not the
v2 proved density threshold; cite Theorem 6, not that sentence.

## 2. Theorem 1: independent proof and exact use of chronology

Choose x>0, r real, z=exp(2 pi i r), and alpha>=0 with

    ||h r||<=alpha for all gap values h>x.              (ZA1)

Assume every swap of distance >x precedes every swap of distance <=x.
Let u be the number of large swaps, v the number of small swaps, and
omega the state at their boundary. No swap need be an inversion for
this argument; it applies to any such transposition path ending at id.

Each large swap at positions i,i+h changes p by

    (a-b)(z^(i+h)-z^i),

so its modulus is <=2 pi alpha N. The whole large prefix changes p by
at most 2 pi alpha N*u.

The small suffix sorts omega using v swaps of distance <=x. Reverse
that suffix from id: total travel of all labeled tokens is at most 2xv.
Therefore its footrule satisfies

    sum_i |omega(i)-i| <=2xv,
    |p(omega,z)-p(id,z)|<=2xv.

The token-position footrule equals this position-value footrule after
reindexing by labels. The triangle inequality proves

    |p(sigma,z)-p(id,z)|<=2 pi alpha N*u+2xv
       <=2(u+v)(x+pi alpha N).                         (ZA2)

This independently validates Theorem 1 (`Thmtheorem1`) for strictly
decreasing Shellsort. In fact only one high-before-low cutoff is needed,
not complete monotonicity inside each block. Empty prefix/suffix cases
use u=0 or v=0; the article's 'largest u' notation needs this convention.

The theorem as printed assumes approximation also at h=x. ZA1 shows
that approximation at the equality boundary is unnecessary: distance-x
swaps can be included in the small suffix. This minor weakening repairs
the cutoff boundary used later in Corollary 2.

## 3. The potential-separation fact can be verified independently

The paper's Lemma 1 states a general rearrangement lemma and afterward
asserts the potential separation needed by Corollary 1. The following
short independent proof verifies the latter without relying on its
lengthy sector/integration estimates.

Assume delta=||r||>=1/N, and set z_i=z^i. The geometric sum and
sin(pi delta)>=2delta imply

    |sum_i z_i|<=1/sin(pi delta)<=N/2.

Hence

    sum_i |z_i-mean(z)|^2 >=3N/4.

At least one of the real or imaginary projections u_i has variance sum
>=3N/8. For that projection,

    sum_(i<j) (u_i-u_j)^2>=3N^2/8,
    sum_(i<j) |u_i-u_j|>=3N^2/16,

using |u_i-u_j|<=2. Assign ranks 1,...,N in ascending and descending
projection order. Their projected potential difference equals exactly
sum_(i<j)|u_i-u_j|. Since the identity projection lies between their
extremes, at least one permutation sigma satisfies

    |p(sigma,z)-p(id,z)|>=3N^2/32.                      (ZA3)

This establishes the input-dependent spectral lower independently. It
does not choose a single input simultaneously maximizing several modes.
Combining ZA2 and ZA3 proves the needed Corollary 1 with an explicit
constant, subject to the chronology above.

## 4. Lemma 2, Theorems 4/5/6: valid after small boundary repairs

Lemma 2 (`Thmlemma2`) assumes integers a_1,...,a_m, Q,M with
2 M Q^m<=N. Partition the m-torus into Q^m boxes and inspect
M Q^m+1 points k(a_1,...,a_m)/N. One box contains M+1 points. Its
smallest/largest indices differ by q with M<=q<=M Q^m<=N/2, so

    r=q/N, ||r||>=M/N, ||a_i r||<=1/Q.

This pigeonhole proof is correct.

For m=l(x,N), choose Q=floor(N^(1/(2m))) and
M=floor(N/(2 Q^m)). Then ||r||>1/(4 sqrt N) and
alpha<=2 N^(-1/(2m)). Inserting these into ZA2 gives Theorem 4's
bound, with its conservative constant 1/(4 pi).

**Corollary 2 boundary.** If x=l_(s+1), the paper's inclusive l(x,N)
counts s+1 gaps, not s. Thus it does not follow literally from Theorem 4
by that substitution. Instead apply the same pigeonhole construction
to the first s gaps and use the independently proved ZA1 with high
swaps h>x. This yields the claimed bound directly with

    D(L)=min_(1<=s<=k-1) [l_(s+1)+N^(1-1/(2s))].

Selecting one minimizing s and its one corresponding Fourier mode is
legitimate; no mixing of modes or inputs is needed. ZA3 supplies a
permutation for that mode. Therefore the content of Theorem 5 is
independently validated for k>=2:

    max_sigma T(N,sigma,L) >= c N^2/D(L).               (ZA4)

The one-gap word (1) is omitted by its printed empty minimum and must be
handled separately by the elementary quadratic inversion lower.

**Theorem 6 density consequence.** Under worst swaps O(N(log N)^mu),
ZA4 forces D(L)>=d N/(log N)^mu. For fixed epsilon>0 let

    s_N=floor(log N/((2mu+epsilon)log log N)).

First show the word eventually has more than s_N terms: if k<=s_N,
use s=k-1 and its final gap 1 in ZA4. Its denominator is at most
1+N/(log N)^(mu+epsilon/2), contradicting the assumed bound. Then
s=s_N-1 is a valid index, giving

    l_(s_N)+N/(log N)^(mu+epsilon/2)
      >=d N/(log N)^mu,
    l_(s_N)>= (d-o(1))N/(log N)^mu.                    (ZA5)

This verifies Theorem 6 (`Thmtheorem6`), including the word-length
condition implicit in its printed proof. The asymptotic o(1) threshold
may depend on epsilon; d need not. A redundant gap N at the start is
inert and can also be accommodated directly by the approximation lemma.

The theorem proves a **necessary density of large gaps** for strictly
decreasing polylogarithmic-move words, even when there are many passes.
It does not prove a universal super-N-log-N swap lower for such words.
A full gap set readily satisfies its density requirement.

## 5. Theorem 2's stated 1/d dependence should not be imported as-is

Theorem 2 (`Thmtheorem2`) allows d>=0, but its displayed lower has C/d.
At d=0 the expression is undefined. More generally, its asserted direct
proof from Corollary 1 substitutes

    x=mu N^(1-eta), r=1/r', alpha=d/r',

which produces the denominator

    2(mu N^(1-eta)+pi d N/r').                         (ZA6)

One cannot drop the first summand and assert a uniform C/d dependence
from this calculation. A safe direct consequence is

    max T >= c(lambda_1,lambda_2,mu)/(1+d)
                *N^(1+min(nu,eta)).                   (ZA7)

For fixed positive d the power exponent remains valid; the uniform
constant and d=0 endpoint need the stated correction. This audit does
not claim to refute every possible 1/d asymptotic using extra arithmetic;
it establishes that the printed 'trivial' proof does not justify it.
Existing independently checked rational-geometric applications with
fixed parameters should be judged by their own proof, not this faulty
endpoint statement.

## 6. Why the core proof cannot simply be made order-free

In ZA2 it is essential that omega is followed only by small swaps.
If small and large swaps interleave, omega cannot be bounded by their
small suffix travel. The individual small Fourier change can be order N
although its physical distance is 1.

There is a rigorous obstruction in the stronger arbitrary-transposition
model used by Theorem 1's proof. For even N, let allowed distances be
all positive even distances plus 1. Choose r=1/2, x=3/2, alpha=0. All
large allowed distances are perfectly resonant. ZA3 gives some input
with spectral difference at least 3N^2/32. An order-free extension of
ZA2 would therefore force Omega(N^2) transpositions.

Yet any permutation can be sorted using at most 3(N-1) transpositions
with these distances. Start from an arbitrary cycle-decomposition
sorting path of at most N-1 transpositions. Same-parity position swaps
already have even distance. For opposite parity positions i,j, choose
a position k adjacent to j having the parity of i. If k=i the swap
already has distance 1. Otherwise

    (i,j)=(i,k)(k,j)(i,k)

uses even, 1, even distances. Replacing every transposition gives the
claimed linear path. Thus the order-free analogue in this stronger
model is actually false.

This is not a counterexample for full-pass Shellsort: those arbitrary
transpositions need not be successful inverted compare-exchanges, nor
complete a prescribed gap sort. It precisely blocks importing the
preprint's stronger minimum-path proof into arbitrary word order without
new information about complete passes or successful swaps.

## 7. Relation to rank-cut transport

For any inverted swap a>b at positions i<j, rank cut m contributes to
the complex potential exactly when b<m<=a:

    Delta p=(a-b)(z^j-z^i)
           =sum_(b<m<=a)(z^j-z^i).

Thus the Fourier potential is an oscillatory sum of binary rank-cut
transport. It does not assert monotonicity of its magnitude or allow
separately selected rank-cut maximizers to be added.

The ordinary home-cut misplacement C_m=#{i<m:x_i>=m} is monotone under
any successful inversion swap, with exact drop

    Delta C_m=1_(i<m<=j)*1_(b<m<=a).

Consequently the generic footrule drop is twice the number of cuts in
the intersection of its physical and rank intervals. It may be zero.
For an actual zero-based example, take

    x=(8,0,1,2,3,7,4,5,6,9), Q=(9,5,1).

Gap 9 does nothing. At gap 5, the first insertion exchanges ranks 8 and
7 at positions 0 and 5. Both home ranks are to the right of the entire
physical interval, so every C_m drop is zero and the footrule does not
change. This is a successful standard insertion move, not an arbitrary
transposition artifact.

The full descending word's stronger nesting of both home ranks turns
this intersection into the whole rank interval, but generic words lack
that nesting. Neither this scalar transport identity nor ZA4 currently
produces an arbitrary-order super-N-log-N move lower.

The independently justified new interface is therefore ZA4/ZA5 for
strictly descending words or a proved high-before-low cutoff block.
An arbitrary-order extension needs a different treatment of the small
swaps that occur before later large swaps. No such extension is claimed.


## 8. Small independent audit checkpoint

Run `python verify_agent_zang_v2_move_scope_61.py`.
The verifier checks 496 spectral separation cases, 30,936 actual
insertion cutoff inequalities on n<=6, 872 allowed-distance sorting
paths, and 1,971 pigeonhole parameter cases. All checks pass. These
checks support the independent proofs above and are not evidence for
an asymptotic extrapolation or a blanket endorsement of the preprint.
