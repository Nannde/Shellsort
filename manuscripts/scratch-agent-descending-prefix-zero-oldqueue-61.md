# Strictly descending canonical prefix with zero old queue

Independent scratch note (2026-10-10); no main-text edit. This records an
exact scope boundary for the birth-queue lower-bound question.

Take the descending two-pass word

\[
        Q=(B-1,2).
\]

Use the canonical semigroup-birth permutation on positions `0,...,B-1`.
Before the first pass, `I_0={B-1}` and the new rank at position `0` is above
the old rank at `B-1`. Thus the `(B-1)`-chain has one inversion, entirely a
Green old/new crossing, and `L_{B-1}=0`.

After this pass the endpoint pair is increasing. For the second prefix
semigroup `S_2=<(B-1),2>`,

* if `B` is even, `I_2={0}` together with all odd positions;
* if `B` is odd, `I_2` is the set of even positions.

In the even case the two old endpoints `0,B-1` lie in distinct 2-chains; in
the odd case they lie in one 2-chain but are already increasing. Therefore
`L_2=0` in both parities. The second pass has exactly
`floor(B/2)-1` swaps, all old/new Green crossings. Hence

\[
   \sum_j L_j=0,\qquad
   M_Q=1+(\lfloor B/2\rfloor-1)=\lfloor B/2\rfloor.
\]

This is a strictly descending canonical prefix with `Theta(B)` Green/birth
activity but no old-queue contribution.

In fact the complete three-pass descending word `(B-1,2,1)` still has
`L_j=0` at every stage. After the `2` pass, all old tokens are increasing
on the physical positions occupied by `I_2`; the final gap-1 inversions are
therefore exclusively old/new. For `B=2m`, the three stage costs are
`(1,m-1,m(m-1)/2)`; for `B=2m+1` they are
`(1,m-1,m(m+1)/2)`. Thus this legal canonical full sort has `Theta(B^2)`
moves while the entire old-queue sum is zero. The example decisively limits
any old-queue lower to schedules with additional Pratt-style arithmetic
structure.

For comparison, a separate exact simulation diagnostic for full Pratt on
`B=2^n` shows `L_h` near `0.2B--0.3B` at powers `h<=B/16`, but no scale
lemma or lower proof is known. Powers-of-two-only words have all `L_h=0`, so
the 3-multiple interactions are essential.
