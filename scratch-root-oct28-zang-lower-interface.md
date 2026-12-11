# External lower-bound interface: polynomial potential for strictly decreasing schedules

2026-10-28. This note records a current external result, with scope kept
separate from the project's internally proved certificates. Source:
Zhenghan Zang, "Improved lower bounds of the time complexity of shellsort",
arXiv:2607.08997 (2026-07-10), https://arxiv.org/abs/2607.08997.
The paper is not formally verified here; the statements below are used only
as a literature interface and not as a replacement for an internal proof.

## Z1. Theorem-5 form

For a strictly decreasing schedule

    L=(l_1>l_2>...>l_k=1),   l_1<N,

let T_L(N) be worst-case successful swaps (the paper's swap count; for
complete insertion this is the successful-shift count). The paper's Theorem
5 states that there is an absolute C_1>0 such that, for all large N,

    T_L(N) >= C_1 N^2 /
      min_{1<=s<=k-1} ( l_{s+1} + N^(1-1/(2s)) ).             (Z1)

Its proof uses a unit-circle polynomial potential p(N,sigma,z), a root of
unity z selected by a simultaneous Diophantine approximation lemma, and a
bound on the change of p under a permitted swap. The denominator records the
number of early gaps that can be simultaneously close to the chosen phase;
no assumption of a fixed geometric schedule is made in (Z1).

## Z2. Consequence for polylogarithmic strictly decreasing families

Suppose a sequence of strictly decreasing schedules L_N has worst-case
TOTAL, and hence moves, bounded by

    T_{L_N}(N) = O(N (log N)^mu),    mu>=1 fixed.

From (Z1), its denominator D_N must satisfy

    D_N = Omega(N/(log N)^mu).

Fix epsilon>0 and set

    s_N=floor(log N/((2mu+epsilon) log log N)).

Apply the defining inequality D_N <= l_{s_N}+N^(1-1/(2(s_N-1)))
(with the harmless index shift when s_N<=2). Since

    N^(1-1/(2(s_N-1)))
      = N exp(-log N/(2(s_N-1)))
      = O(N/(log N)^(mu+epsilon/3)),

for large N the approximation term is o(N/(log N)^mu). Therefore

    l_{s_N}=Omega(N/(log N)^mu).                         (Z2)

This reproduces the paper's Theorem 6 in the notation used here. It is a
shape constraint: a near-linear worst-case strictly decreasing family must
retain many macroscopic gaps. It does not provide an upper bound, does not
cover arbitrary nonmonotone or repeated words, and does not determine the
optimal exponent.

## Z3. Relation to the current project

The new dyadic strict-decreasing construction in dyadic-shellsort-average/
uses Theta(log N) bands and is an average-input result. Z1--Z2 do not
contradict it: they concern worst-case moves of each fixed schedule, while
the audited construction controls WORD expectation pointwise in each input
and then selects a word only for uniform original-INPUT expectation.

Z1 also does not close the main objective. Poonen's unrestricted comparison
lower bound remains stronger in the all-schedule setting at
Omega(N(log N/log log N)^2), while Pratt gives O(N log^2 N). The missing
piece is still a matching deterministic upper or a matching lower for every
legal schedule, including nonmonotone/repeated words and the actual
comparison/scan accounting.

No internal verifier or frozen registered section was modified by this note.

## Z4. Direct geometric-decay corollary

The denominator form also recovers the familiar stretched-exponential
obstruction for a genuinely geometric strictly decreasing family. Suppose
there are constants a>0 and s_0 such that, throughout the relevant prefix,

    l_{s+1} <= N exp(-a s).

Choose s=ceil(sqrt(log N/(2a))) (and assume s_0 is below this value). Then

    l_{s+1} <= N exp(-sqrt(a log N/2)+O(1)),
    N^(1-1/(2s)) <= N exp(-sqrt(a log N/2)+O(1)).

Theorem (Z1) therefore gives

    W_L^*(N) >= N exp(sqrt(a log N/2)+O(1)).

This is only a schedule-shape corollary of the external theorem; it is not
used as a new unrestricted Shellsort lower. It explains why the audited
strictly decreasing average construction deliberately keeps several odd gaps
inside each dyadic band rather than following one sparse geometric chain.