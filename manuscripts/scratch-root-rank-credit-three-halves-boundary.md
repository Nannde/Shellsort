# General marked-rank credit can exceed three halves

2026-10-14. Root alone. Exact finite counterexample and inert-padding
lemma. Not Lean-verified. This does not disprove a wider constant bound
or establish growth of the marginal envelope.

## An ordinary input, with the full random-color word law

For H=10 take the ordinary distinct-key array

    (10,11,0,12,13,14,1,2,3,4 | 15,16,17,18,19,5,6,7,8,9).

Mark numeric rank10 and run each complete standard insertion gap pass
H+d, with d=0,...,9 in a uniformly random order. Its projected colors
low0/marker1/high2 are

    (1202220000 | 2222200000).

Independent direct ordinary insertion replay of ALL 10! words gives
larger-endpoint marker-credit sum5459184, smaller-endpoint sum1830384,
and exact alpha distribution, for alpha0,...,5,

    (0,1939356,1550268,137419,1750,7) / 3628800.

Thus E_WORD alpha=12637/8400=3/2+37/8400. The marker ends right for
every word, so alpha−beta=1 word by word and E beta=4237/8400.
The feedback-preserving392 exact-state DP independently gives the same
alpha expectation using101 states. No background gate was frozen.

Whole-input macroband moves have sum25087968 and mean9679/1400.
This is recorded
only as a replay crosscheck: a single marker expectation is not a
whole-input optimum, and a macroband is not a complete sorting schedule.

An H8 calibration input
(9,10,0,8,11,1,2,3 |12,13,14,15,4,5,6,7), markedrank8, has
40320 words, alpha sum58240, beta sum17920 and alpha histogram
(0,23023,16674,623)/40320, hence mean13/9. This is a diagnostic attaining
state, not an exhaustive H8 maximum.

The value3/2 in391 was proved only for structured central markers in
sorted-half reflection. This example rejects extending that bound to
ALL rank masks. It does not contradict391's stated scope; it also does
not reject a universal2 bound, another constant, or a compatible
whole-input O(H) expected budget.

## Inert padding and arithmetic embedding preserve the full law

For a base H0 macro ternary state, choose q>=1 and H>=q(H0−1)+1.
Place base left slot i at left coordinate qi and base right slot j at
right coordinate qj. Fill every other left slot with0, every other
right slot with2. Leave the unique marker at its embedded slot.

All dummy left0 slots stay0 under min/max; all dummy right2 slots stay2.
Consequently any successful ternary gate has BOTH endpoints embedded.
Their color is q(j−i); the eligible chain condition remains i<=j.
Colors0,q,...,q(H0−1) therefore induce exactly the base process, and
all other colors are permanently inert in the ternary projection.
Under a uniform permutation of all H colors, the relative order of
these H0 colors is uniform: each fixed relative order has H!/H0!
preimages. Thus the ENTIRE marked-route distribution, not only its
mean, is identical to the base law. This preserves real background
swaps among embedded slots. It is not freezing eligible background.

Any numeric realization assigning distinct ranks consistently with
the three colors has the same marked route, because min/max commutes
with the threshold projection. Numeric low/low or high/high exchanges
involving dummy slots can occur, but do not change the ternary state
or marked-rank credit; they are not asserted cost-free in whole arrays.

For the H10 counter, the embedded low count is exactly H, so its marked
rank remains the central rank a=H. In particular q=1 embeds it for
EVERY H>=10. Hence E alpha=12637/8400 at every such H for this family.
This establishes failure of a universal3/2 bound at arbitrarily large
sizes, not an increasing or unbounded expectation.

More generally, if F(H) is the maximum expected single-rank alpha over
all admissible macro ternary states, q=1 padding gives F(H+1)>=F(H).
This elementary hereditary-state fact is not claimed as a new general
matching principle. It does not make separate rank maxima compatible
with one numeric input.

## Verification and ongoing scope

The independent C++ reference runs ordinary insertion Shellsort on
distinct numeric keys for ALL words at H8 and H10, using no threshold
DP or old verifier. A separate Python audit compares those integer
histograms to392's DP, checks reflected beta, and directly replays
embedded numeric inputs with their SAME restricted color words.

The local-search diagnostics at H12/H14 give larger particular
attaining values214523/136080 and673063099/419126400, but have no
independent full-word enumeration here and are not registered as
global maxima or asymptotic bounds. Explicit unknown search states
remain unknown. Neither full objective nor secondary uniform-INPUT
expected TOTAL O(NlogN) question is solved. These probabilities are
WORD probabilities, and full macroband scans are quadratic in H.
