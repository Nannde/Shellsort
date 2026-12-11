# Whole-word sparse-support price and the compulsory nonunit rank excess

2026-10-19, root continuation. This is an actual-history inequality for a
complete sorting word, not a new asymptotic Shellsort upper. It identifies
where a large whole-word move bill must originate. No frozen file is
changed, and no Lean or external verification is claimed.

Let S be the set of gaps that occur in a fixed word (repetitions allowed).
Let D_h(x) count ordinary inversions between physical positions distance h.
Write I_S=sum_{h in S} D_h, I_notS=sum_{h notin S} D_h. All indices below
are ordinary finite physical positions; there is no cyclic padding.

For a literal inverted exchange at physical sites i<j, with keys a>b,
put delta=a-b, and let k count the keys strictly between b and a whose
physical sites are strictly between i and j. Its contribution to ordinary
Inv-drop is 1+2k. A unit-rank exchange (delta=1) changes only the relative
numeric order of these TWO PHYSICAL SITE tokens: every other numeric
comparison is unchanged. This is distinct from a unit physical-distance
exchange; an adjacent insertion exchange need not have delta=1.

Consequently, if the entire word has only unit-rank successes, every
unexecuted gap that holds at the end already held at entry. For a full
sort, any two coprime omitted gaps a,b therefore give an initial cofinite
order, hence W=Inv(entry)=O(ab N). In particular, the Pratt support omits
5 and 7, so its whole-word all-unit histories have only O(N) moves. A
large unit-only LOCAL bank still can occur: the surrounding actual
acquisition/history then cannot itself be all-unit.

There is also a mixed-history signed price. Set V=I_S-I_notS. Every
success has its own physical gap in S. Its own inversion deletes one
unit of V. Swapping keys of numeric rank span delta can alter only the
two comparisons with each of the delta-1 intervening numeric keys.
Their total possible increase in V is at most 2(delta-1). Thus

    Delta V <= -1+2(delta-1),
    W_whole <= V(entry)+2 sum_actual_successes(delta-1).       (SS1)

This telescopes over the actual microexchanges of arbitrary complete
insertion passes. The last V is zero because the word sorts. No order
of independently extremal intermediate arrays is substituted.

For a uniformly sparse gap family, V(entry) has a linear upper bound.
Suppose for all integer t>=M>=16 that

    #{g in S:g<=t} <= t/8.

Process support gaps g>=M in increasing order. For each g choose two
DISTINCT fresh missing gaps u_g,v_g with u_g+v_g=g. If s=#(S intersect
[1,g]), the forbidden set (support plus previously used summands) has
at most 3s elements. At most 6s choices of u are forbidden by membership
of u or g-u; one extra choice has u=g-u. Because 6s+1<g-1 for g>=16,
a fresh admissible pair exists. All chosen summands are missing support
gaps and occur in just one pair globally.

Transitivity gives D_g<=D_u+D_v for u+v=g: an inverted endpoint pair
has an inverted edge along its two-step physical path. Summing these
inequalities over the fresh pairs yields

    sum_{g in S,g>=M} D_g <= I_notS,
    V(entry) <= sum_{g in S,g<M}D_g <= (M-1)N.

Therefore, uniformly in the input, repetitions and gap order,

    W_whole <= (M-1)N + 2 E_whole,
    E_whole=sum_actual_successes(delta-1).                    (SS2)

For the 2,3-smooth support one may take M=2^16. Indeed its counting
function is bounded by (1+log_2 t)(1+log_3 t), whose ratio to t decreases
from that point and is below 1/8 there. The exact M is not significant.
The same statement applies to any uniformly zero-density support family
with a common sufficiently sparse threshold. A threshold depending on N
cannot be called a constant in the resulting asymptotic bound.

A refinement exposes the ordinary inversion refund rather than hiding it.
For any positive integer K, suppose the density is small enough to choose
K fresh missing summand pairs per large support gap, with every summand
used once over ALL these pairs. The sufficient condition
#(S intersect[1,t])<=t/(8K+8), t>=M>=16 is conservative and uniform.
Then K sum_large D_g<=I_notS. Use V_K=I_S-I_notS/K. For a success,
outside the exchanged physical interval an intervening numeric key can
increase V_K by at most 1+1/K; inside it can increase V_K by at most 2/K.
Hence, with the SAME actual k as in the ordinary inversion identity,

    Delta V_K <= -1+(1+1/K)(delta-1)-(1-1/K)k,
    W <= (M-1)N+(1+1/K)E-(1-1/K) sum_successes k.              (SS3)

Here sum k=(Inv(entry)-W)/2 for a full sort. The loss in SS3 is genuine
numeric rank excess, rather than an arbitrary count of endpoints or an
initial harmonic capacity. It remains UNPAID in a worst-case upper.
Combining SS2 with a gross Q-drop price by itself improves constants
only. Neither SS2 nor SS3 proves o(N log^2 N), bounds E by O(N log N),
or settles comparisons/scans. Its constructive use must come from a
whole-history estimate of this real excess/inside-refund combination.

Fresh root calibration: 900 literal insertion histories, N=2,...,10,
random ordinary inputs and descending 2,3-smooth support, checked every
microexchange's signed change and SS1. Terminal exit0. The all-size proof
is the two-comparison accounting and globally fresh summand assignment;
these finite runs are not an asymptotic certificate.
