# A genuine component contact loss with no final Pratt edge

2026-10-11. Independent exact obstruction and verifier. Earlier registered
source, stock, face, and tree files are unchanged. This is a full-band
recursive-input witness, not an arbitrary rectangle construction.

## The failed direct critical-run charge

One possible route to a coin budget is to assign each positive component
cross-stock loss Delta_AB to a critical Pratt run shared by the two final
Green supports. That direct final-slot interpretation is false: Delta_AB
can be strictly positive even if **no pair** of final slots in the two
components has a smooth difference. A charge must retain intermediate
component routing or a path of additive circuits, rather than simply a
shared final run or a single final face discordance edge.

The following witness is minimal in complete-band parameter h among smooth
1<h<=81, as exhaustively asserted by the independent verifier. Minimality
in other notions, such as support size or circuit count, is not claimed.

## Exact h=81 witness

The recursive input has h=81 and M=1033. Its final feasible-gate components
include

\[
 A=\{4,30\},\qquad B=\{7,8,9,12\}.
\]

Let f be the final fixed-Green wire slots and z the minimum obtained by
sorting each final component's ranks on its own slots. Their exact values
and canonical initial/final faces are:

| Rank | Initial face | Final face | f | z |
|---:|:---|:---|---:|---:|
| 4 | {256} | {216,384} | 433 | 337 |
| 7 | {216} | {108,512} | 413 | 189 |
| 8 | {216,512} | {108,256,384} | 285 | 285 |
| 9 | {216,384} | {108,192,256,288} | 189 | 317 |
| 12 | {216,256,384} | {108,128,192,288} | 317 | 413 |
| 30 | {128} | {192,216,288} | 337 | 433 |

Initial ranks are the increasing-coin lexicographic face order, absence
before presence; final f is M minus final face sum. Thus all values follow
from the proved canonical-face and predecessor-tree Green geometry.

The two fixed final slot sets are

\[
 f(A)=\{337,433\},\quad f(B)=\{189,285,317,413\}.
\]

All cross-support absolute differences belong to

\[
 \{20,52,76,116,148,244\}
   =\{4\cdot5,4\cdot13,4\cdot19,4\cdot29,
                           4\cdot37,4\cdot61\}.
\]

None is 2^a3^b. Therefore the components share no final eligible Pratt edge
at any gap, even before imposing q>h or a same-old-pool condition.

Nevertheless their cross inventory decreases from 5 to 3:

\[
 \boxed{\Delta_{AB}
     =\operatorname{Inv}_{A,B}(f)
                   -\operatorname{Inv}_{A,B}(z)=2.}
\]

Exactly two rank pairs change, each removing one inversion:

* (4,12): positions (433,317) become (337,413), removing a smaller-rank-
  on-the-right inversion. Its initial first differing coin is 216 and
  its largest final differing coin is 384.
* (30,7): positions (337,413) become (433,189), removing a larger-rank-
  on-the-left inversion. Its initial first differing coin is 128 and
  its largest final differing coin is 512.

The final-face sum differences of these pairs are respectively 116 and 76,
both nonsmooth. They are genuine initial-to-minimum discordances, not merely
two bounding rectangles touching. The first-minimum coin and last-maximum
coin do not turn either pair into one eligible final additive circuit.

## How the uptake is generated

The chronological component process creates A by the single feasible gate
(q,i,j)=(96,30,4). It creates B by

\[
 (128,8,7),\qquad (96,9,8),\qquad(96,12,7).
\]

All four are genuine successful extras on the actual recursive input, and
all are forward in final-slot order. Their final physical spans are exactly
their gap values. Thus this witness uses no terminal-backward opportunity
and no inactive conservative gate.

Component A's gate has original-rank LCA at the root, which is still live
at q=96; the own anchor nodes of ranks 4 and 30 have cutoffs 256 and 128 and
are both retired. Component B's three gates have original LCA at rank-7's
node, cutoff 216, already retired. This places the contact squarely in the
remaining difficult retired-anchor class.

In the exact merge-stock telescope, immediately before A's merge the
minimum arrangement of B has already moved rank 12 from its Green slot
317 to slot 413. Rank 12 is then between A's ranks and between A's slots,
so sorting A admits the two-unit outside uptake. Initially rank 12 was
outside A's slot interval (337,433), while rank 7 occupied its inside slot
413. The routing inside B exchanges which rank carries that physical
contact. This is why the two affected original rank pairs have nonsmooth
cross spans although the generating within-component circuits are smooth.

For contrast, the same h=81 component process also places ranks 0 and 2
in one component, with f(0)=305 and f(2)=81. Their span is 224=128+96,
again nonsmooth: even internal pair discordance can compose several legal
circuits rather than form a single one.

## What this rules out and what it leaves open

The witness rules out assigning every positive Delta_AB directly to a
critical run common to the two **final** component supports, and rules out
replacing a joint discordant pair by one smooth final face-difference edge.
It does not rule out a multilevel coarea charge along the generating
component merge paths. Such a charge must account for contact carried by
a different original rank after earlier within-component routing, and
retain the cancellation between the two changed pair contributions.

It also does not prove K_h^0-K_h^act grows faster than C_h on an infinite
complete-band family, nor disprove an O(C_h) bound on that stock. No rate
is inferred from the example. The demonstrated obstacle is a specific
proposed local geometric assignment.

## Verification

`verify_agent_pratt_contact_without_final_edge_61.py` reconstructs the full
h=81 orbit and final rank components, asserts all face/slot values, the
cross-inversion change and exactly its two changed pairs, all nonsmooth
cross differences, the four chronological generating gates, and the exact
outside uptake at A's merge after B's minimum routing. It also checks that
no smaller smooth complete band h<81 has such a positive component pair
with no smooth final cross-support difference. The independent audit passed.
