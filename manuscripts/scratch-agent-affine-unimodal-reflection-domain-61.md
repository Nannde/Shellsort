# A reflected unimodal domain for the correct nested affine orbit

Independent anchor_61 continuation, 2026-10-11. The frozen single-band theorem is unchanged. This note gives an exact new source and a geometric preservation lemma. It does not yet prove an amplitude floor or a multiband cost lower.

## An exact reflected source with inert prefix

Let d>=4 be dyadic and divide m/4; h_a=min(a,d-1-a). Replace the frozen source's tie permutation by

    pi_a=d/2-1-a  (0<=a<d/2),
    pi_a=a        (d/2<=a<d).

Set v_a=m(h_a-mean h)+pi_a-a, and X_i=i+v_(i mod d). The pi_a form a permutation, sum v=0, and X is an integer bijection with X_(i+d)=X_i+d. With C=d/2-1,

    v_(C-a mod d)=-v_a.                                  (R1)

Indeed h_a+h_(C-a)=d/2-1, while the correction pi-a also cancels on each reflected pair. On the rising height arm, v increments are m-2; on the falling arm they are -m. The two flat-height connecting increments are d/2-1. Thus v is cyclically unimodal. Its m-1 and m+1 gap comparisons are strictly ordered: the maximum positive increment is <=m-2, and maximum negative magnitude is m. The carry argument extends this to every older g>=m-1 with residue 0,1,or -1 modulo d. The entire earlier coset/anchor prefix is therefore inert, as in the frozen source. This source differs from that source only by O(d) in each coordinate, so its triangular norm and fresh first-character estimates have the same leading terms.

Every complete periodic q-pass preserves (R1). Under the reflection a -> C-a, the inversion counts A and B are exchanged, hence t_(C-a)=-t_a. For s=q mod d, the exact destination map is b=a+s t_a; reflected destinations are C-b, and the output errors v_a-q t_a are negatives of each other. This is a direct recurrence proof valid for every q.

## Unimodality preservation lemma

Consider a periodic affine bijection X_i=i+v_(i mod d), with v weakly cyclically unimodal. Suppose q=1 modulo d, and every increment on its falling arm is at least -2q. Then its complete q-sort has a weakly cyclically unimodal error vector.

To prove this, use z_a=a+v_a/q as lifted positions on a circle of circumference d. These are the d points of one q-chain modulo its d-step period. Their circular increasing rearrangement gives the output vector: consecutive sorted z gaps g correspond to consecutive output error increments q(g-1). Distinctness of the affine keys makes the circular points distinct.

Lift the falling arm as a consecutive path of L<d edges. Its z steps lie in [-1,1]. Its image is a real interval I of length <=L<d. Its vertices cover I with no gap longer than 1: otherwise a path with steps of absolute size <=1 could not connect the minimum to maximum vertex. On the complementary rising arm every z step is >=1. The total rising z displacement equals d minus the net falling z displacement, and belongs to [d-L,d+L], so is less than 2d.

Outside the projection of I to the circle, this rising path has exactly one preimage. Any missing arc (when its span is below d), or any double-covered arc (when its span exceeds d), lies between the falling path's endpoints and hence within I. Sorted gaps entirely within I are <=1, because the falling vertices already cover I with that mesh. Outside I, consecutive vertices come from consecutive rising vertices, and their gaps are >=1. The two boundary gaps can extend either sign region but cannot introduce another sign change. Therefore the signs of g-1 consist of one nonnegative arc and one nonpositive arc. This is exactly weak cyclic unimodality of the output errors.

For q=-1 modulo d, reverse the residue orientation. The same lemma applies when the original rising increments are <=2q.

## Why the correct nested word stays in this domain

At any regular q=1 modulo d pass, the immediately previous regular p=1 modulo d gap is sorted; this gives every falling increment >=-(p-1), using strict numerical distinctness. A sufficiently fine mesh has p<2q, including the virtual initial p=m+1. Hence the lemma applies.

At the next band's mandatory q=m-1 anchor, the old 2m-1 anchor has already been sorted and retained. Strictness gives every positive increment <=2m-2=2q. In the reversed residue orientation the lemma therefore applies exactly, with no rounding loss. The other two anchors are divisible by d and inert. Reflection and unimodality consequently persist through the entire correct nested coset word as long as the same d is used and the regular mesh satisfies p<2q.

The preservation lemma alone is insufficient for a growing lower. Small unimodal reflected vectors also exist, and remain unchanged at large q. The missing quantitative step is a uniform range, Fourier character, or arm-length floor along the particular source orbit. It must be proved rather than inferred from the following experiments.

`verify_agent_affine_unimodal_domain_61.py` exhausts 6,576 normalized small affine windows, checking 9,971 admissible complete passes; it also checks 60,000 random admissible unimodal passes at d=8,16,32, in both residue orientations, and 1,540 inert source lag conditions. All preservation checks pass. The audit includes a concrete failure when the falling slope hypothesis is omitted: d=8,q=97,v=(-263,-191,-79,-15,217,537,57,-263) is unimodal but its folded output (-94,18,52,-15,28,28,23,-40) is not. These computations audit the geometric argument and its necessary hypothesis; they are not a substitute for the argument.

## Correct recurrence search

`verify_agent_affine_nested_anchor_search_61.py` uses the exact general residue recurrence s=q mod d, executes every mandatory m-1 anchor, and checks the two divisible anchors are inert. It uses exactly r_m central-window samples at every tested band. It compares midpoint phases, endpoint phases, alternating endpoint phases, random phases, and greedy choices that minimize either immediate energy or immediate inversion count. Reflection is asserted exactly at every pass; cyclic unimodality is checked at every pass. These are periodic numerical diagnostics, not a finite global trajectory lower and not AL3/spectral certifications of every sampled tuple.

For d=16,m_initial=2^128, 30 modes/seeds traversed 116 bands each. All intermediate profiles remained cyclically unimodal and exactly reflected. Across all these trajectories, the minimum positive-edge and negative-edge counts were each 5, and the minimum range/(qd) exceeded .311. The smallest regular-band L/(r_m d^2) was about .03305 under greedy immediate-cost selection; random choices gave minima about .0532 or larger. These observations suggest an amplitude domain, but are explicitly finite evidence only.
