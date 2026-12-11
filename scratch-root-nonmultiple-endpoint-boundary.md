# Necessary helper alphabet for exact conditional endpoints

UPDATE: scratch-root-endpoint-refinement-rigidity.md now proves the exact
conditional characterization: after deleting requests already held at their
actual checkpoint, every remaining helper MUST be a multiple of g, and g
must become held. The formerly open longer-word cancellation possibility
below is therefore resolved negatively by adjacent-rank coalescence.
The necessary S+<g> alphabet statement and its finite counter remain valid.

Let S be the held-distance semigroup of an actually executed prefix P,
including the vacuous tail[N,infinity). Fix a target gap g<N and put
T=S+<g>. Suppose a fixed complete-insertion word Q obeys

    Q(x)=T_g(x) for EVERY x in Fix(S).                (NE1)

Then EVERY nonvacuous gap appearing in Q belongs to T. No matching,
decreasing-order, distinct-gap or bounded-word-length assumption is needed.
This is a necessary condition, not a sufficient endpoint criterion.
It reuses OLD prefix-image and inversion-descent facts and makes no claim
about a new optimal Shellsort complexity.

## Proof by target fixed points

Every x in Fix(T) belongs to Fix(S) and is fixed by the direct g-pass.
Hence Q must fix every such x as well. Suppose Q contains a gap h outside
T and choose its first such request. The position poset for T leaves
sites0 andh incomparable: a path would represent h as a sum of held
distances and put h in T. Add the relation h before0 and extend to a
total rank order. This gives an ordinary permutation x in Fix(T) with
x_0>x_h, thus not h-sorted.

All requests before this h belong to T and really fix x. The h-pass now
makes at least one successful swap, strictly lowering ordinary inversions.
Every subsequent complete pass only lowers or preserves ordinary
inversions. The final array cannot return to x, contradicting NE1.
Therefore every request belongs to T, as claimed. This proof avoids any
assumption about cancellation of intermediate residue-class transfers.

## Exact unrestricted-input characterization

If P is empty, S has no positive distance belowN, so T contains exactly
the positive multiples of g belowN. Therefore NE1 holds on ALL inputs
if and only if every request is a multiple of g and g itself appears.
Sufficiency is OLD MR1: all passes preserve each g-runner's key multiset,
and the g-pass sorts it; later multiple passes are inert. Necessity of
the alphabet is the argument above. If g is absent, all allowed gaps
are>=2g; identity with the keys at0 andg exchanged is fixed by them but
not by g, so it also cannot satisfy NE1.

Thus unrestricted-input nonmultiple endpoint refinement is impossible
for EVERY N and arbitrary length/order/repetitions. The finite enumeration
below is only calibration and is no longer an open asymptotic question.

## With a prefix the necessary alphabet is larger, but not sufficient

At N6, execute the real prefix gap3 and then consider targetg2. Gap5
belongs to S+<2> because5=3+2, though it is neither previously held nor
a multiple of2. On the prefix-fixed original

    x=(2,3,0,4,5,1),
    T_2(x)=(0,1,2,3,5,4),
    T_2 T_5(x)=(0,2,1,3,5,4).

Hence membership in the necessary alphabet does not make insertion of
a nonmultiple helper safe. The explicit helper gap5 is itself matching
at this size. This witness does not exclude some longer conditional
word containing nonmultiple helpers from satisfying NE1.

## Consequence for the active research route

The spectral separation in scratch-root-cross-runner-refinement-boundary.md
already rules out constant local-cost payment for matching multiples-only
refinements. A proposed nonmultiple escape preserving each original endpoint
must use the larger but still restricted alphabet S+<g>, and must prove the
actual endpoint identity in addition to membership. Alternatively a global
construction may change intermediate endpoints and pay the resulting
future changes; NE1 then is not the required interface. Neither case is
resolved here. The unrestricted main goal remains ACTIVE/OPEN.

## Finite audit and resource scope

verify_root_nonmultiple_endpoint_search.py exhaustively checks all candidate
words of length<=4 for N3..6 and all N! original inputs, comparing with the
exact direct g-pass maps. The2542 nonmultiple candidates all fail, consistent
with the all-size characterization above. It also executes and checks the
N6 conditional counterexample including its genuinely inert paid prefix.
Earlier larger searches were interrupted and supply no completed result;
the saved JSON describes only this completed scope. No all-size conclusion
rests on a finite failure to find a candidate.
