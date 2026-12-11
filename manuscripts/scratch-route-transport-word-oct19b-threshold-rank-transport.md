# Rank-profile transport for a color-dependent threshold field

2026-10-19. Exact geometry for the still unresolved postcolor repricing
reserve. The root and joint agents have proved the common initial bank
but found that even an entry-optimal frozen field can have negative
whole-color generator. A different actual postfield for each color is
therefore needed. No move bound is asserted here.

Superseding live boundary: the root subsequently found a q128 entry
where the C10 harmonic MIN potential has negative generator even after
independently reoptimizing every actual postcolor. Pure postfield
repricing is therefore insufficient for that candidate. The rank
geometry below remains exact, but any use needs an additional reserve
or a changed cost/construction.
This boundary concerns the harmonic C10 cost; the original logarithmic
MIN cost is a different potential and is not refuted by that witness.

Fix q columns L_i<R_i, and a nondecreasing numerical cut field t_i.
Define the q-element sweep pool

    S_i={L_k:k<i} union {R_k:k>=i},
    r_i=#{x in S_i:x<t_i}.

The pool update S_i to S_(i+1) replaces R_i by the smaller L_i.
Increasing the cut from t_i to t_(i+1) only increases the below count.
Thus r_(i+1)>=r_i. More sharply,

    L_i<t_i<=R_i  => r_(i+1)>=r_i+1.               RT1

Hence every plateau r_(i+1)=r_i lies at an erroneous column: both own
keys lie below the cut (LR) or both lie above it (HL). The converse
need not hold because an increasing cut may add other pool keys.

## RT2. Exact response of all sweep pools to one real comparator

For a successful edge (a,b), a<=b, let L_a=A>R_b=B and exchange them.
Then

    i<=a:       S_i replaces B by A;
    a<i<=b:     S_i contains both A,B, so is unchanged;
    i>b:        S_i replaces A by B.

For a full matching color the multiset replacements superpose exactly.
They are actual endpoint changes, not independently chosen rank states.

One natural attempted transport fixes the entry ranks r_i and chooses
in each actual output pool S'_i a cut with exactly r_i keys below it.
It is always individually possible, including r_i=0,q. It need not
be possible to choose all these cuts nondecreasing: equal-rank cuts in
adjacent pools can reverse under the replacement of R'_i by L'_i.

If r_(i+1)>=r_i+1, order-statistic interlacing DOES guarantee adjacent
compatibility. For ascending pool values s_i[0],...,s_i[q-1], an
exact-rank cut lies in (s_i[r_i-1],s_i[r_i]], with infinite endpoints.
Replacement by a smaller key interlaces these lists. Since
s'_(i+1)[r_i] >= s'_i[r_i-1], any rank at least r_i+1 has an available
upper cut endpoint no smaller than the previous lower endpoint. This
is the rank-growth condition used by the balanced field r_i=i.

For a whole profile, global isotonic feasibility is exactly

    s'_h[r_h-1] < s'_i[r_i] for every h<=i,          RT2b

with exterior endpoints understood as above. Consecutive feasibility
alone is not enough. Repeated interlacing supplies this whenever
r_i-r_h>=i-h for all h<=i; rank plateaus are deficits from that
sufficient growth condition, and later jumps can cancel them. A
contiguous collection of plateaus may therefore propagate its defect
beyond its immediate adjacent pools. No local adjacent projection is
asserted to solve the full postfield construction.

The obstruction is therefore concentrated on entry rank plateaus,
whose columns have already paid the base C error charge. Charging a
new postfield error to that reserve would still require a quantitative
argument: a single plateau may force changes of remote reciprocal-rank
fees at many columns. No such whole-color admission follows merely
from counting the plateau columns.

## RT3. Exact combinatorial obligation

Given a minimizing entry field, form its nondecreasing rank profile r.
For each actual color obtain the output sweep pools. A sufficient
postfield construction would adjust r only as required by isotonic
compatibility, and bound the resulting harmonic cost by the entry cost
minus a constant fraction of that color's actual moves, after summing
over all possible colors at the same entry.

The necessary charging must retain both opposite tails in RT2. Raising
the cut to replenish a right-denominator member and lowering it to
replenish a left-denominator member can conflict. Entry KKT inequalities
alone have already failed for a frozen field; any claimed refund must
include the actual color-specific path change.

No registered sources or frozen verifiers were run or changed.
