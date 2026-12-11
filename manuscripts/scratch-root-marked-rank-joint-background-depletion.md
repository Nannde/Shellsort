# A marked rank is paid jointly by background depletion and its own traffic

2026-10-14. Root alone. Exact actual-state bookkeeping and a false
freezing shortcut, not a proof of a general constant per-rank bound.
New results not Lean-verified. Reuses306 rank thresholds,387 fixed roles
and198 sorted-half reflection; no priority claim for elementary balances.

## One numerical rank, with the actual surrounding swaps retained

Consider one macroband H+d,d=0,...,H-1, on N=2H ordinary keys. Fix
numeric rank a, and project the REAL current array to three colors:
0 for ranks<a,1 for rank a,2 for ranks>a. Every actual matching gate
projects to the corresponding three-color compare-exchange. Swaps
within color0 or2 leave the projection unchanged; there is no free
reset of actual arrays. Thus the marked key's trajectory is exact.

Let alpha count swaps1_L>0_R: rank a pays as the LARGER endpoint.
Let beta count swaps2_L>1_R: the same rank moves as the SMALLER endpoint.
Let U count background swaps2_L>0_R, not involving the marker. Let
b(t) be the CURRENT number of zeros in right slots, c(t) the number
of twos in left slots, and ell(t) be1
if the marker is in a left slot,0 otherwise. For EVERY actual prefix,

    alpha(t)+U(t)+b(t)=b(0),
    beta(t)+U(t)+c(t)=c(0),
    alpha(t)-beta(t)=ell(0)-ell(t).                     (1)

The first identity pays the real right-low resource jointly: every
zero that leaves the right side does so either against the marker
or against a higher background key. The second says the marker's
two directions strictly alternate. No stopping-time uniform-partner
assumption, random word or expectation is needed for these identities.
In particular alpha<=b(0), but b(0) can be H and this does not prove
constant expected credit for every rank.
The symmetric high-pool equation additionally gives
alpha<=min(b(0),c(0)+ell(0)), and b(t)-c(t)-ell(t)=a-H at every
checkpoint. Both pools and their shared background depletion must
therefore be retained; they are not independent resources.

Left values never increase and right values never decrease. After
the marker leaves a left slot, that slot has a value below the marker
forever; after it leaves a right slot, that slot has a value above
the marker forever. The marker therefore never revisits a departed
physical slot. This is an actual self-avoiding trajectory, but path
length alone still allows O(H) moves for that rank. A mean bound
must exploit the SAME word law and the changing background pool U.

## Integrating over ranks identifies a large real cancellation

Every actual successful gate exchanges numeric ranks A>B from left
to right. Its increase in total RIGHT numeric rank is A-B. For rank
a=A it contributes one alpha credit; for EACH strict intermediate
rank B<a<A it contributes one background U credit. Therefore

    W=sum_a alpha_a,
    sum_(a) [b_a(0)-b_a(T)] = rightRankGain
                               =sum_(successes)(A-B),
    W=rightRankGain-sum_a U_a.                          (2)

This is the same ONE-input traffic, not a sum of independent rank
maxima. It is exact but not yet a small potential: both terms on the
right can be quadratic. Truncating or independently bounding them
can lose the cancellation that actually makes W small.

For example take the ordinary sorted-half rotation
(H,...,2H-1|0,...,H-1), and execute diagonal0 FIRST. It pays H
successful shifts and then all remaining diagonals are genuinely inert.
The RIGHT numeric gain is H² and sum_a U_a=H²-H. At the middle
marked rank a=H specifically, b_a(0)=H, alpha=1, U=H-1,b_a(T)=0.
Thus there is no universal sum_a U_a<=C W for a fixed constant C,
even in this simple actual macroband. Large background depletion
cannot be priced as a small unmarked correction; it is the main
mechanism stopping the marker from paying its whole initial pool.

## Freezing all non-marker gates is NOT a pointwise upper model

A tempting simplification keeps only successful exchanges involving
the marker and suppresses all background0/2 swaps. This is an
ARTIFICIAL process, not a legal standard Shellsort pass. It no longer
pays U and changes future positions at which the marker can meet low
or high keys. There is no automatic monotone coupling to the real
marked trajectory.

A concrete complete standard macroband counterexample is H=4,
ordinary input x=(4,5,3,6|0,7,1,2), marked rank a=3, and diagonal
word(1,2,3,0), i.e. actual gaps(5,6,7,4). Its exact three-color entry is

    (2,2,1,2|0,2,0,0).

Real processing pays alpha=2 for the marker, whereas suppressing
every gate not incident to the current marker pays alpha_frozen=1.
All arrays and marked positions can be checked after each color.
This rejects the pointwise domination claim, not necessarily an
averaged domination under uniform word permutations. Independent finite exhaustive
checks through H=4 found no counterexample to that EXPECTATION
comparison; they do not prove it for all H. The separate comparison
law, if used, would need its own full-history proof.

Nor would a loose frozen upper necessarily be useful: the artificial
model can preserve pools that the actual parallel matching spends
quickly. Unregistered sampled frozen paths at larger H suggest much
larger marked costs; they are only diagnostics, not an asymptotic
lower theorem. No such empirical growth is registered as proved.

## A genuine bounded marked credit on a legitimate structured input

For the sorted-half rotation above, follow the LOWEST left rank a=H
or the HIGHEST right rank a=H-1 under uniform diagonal order.198's
actual reflection dynamics for its rank-path edge has initial lower
height m=H-1. When a relevant d<=m is encountered the marker changes
side once and the new edge height is2d-m-1; a negative height is inert.
The first relevant d is uniform0,...,m for this proved closed scalar
orbit, with all new relevant colors still unprocessed.

Let A_m,B_m be expected LARGER-endpoint credits for an edge initially
in a LEFT or RIGHT role, and both be0 for m<0. Its exact recurrences are

    A_m=1+[sum_(r=m-1,m-3,...>=0) B_r]/(m+1),
    B_m=  [sum_(r=m-1,m-3,...>=0) A_r]/(m+1).           (3)

A_m+B_m is198's expected total flips f_m<2. Pointwise role alternation
gives alpha<= (totalFlips+1)/2 for an initial left marker; hence
A_m<3/2. Also A_m>=1 and f_m<2 give B_m<1. These bounds apply to
these particular marked ranks/input, not to ALL rank masks in general
arrays. Internal-half disorder destroys the autonomous scalar height
that validates(3); it cannot be imposed freely on arbitrary inputs.

This provides an exact feedback calibration: in the real simultaneous
matching history, the central marked rank has a constant expected
charge despite an initial right-low pool of size H. Background
depletion is retained, and no frozen substitute is used in the proof.

## Bounded envelope evidence and its remaining gate

A new UNREGISTERED C++ diagnostic enumerates every low mask, marker
position and macroband order through H=7, measuring max expected
LARGER-endpoint credit of each individual rank. The largest marginal
values are1,1,7/6,5/4,13/10,49/36,167/120. A direct independent
ternary implementation cross-exhausts small cases and replays the
reported larger witnesses; these finite values do NOT prove a
uniform constant bound as H grows. They also are not simultaneously
attainable rank credits on one input merely because each is a maximum.

If a uniform constant bound for ALL rank masks and marker positions
were proved, then summing true per-rank expectations would give an
O(H) macroband bound; the compatibility issue would be handled by a
valid upper rather than an assumed common maximizer. That gate remains
OPEN. Alternatively389's signed common-rank compensation could bound
the whole shared input without bounding each marginal separately.

The current results specify what such a proof must keep: actual pool
U, role alternation, non-revisited physical slots and the full random
color history. Mean estimates based solely on initial partner count,
free side sorting or pointwise freezing are not justified.

For the main full-word objective,387's general band fixed-role reduction
and386's risk boundary remain in force; even a macroband linear mean
would not by itself derandomize one word for every input. For the
secondary average uniform-INPUT TOTAL NlogN question, these are WORD
expectations and full macroband scans are quadratic. No final main or
secondary solution is claimed, goal remains active.

## Independent verification scope

The verifier runs ordinary numeric arrays, three-color projections
and the artificial frozen process separately, checking (1)-(2) at
each actual gate, all marker-role transitions, the explicit freezing
counterexample and exact reflection recurrences. It independently
crosschecks finite marginal witness data, while distinguishing finite
upper searches from unproved all-H claims. No old kernel or frozen
verifier is imported.

Completed independent audit:4370 ALL small ordinary-input word histories,
156180 actual prefix rank balances and26116 exact numeric/ternary
credit comparisons.1252 complete small marginal entry states with
25796 word histories independently reproduce the C++ envelopes through
H4;80638 reported marginal-witness word histories replay larger finite
credits without claiming independently exhaustive upper evidence there.
The same1252 small mean-freezing comparisons have no counterexample,
but the explicit H4 pointwise coupling fails.5913 exact structured
marked histories and257 rational reflection recurrences check(3).
Sixty-four genuine one-pass-first histories verify quadratic integrated
background depletion alongside only H actual moves.
