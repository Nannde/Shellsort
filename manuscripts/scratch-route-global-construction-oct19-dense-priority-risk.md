# Dense fundamental-gap priority: actual thin hazard and a short-atom obstruction

2026-10-19. Mutable research note. No registration is changed. This is not
an all-input deterministic upper bound. The positive target remains a fixed
ordinary Shellsort word with a genuinely smaller worst-moves order.

## The input-independent word law

Start with the numerical semigroup S = {0} union [N,infinity). At a step
choose uniformly from

    FG(S) = {g not in S : 2g and 3g belong to S},

execute the complete ordinary g-pass, and replace S by S + <g>. Stop when
1 belongs to S. Every selected pass is a true matching, since the same
ordinary input is currently 2g- and 3g-held. The distribution depends only
on N, not on the input. The word has at most N-1 selected gaps and ends in
a sorted state. Held gaps can be omitted without changing any checkpoint.

The definition of fundamental gaps is classical: Rosales et al.,
*Fundamental gaps in numerical semigroups*, JPAA 189 (2004), 301-313,
https://doi.org/10.1016/j.jpaa.2003.10.024 . The elementary constant bound
below is included in full; no assertion about optimal constants is needed.

## A uniform fundamental-gap count

Let F be the largest hole, gamma the number of holes, and m=|FG(S)|.
Then

    m >= F/24 >= gamma/24.                                      (FG1)

For F>=24 write F=2a+epsilon, epsilon in {0,1}, and put
b=floor((a-2)/3). For i=1,...,b, the two integers

    u_i=a-i,       v_i=a+epsilon+i

sum to F, so at least one is a hole. Every hole divides a fundamental
gap: choose its largest positive multiple that remains a hole. Since
u_i>F/3 and v_i>F/2, this produces a fundamental gap in

    {u_i, 2u_i, v_i}.

The three ranges are disjoint: u_i<a<v_i, and
2a-2b > a+epsilon+b because a-3b>=2>epsilon. Within each range the map
from i is injective. Thus the b chosen fundamental gaps are distinct.
Here b>=F/12 for F>=24. For 1<=F<24 the nonempty set FG(S) gives
m>=1>F/24. This proves (FG1). The case S=all nonnegative integers is
terminal and requires no choice.

## Same-history conditional thin cost

Fix any actual history up to a step, including its ordinary permutation.
Across ALL physical gaps, there are at most r N inverted pairs of global
numeric rank span at most the positive integer r: for each smaller value
there are at most r possible larger values. In a matching g-pass each
success is exactly one such currently inverted pair at physical lag g;
there is no acquisition within that pass. Therefore, with U_t(r) its
number of actual successful exchanges of numeric span <=r,

    E[U_t(r) | history] <= r N / |FG(S_t)|
                        <= 24 r N / gamma_t.                    (FG2)

Each selected gap was a hole and becomes held, so gamma strictly
decreases. The positive integer sequence gamma_t has no repeated values.
Consequently the ENTIRE actual word satisfies

    E sum_t U_t(r) <= 24 r N H_(N-1).                            (FG3)

No independent rank-threshold histories or word averages on different
inputs were substituted. In particular (FG3) gives a genuine common
O(N log N) expected bill for all global-unit successes of this dense law.
This is a component estimate, not an improvement over the already proved
519.1 full-cost expectation for its different sparse cooling law.

The elementary exponential consequence also has its actual scale. Since
0<=U_t(r)<=N/2, convexity on this interval and (FG2) imply for lambda>0

    E exp(lambda sum_t U_t(r)/N)
       <= exp(48 r (exp(lambda/2)-1) H_(N-1)).                   (FG4)

One way to justify the product in the adaptive history is to include the
predictable compensator 48r(exp(lambda/2)-1) sum_t 1/gamma_t. Its total
is bounded deterministically by the harmonic number. Thus constant-r
cost at scale N log N has polynomial, not exp(-c N log N), tail from
this argument. A variance bound of order N per matching pass cannot
silently be treated as independent randomness at N separate sites.

## Why this particular high-entropy law cannot supply the naive strong union bound

The law supports any prescribed pure {2,3}-smooth parent-respecting word:
at each step its next gap is fundamental in the current semigroup, and
any already-held prescribed gap may be omitted. It can therefore select
the pure-smooth hard word as its entire selected prefix, terminating as
soon as that word acquires 1. There are O(log^2 N) such selected gaps and
each conditional choice has probability at least 1/(N-1). Hence this
single short selected-word atom has probability at least

    exp(-O(log^3 N)).                                           (FG5)

The one-input Apéry-cube construction and its whole parent-respecting
orbit in scratch-root-oct19-actual-apery-cube-layer.md give costs
Omega(N log^2 N) along a growing sequence of N. Thus, for every fixed
C, the bad-cost event W>C N log N under this law has probability at
least (FG5) on that source for all sufficiently large members. A claimed
uniform exp(-c N log N) bound for this law is false. Extra entropy in
other, longer words does not remove the mass of a short bad atom.

This does not rule out selecting a good word by a more refined argument,
and does not rule out another support that excludes short bad prefixes.
The next construction must enforce actual rough-core work before
conductor-reducing smooth shortcuts, while paying its ordinary moves.
Uniform numeric dyadic full-band laws have separate existing boundaries
(387 and scratch-root-first-band-word-risk-boundary.md); their mere
larger entropy is not a proof either.
