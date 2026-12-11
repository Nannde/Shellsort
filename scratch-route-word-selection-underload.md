# Exact cyclic underload dynamics for a real matching batch

2026-10-17. Unregistered forward model, with literal verification. No low
whole-batch density or final matching theorem is inferred merely from it.

Let an actual retained entry hold q,q+1,2g,3g, and write g=tq+s,0<=s<q.
The 2g and3g orders imply every kg order for k>=2. Along each g-chain all
inversions are adjacent; two adjacent inversions cannot share a vertex.
Thus a complete g-insertion pass is precisely its matching of inverted
adjacent g-pairs. Holding 2g alone is insufficient (chain3,1,4,2 is a
counterexample); the intended halfband entries hold every distance >=C
and g>=C/2, so both2g and3g are genuinely acquired already.

For binary lower-rank counts a define the cyclic overflow

 e_r=a_r-a_(r-s)-t-1_(r<s),      u_r=max(0,e_r).

Exactly u_r LOW keys at the top of residue r move left by g. Consequently

 b_r=a_r-u_r+u_(r+s).                                    (U1)

All indices are cyclic. Normalize common q-rows only after this real update.
No larger-key tail is frozen or omitted as a paid source.

With the q+1-chip representation z0=2+a_last-a0 and
zr=1+a_prev-ar, let A(r,s) be the s sites in the forward arc(r-s,r]. Then

 e_r=s-t-sum_(j in A(r,s)) z_j.                           (U2)

This is an actual cyclic underload queue: u is the shortage below s-t.
A marked next key at residue r has

 left successful move =1[e_r>=0],
 right displacement by g=1[e_(r+s)>0].                   (U3)

They are mutually exclusive by the retained long orders. Its new residue
is r-s, r+s or r accordingly. FormulaU1 also gives its new row exactly.
The difference between >=0 in the marked fee and >0 for the binary flow
is essential: a newly added marker occupies the first site above the old
LOW prefix.

Let A_g(B)=sum_r u_r, the literal binary swap count of this pass. On one
valid increasing-rank edge B->B+marker,

 Delta A_g=left-right in{-1,0,1}.                         (U4)

For a whole actual matching word, let A_j(B) mean this binary swap count
AFTER the same real earlier prefix. Both sides of the rank edge follow
that same prefix. Ordinary successful moves are

 W=1/2 sum_(rank edges) sum_(passes j) |Delta A_j|,         (U5)

on a finite complete rank path, or on an actual closed q-rank cycle.
Indeed the signed DeltaA_j terms telescope to0 over ranks (the initial
empty and final all-LOW binary states have no swaps), while left is
(|DeltaA_j|+DeltaA_j)/2. The identity is gross rank variation; neither a
rank-distance weight nor a sum of independently optimized thresholds.

The current mathematical obligation is to bound the COMMON variationU5
for the median-preorder Apéry basis batch, using the actual earlier u fields.
A conductor-compression proof needs a uniform low density through several
high bands, not just a cheap first pass, one marker, or a terminal image.

The companion verifier checks405596 full valid marked matching edges at
q2..7, including the binary swap derivative against literal set matching,
and600 arbitrary8-pass whole marker histories against the frozen literal
rank oracle. The strengthening to3g is already satisfied by every tested
half-conductor gap; it makes the general module's input contract explicit.
