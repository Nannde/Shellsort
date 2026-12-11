# Adjacent-rank transport through one actual Gray valuation block

2026-10-27. Solo, unregistered, not Lean verified. Continuation of UG,
BRN3 and CT1, following recovery of the preceding conversation. This is
not a bound on the entire remaining mixed-rank bill.

Fix one compiled band [H,C), C=BH, and a block of gap valuation v.
At every complete-pass checkpoint, all distances >=C and all distances
in [H,C) with higher 2-adic valuation have really been sorted. Each
pass g in the block is matching. Inserted exceptional helpers have the
same valuation and preserve these premises. Write h=pos(k)-pos(k+1)
for an adjacent NUMERIC pair. Positive h denotes its current inversion.
This follows the same numeric keys; it is not RA's fixed-site token.

## UR1. Compatible inverted pairs cannot expand

Suppose h>0 and v2(h)=v. Then h+g is held: it has higher valuation
and is >=H. Let i=pos(k+1)<j=pos(k). If the upper key k+1 moved
left by g, its successful partner at i-g would exceed k+1, contrary
to the held order between i-g and j. If k moved right by g, its
partner at j+g would be below k, contrary to the held order between
i and j+g. Thus the upper key moves only right, the lower only left.

If neither endpoint participates in a nonunit exchange, the only
possible movement is their own direct swap. Indeed an upper key
moving right as the larger member of a unit swap must meet k; a lower
key moving left as the smaller member must meet k+1. Otherwise both
positions are unchanged. If directly consumed, h=g and h'=-g.

In particular unit-only changes cannot stretch a compatible episode.
This statement is at complete matching checkpoints. It does not assert
that an arbitrary episode is compatible with every intervening gap.

## UR2. Every surviving contraction has a bounded-load nonunit cause

Suppose 0<h'<h across any matching pass, without a valuation assumption.
Then the upper endpoint moved right or the lower moved left (or both).
The upper endpoint, if moved right, swapped with a rank strictly below
k: swapping with k would consume the pair and make h' negative.
The lower endpoint, if moved left, swapped with a rank strictly above
k+1. Both are nonunit events. Assign the contraction to either of these
actual events, choosing the earlier microevent deterministically.

An event A>b can receive only pairs (A,A-1) and (b+1,b), since these
are its two adjacent-rank pairs with endpoints moving inward. Hence
at most TWO surviving contractions are assigned to one nonunit event.
Over the ONE complete compiled history, with no reset by scale,

    number of surviving adjacent-pair contractions <= 2 W_nonunit.

This is a true bounded-load transfer, but W_nonunit still contains
unpaid BRN3 events. It cannot be substituted by a paid O(N log N) bank.

## UR3. Expansion into the current service class has one exact source

Call h active if h>=H and v2(h)=v. Call h hidden if 0<h<H and
v2(h)>v. Suppose h'>h>0 and h' is active after one block pass g.
Both endpoints move by 0 or +/-g, hence h'=h+ell*g, ell=1 or 2.

If v2(h)<v, adding a multiple of g leaves that smaller valuation,
contradicting that h' is active. If v2(h)=v, UR1 forbids expansion.
Thus v2(h)>v. The held higher-valuation orders imply h<H. Further,
ell=2 would leave v2(h')>v; hence ell=1 and h'=h+g.

Exactly one endpoint moved outwards. So every surviving expansion into
the current active class comes from a hidden pair, with known increase g.

Conversely a hidden pair that remains inverted is either unchanged in
distance or becomes active at h+g. A decrease by g makes it ordered;
an increase by 2g would produce a forbidden higher-valuation inversion
of distance >=H. If a hidden pair keeps its distance, both endpoints
can translate together only through nonunit events: a unit outward
move of one endpoint requires the other endpoint to make an inward
nonunit move to have equal displacement. There is no uncharged
unit-only translation of a hidden pair.

## UR4. Re-entry can be separated from first entry

An active pair that returns to a hidden inverted state satisfies
h'=h-g>0: subtracting 2g preserves valuation v. Such a return is a
surviving contraction, so UR2 provides a real nonunit cause.

At the beginning of each actual valuation block, label every hidden
pair as an entry pair. Subsequently label a hidden episode either by
its new birth from an ordered checkpoint, or by its most recent return
from active status. On hidden-to-active expansion, consume that label.
One return label can be consumed at most once. Therefore, globally,

    activations with a prior active-to-hidden return
        <= number of such returns <= 2 W_nonunit.

This is not a claim that all activations have such a return. First
entries and genuinely newborn hidden pairs remain, and births can be
caused by unit events. Unit-parent cascades through those sources, and
the general delta>1 portion of R*_H, are still unpaid. Nor does UR1
extend UP3 to a mixed history by removing its nonunit events.

## Literal checks and intended next step

The fresh scratch_root_oct27_unit_reservoir_transport.py checks actual
held orders, matching, all key positions, every complete-pass transition,
the two-per-nonunit assignment, and unique return-label consumption.
It replays the 16 saved full histories without calling old validators.
All passed. At N256,B4 there are 32 surviving expansions into the
current active class: 29 originate at block entry, 2 at new hidden births,
and 1 at a prior return. There are 33 returns and 320 surviving
contractions over the complete word. These are attained finite counts,
not estimates of maxima or asymptotic rates.

The next issue is now more precise than generic physical stretching:
bound the first-entry/new-birth unit cascade jointly with the actual
nonunit sources, retaining Gray priorities and the same original input.
The complete word still has quadratic scans. Final goal stays active.

## UR5. Exact neighbor-impulse equation between two services

Set r_k=pos(k+1)-pos(k), positive when the adjacent numeric pair is
ordered. A unit exchange at pair k and physical gap g changes
r_k by +2g and r_(k-1),r_(k+1) by -g (omit nonexistent boundary
indices). No other r changes. A nonunit event A>b at gap g changes
r_(A-1) by +g, r_A by -g, r_(b-1) by -g, r_b by +g.
These are literal updates of the same inverse permutation, not a free
chip-firing relaxation or a replacement source model.

Between two consecutive unit consumptions of pair k, at gaps f and h,
let J be the sum of physical gaps of intervening unit events at pairs
k-1 or k+1. Let F be the signed sum of nonunit changes to r_k.
Immediately after the first service r_k=f, and immediately before
the next r_k=-h. Therefore exactly

    J = f+h+F.

If both services lie in one valuation-v block and no intervening
nonunit event touches the pair, F=0. Every intervening unit gap and
both service gaps lie in [H,C) and have valuation v. Consequently
J=f+h<2C, each summand is >=H, and division by 2^v shows that the
number of summands is even. Thus it lies in {2,4,...,2B-2}.

Different returned pairs share these impulses: a unit event contributes
to at most its TWO numeric neighbors. This is bounded local incidence,
not an amortized bound: the consuming events may themselves reappear.
If nonunit touches cancel so that F=0, that is NOT an unforced return;
the verifier separately records their presence.

Fresh actual example: the saved ordinary N64,B16 input in
scratch-root-oct27-unforced-return-witness.json has pair (34,33)
served at gaps19 then25 in band H16, valuation0. Its intervening
neighbor-unit gaps are23 and21, with no nonunit touching either key.
The equality is19+25=23+21. The first impulse creates hidden inverse
distance4, and the second expands it to active distance25. This is a
real counterexample to geometric or even monotone decay of successive
service gaps, including when all endpoint interventions are unit.

The input was found at sample2290 of a deterministic seed271027 search;
it is a lower witness, not an extremal or asymptotic inference. The
routine scratch_root_oct27_clean_unit_cascade.py also reconstructs
unit-parent children whose compatible endpoints have no intervening
nonunit contacts. Those edges have frozen endpoints and strictly nested
physical intervals by UR1. Their forest is retained with the rest of
the history, not promoted to an independent all-unit input.

UR1--4 were additionally checked on ALL permutations N2..7 and B2,4,8:
17736 full histories and102840 successful exchanges. Command:
python scratch_root_oct27_unit_reservoir_transport.py --exhaustive 7.
This is finite verification of the proved transport statements, not
an experimental proof of a growing service bound.
