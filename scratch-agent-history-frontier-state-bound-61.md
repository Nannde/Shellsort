# History-frontier and footrule-area bounds for exact ideal-state oracles

2026-10-10. Independent note; shared main text unchanged. These bounds
control exact oracle state counts. They do not establish cheap prefixes.

## Exact uncertainty frontier, with cardinality refinement

For a token v in a closed poset P on D tokens, define the attainable rank
endpoints (ranks are zero-based)

`l_v=#Pred(v)`, `u_v=D-1-#Succ(v)`.

Both endpoints are exact: put all predecessors first then v for the lower,
or v immediately before its successor filter for the upper. Every intervening
rank is possible by connectivity of the extension graph. At threshold t,
an ideal of cardinality t is forced to include

`A_t={v:u_v<t}`,

and to exclude `{v:l_v>=t}`. The remaining uncertainty frontier is exactly

`U_t={v:l_v<t<=u_v}`, `b_t=|U_t|`.

This endpoint convention is essential: a token with fixed rank r is included
at t=r+1, excluded at t=r, and never uncertain. For any existing ideal at
that cardinality, put `k_t=t-|A_t|`. Then

\[
 \boxed{\#\{P\text{-ideals of size }t\}
 \le\binom{b_t}{k_t}\le2^{b_t}.}
 \tag{F1}
\]

The proof simply injects an ideal into its subset of the uncertain tokens;
that subset has fixed size k_t. Values `k_t<0` or `k_t>b_t` cannot occur
because every finite poset has an ideal of each cardinality. This is a safe
counting upper, not an assertion that every uncertain subset is an ideal.
Summing (F1) for t=0,...,D bounds all ideal states in the exact global oracle.

## Completed-prefix genus bound uses current physical positions

Let pi be the actual physical token word after completed prefix Q, with
semigroup S, truncated hole count

`g=|[1,D)\S|`, `H(x)=|[1,x]\S|`.

By the exact history-forcing theorem, current token `v=pi_i` has at least
`i-H(i)` forced predecessors and at least `D-1-i-H(D-1-i)` forced successors.
Therefore its exact history interval satisfies

\[
 l_{\pi_i}\ge i-H(i)\ge i-g,
 \qquad u_{\pi_i}\le i+H(D-1-i)\le i+g.
 \tag{F2}
\]

Token names need not equal original positions, and pi need not be an
extension; additional history arcs may produce known physical inversions.
Only the forced current semigroup arcs are needed for (F2).

If `l_{pi_i}<t<=u_{pi_i}`, then

`t-g<=i<t+g`.

Thus

\[
 b_t\le\max(0,\min(D,t+g)-\max(0,t-g))\le2g,
 \qquad
 \boxed{\#\text{ideal states}\le(D+1)4^g.}
 \tag{F3}
\]

This needs only truncated genus, even if S has gcd greater than one or a
global infinite genus. A finite global genus g supplies the same upper.
When g=0 the frontier is empty at every threshold; history forces the full
current physical total order, and there is exactly one ideal per cardinality,
giving D+1 states, not D states or a zero-state edge case.

An exact grid enumerator can therefore be parameterized by g rather than
the number of chains. A naive state DP still adds polynomial transition/
legality costs, and obtaining such a small-g completed prefix at low actual
cost is the unresolved sorting task.

## A general footrule/area state bound without small genus

Let pi and P be arbitrary, and suppose a certified upper U is available for

`F*(pi,P)=max_{L extends P} sum_v|pos_pi(v)-rank_L(v)|`.

For any P-ideal I of cardinality t, define its physical binary inversion area

\[
 A(I)=\sum_{v\in I}\operatorname{pos}_\pi(v)-t(t-1)/2.
\]

**Area lemma.** `2A(I)<=U` for every ideal I.

Extend I first, then its complement, to a total extension of P. The sum of
signed physical-rank displacements over I is A(I), since its assigned ranks
are exactly 0,...,t-1. Over the complement it is -A(I), because the global
sum is zero. The triangle inequality on each group gives footrule at least
2A(I), proving the claim. Indeed 2A(I) is the minimum possible footrule among
all unrestricted rank assignments having I as their lowest t tokens: assign
increasing ranks in physical order within I and within its complement.

Binary words with t low entries and area a correspond bijectively to integer
partitions of a whose Ferrers diagram fits the t by (D-t) rectangle. Hence
the number of ideals at threshold t is at most the number of partitions of
all integers up to floor(U/2). For A>0, the standard generating product gives

\[
 \begin{aligned}
 \sum_{a\le A}p(a)
 &\le e^{sA}\prod_{j\ge1}(1-e^{-sj})^{-1},\\
 \log\prod_{j\ge1}(1-e^{-sj})^{-1}
 &=\sum_{k\ge1}\frac1{k(e^{sk}-1)}
 \le\frac{\pi^2}{6s}.
 \end{aligned}
\]

Choose `s=pi/sqrt(6A)`. Taking A=floor(U/2) proves the generic bound

\[
 \boxed{\#\text{ideal states}\le
 (D+1)\exp\!\left(\pi\sqrt{U/3}\right).}
 \tag{F4}
\]

At U=0 each threshold has only the physical initial segment, so the same
formula holds with exponential factor 1. This argument is valid even for
history with temporal rebirth and pi not an extension. It uses no rank
interval assignment relaxation, and retains a joint selected-set area.

In particular an actual terminal certificate U=O(D log D) yields an exact
oracle with at most exp(O(sqrt(D log D))) states up to polynomial factors.
This is subexponential, not polynomial. It supplies no cheap prefix and
does not remove the need for structural Bellman compression.

## Spectral softness alone does not make ideal enumeration polynomial

The §116 sorted-input spectral family has all prefix gaps greater than m,
`D=Theta(m log m)`, and true `F*=Theta(Dm)`. Its first m physical tokens are
minimal and mutually incomparable in the exact semigroup poset: no positive
semigroup difference is below m. Therefore every subset of those m tokens
is itself an ideal, giving at least 2^m distinct ideal states. At cardinality
floor(m/2) alone there are at least `2^m/(m+1)` ideals.

Moreover its semigroup covered-distance count is below sqrt(m), so every
token has `l_v<sqrt(m)` and `u_v>D-1-sqrt(m)`. Thus `b_t=D` throughout the
large central range `sqrt(m)<t<=D-1-sqrt(m)`. Exact rank intervals alone
cannot narrow its frontier despite the spectral footrule gain.

This proves a genuine obstruction to **enumerating ideals** using that
spectral gain: there are exp(Omega(D/log D)) states. It does not rule out
a compressed max-plus/SDP certificate such as the structured height method,
which works without listing all ideals. It also does not claim that every
near-linear-footrule family has exponential state count; the exhibited
spectral family is only soft at scale m, not at O(log D).

An independent inline audit checked all 2,141 input/descending-prefix cases
through D=5, including nonidentity routing histories. It enumerated 22,978
legal ideals, verified every frontier/binomial level count and the truncated
genus inequality `b_t<=2g`, and checked nonnegative physical ideal areas.
All passed. The partition bound and footrule-area proof are analytic; no
floating-point optimizer or asymptotic extrapolation enters.
