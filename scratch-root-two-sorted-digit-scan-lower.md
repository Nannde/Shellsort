# A digit/scan tradeoff for every fixed two-sorted Shellsort merger

2026-10-11. Root independent corollary of the exact integer-fold action. This note concerns moves and actual key comparisons in the two-sorted input class, with a common fixed word. No Lean verification or literature priority claim. Frozen sources are unchanged.

Let m=floor(N/2), M=floor(m/2), and assume M>=2. Normalize a universal merger to strictly descending odd gaps ending in 1, using the proved retained-2-sortedness rule. Write p for the number of its gaps q<=m; thus p>=1. If an unnormalized word is given, deletion of inert passes preserves moves and output and decreases comparisons, so every lower below also applies to it.

For an integer edge e, the exact fold has centered quotient d=floor((e+(q-1)/2)/q), next edge u=(-1)^d(e-qd), and fee |d|. Centered remainder implies |u|<=|e|: d=0 gives equality, while for d!=0 the nearest centered remainder has magnitude at most |e|. Therefore, on starting edges e=1,...,M, every q>m is inert at every stage, because |e_current|<=M<q/2. Only the p smaller gaps contribute.

Define K=max_(1<=e<=M) A_w(e). Every trajectory finishes at edge zero because the word ends in gap 1. Its signed quotient vector (d_1,...,d_p) uniquely determines its initial edge: reverse the exact equation

    e_(i-1)=q_i d_i+(-1)^(d_i)e_i,

starting from e_p=0. Thus the M different initial edges have M distinct digit vectors, each of total absolute digit weight at most K.

Encode a signed integer vector by listing |d_i| copies of its signed coordinate i, in increasing coordinate order, then padding with zeros to length K. This is an injection into strings on an alphabet of size 2p+1. Consequently

    M<=(2p+1)^K,
    K>=log M/log(2p+1).                                  (DS1)

The exact worst-move formula gives a direct same-input lower. Choose j<=M of fee K and take the single original rankword B^j(AB)^(m-j)A^(j+epsilon). Its cost is at least (m-j)K, hence

    max_x W_w(x)>=(m-M) log M/log(2p+1).                  (DS2)

This does not sum incompatible per-pass maxima. The quotient code describes all test edges, and the explicit rankword pays at the single most expensive one.

For each pass q<=m, ordinary insertion on any array makes at least one key comparison per nonroot chain element: C_q>=N-q>=m. Therefore on every input, and in particular on the word's worst input,

    max_x C_w(x)>=mp,
    max_x C_w(x)>=max_x W_w(x).

Together with DS2 this is the nonasymptotic tradeoff

    max_x C_w(x)>=max{mp, (m-M) log M/log(2p+1)}.          (DS3)

Set L=log M. For sufficiently large M, if p>=L/log L the first term is at least mL/log L. Otherwise 2p+1<=3L, and log(2p+1)<=2log L for L>=3. Since m-M>=m/2, the second term is at least mL/(4log L). Thus every fixed merger, and its optimum, satisfy

    beta_(2,C)(N)=Omega(N log N/log log N).               (DS4)

The known powers-of-three word gives O(N log N); the remaining restricted comparison gap is one loglog factor. DS4 is stronger than the Poonen-to-merger transfer registered in section272, but only addresses this input class and is not a stronger universal arbitrary-input lower than Poonen's quadratic-log scale.

There is a precise consequence for the standard binary recursion as well. In its first stage every gap is even, it completely sorts both parity classes, and it therefore reaches a completed gcd=2 barrier. Every two-sorted output has a prefix-cost-maximizing original preimage by the previously proved cost/output independence. Actual comparisons or moves attain the sum of the prefix maximum and the suffix merger maximum. Recursing gives exact addition of all merger stage maxima for this specific recursive family. Using DS4 at every sufficiently large dyadic size forces

    worst comparisons of binary recursive fixed mergers
       =Omega(N (log N)^2/log log N).                    (DS5)

The sum is over compatible same-input extrema at completed barriers; it is not merely a sum of upper-bound certificates. In particular this binary recursive family cannot match Poonen's N(logN/loglogN)^2 scale, regardless of optimizing each fixed merger. This excludes only that structured family. Interleaving nonmultiple gaps before a barrier, different arities, or words with no such barrier are outside DS5. The unrestricted optimum remains open.

DS2 alone does not yield a universal Omega(NlogN) move bound: p can grow with N and the scan payment is a comparison payment. Neither a pure-three minimizer nor a universal first-hit capacity is asserted.

The independent verifier audits signed quotient inversion, canonical code injectivity, exact one-parameter worst values, actual insertion witnesses, and scan baselines across finite reduced words. The infinite asymptotic conclusion follows from the explicit code and split on p, not extrapolation from enumeration.
