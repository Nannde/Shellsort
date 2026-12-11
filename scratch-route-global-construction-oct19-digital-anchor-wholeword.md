# A fully paid digital-anchor whole word, and its remaining joint fee

2026-10-19. This gives an actual all-N standard Shell word using the
new local runner kernel, with every scan included. Its proved bound
is still O(N log²N). Its purpose is a concrete complete architecture
in which a growing shared-kernel gain would immediately improve the
final bound, without an additional unproved entry or completion step.

## DA1. An actual exponential checkpoint and its phase dictionary

At entry suppose one ordinary length-N state satisfies

    sum_keys exp(c |position-rank|/R)<=A0 N,

with fixed c,A0 and R>=1. This is true initially at R=N, since every
displacement is less than N. Inverted exchanges preserve the bound.

Choose integers d>=2, B>=2 and K=ceil(R/d). Let t=ceil(log_B K),
with t=0 if K=1. Acquire in a predetermined order the actual gaps

    K, K+1, K+B, ..., K+B^(t-1).                      (DA1)

Each request is executed by its exact-output scaled finite kernel
g*w_m from LR3--6, not by pretending that the requested order is
already free. Use the SAME finite all-original-input seed word w_m
for every request, with m>=C d log(2d). Since g>=K>=R/d, its actual
normalized runner exponential scale is at most d. LR4--5 therefore
pay the WHOLE phase:

    W_phase <= C N (t+1)[A_m/m+1],
    TOTAL_phase <= C N (t+1)[A_m/m+P_m+1].            (DA2)

The constants depend only on the fixed exponential constants. All
comparisons inside kernels, including their potentially nonmatching
last g-passes, are included. Delete only actual vacuous gaps >=N.
Kernel requests keep their exact direct-g-sort endpoints, but no
claim is made that two different requests commute.

## DA2. The exact phase postcondition

Every residue a<K has a base-B expansion with at most t digits,
using the powers1,B,...,B^(t-1). Its digit sum s(a) is at most
(B-1)t. Replacing each digit unit B^j by the GENUINELY acquired
generator K+B^j produces the retained integer

    a+K s(a).

Thus the Apéry value in residue a is at most a+K(B-1)t. The retained
semigroup has conductor at most

    R_next=K(B-1)t+1.                               (DA3)

For t=0, K=1 has actually been acquired and the phase sorts outright.
Otherwise every ordinary output displacement is less than R_next.
It follows directly that the next exponential checkpoint holds at
scale R_next with bound e^c N. One may fix A0>=e^c initially, so the
constants are the same at every phase. This is not a free exponential
localization hypothesis or a fresh optimizing input.

All scales, dictionaries, kernels, and orders are chosen before the
input. Iterate phases only when DA3 gives a definite decrease; at a
fixed small-scale cutoff acquire1 by its localized finite kernel.
The entire word sorts every original length-N input.

## DA3. A concrete shrinking parameter law and the honest global bound

For sufficiently large R put L=log(2+R), choose

    B=max(2,ceil(L)),   d=ceil(L^4),   K=ceil(R/d).

Then t=O(L/log L), m=O(d log d), log m=O(log L), and

    R_next <= C R/L²

for all sufficiently large R. (In fact the digit factor is of order
L²/log L and d is of order L^4; ceilings do not affect the stated
two-power decrease.) Hence log R decreases by at least c log L in
each phase. Taking the finite Pratt kernel has

    A_m/m+P_m+1=O(log² m)=O(log² L).

DA2 gives an actual TOTAL phase cost O(N L log L). Summing the
decreasing logarithmic scales, or comparing with
integral (L log L)/(log L) dL, gives

    TOTAL_whole <= C N log²(2+N).                     (DA4)

The fixed terminal scale costs O(N), uniformly in N, by LR6. Thus
this is a complete all-N paid baseline, not just a conditional tail.
It does not supersede Pratt's asymptotic upper bound.

## DA4. A precise growing joint gain would change the final order

DA2 independently pays the same seed budget t+1 times. For the above
law, a JOINT phase certificate of the form

    TOTAL_phase <= C N [t log d+log² d]              (DA5)

would instead give O(N L) per phase and hence the genuine final

    TOTAL_whole=O(N log²N/loglogN).                   (DA6)

Such a gain is not presently proved. It must concern the actual
common history of the whole dictionary, not independent favorable
seeds, and it must include the scans. A MOVE-only version of DA5
would improve moves alone. Uniform original-input mean or word
expectation is not enough to assert either deterministic worst bound.

The advantage of this architecture is that the remaining obligation
is exactly the shared acquisition of a growing digital dictionary;
the all-N entry, scale decrease, original-input kernel transfer,
sorting suffix, and full scan accounting are already explicit.
