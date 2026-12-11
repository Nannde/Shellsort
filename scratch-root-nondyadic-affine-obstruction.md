# Complete dyadic backbones block high non-dyadic affine ramps

2026-10-14. Root continuation after section350. This is a structural
interface for all divisor atoms, not a global Shellsort lower or upper.
It explains why the dyadic residue inventory is the relevant one for the
recursive affine-ramp adversaries of the burst architecture. No Lean
verification or priority claim.

## Directed defect of a positive gap

For a period d and centered affine ramp

    X_i=i+A((i mod d)-(d-1)/2),

write r_d(g)=(-g) mod d in {0,...,d-1}. The minimum adjacent g-chain
difference is exactly

    g-A r_d(g).

Thus a gap is inert on this ramp only if g>A r_d(g). This is the same
exact calculation used in section349; it does not replace the actual
poststate by a fresh slope.

## The dyadic pair lemma

Let d>=3 and let m=2^h with h>=v_2(d). If d is not a power of two, then
d does not divide m. At least one of the two consecutive backbone gaps
m and m-1 has directed defect at least two:

    max(r_d(m),r_d(m-1))>=2.

Proof: if r_d(m)>=2 there is nothing to show. If r_d(m)=0, then d|m,
contrary to the odd factor of d. The only remaining possibility with
r_d(m)<2 is r_d(m)=1, so m=-1 mod d and m-1=-2 mod d, giving
r_d(m-1)=2 (d>=3). For d=2^a u with u>1 and h>=a, the same conclusion
holds; the argument does not require coprimality.

## Consequence for a burst band

Suppose a selected gap q lies in the ordinary sampled band

    m/2 <= q < m-1,

and a recursive affine source is at a slope A with q<A<=2q. Both older
backbone gaps m and m-1 are in the already executed prefix. By the pair
lemma one has defect r>=2 for one of them, while that gap g<=m<=2q. Hence

    g-A r < 2q-2A <0.

That older backbone pass is genuinely non-inert on the current source. It
cannot be omitted from the chronological word or treated as a free
connector. Therefore the clean-anchor recursion used in sections345,
346,349 cannot select this q at a high non-dyadic period.

The remaining special case q=m-1 is exactly the negative backbone anchor.
For an affine fold of the simple centered-ramp form one needs q=-1 mod d,
equivalently d|m. At h>=v_2(d), this is impossible for a non-power-of-two
d. So the high-scale recursive source has no non-dyadic selected fold.

This yields the following scoped dichotomy for any word containing the
complete descending dyadic/m-minus-one backbone: every high-band selected
fold of this affine recursive type has period a power of two; every
non-power period either suffers an older-backbone active pass or is not a
simple q=-1 mod d fold. The statement is about this source architecture,
not all possible integer lifts or all input permutations.

## Relation to section350

Section350's deterministic residue-targeted sample choice controls the
strengthened inventory C*_d for every dyadic d at the original scan order.
The present lemma shows that the principal remaining non-dyadic affine
ramp route is structurally unavailable once the complete backbone is
retained. It does not pay the cost of arbitrary non-affine rank/residue
states, and it does not prove a uniform actual-cost upper. Those states
remain the interior budget required for the final problem.
