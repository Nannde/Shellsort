# One or two macro passes need not produce a local inversion-cover certificate

2026-10-14. Root alone. Explicit finite witness plus an all-H inert
padding family. Not Lean-verified. This limits a proposed SHORT
certificate-producing prefix, not arbitrary schedules or linear mean.

## The exact condition to be reached

At a current H-macro array, form the graph of available inverse pairs
L_i>R_j with i<=j. The local-cover condition is: in each nontrivial
connected component, EVERY cross inverse pair is available. It is
the hypothesis for405's fixed-component remainder theorem. An
unavailable inverse i>j whose endpoints have a path of available
inversions in the same component certifies failure.

No repeated color can have a new success: once processed, all its
edges are ordered, and left values only decrease/right values rise.
Thus repeating macro colors can be removed without changing any
state, and removing inert colors also leaves the state unchanged.
This fact applies to these fixed-role macro passes; it is not a
claim about arbitrary smaller-gap insertion chains.

## A fixed H20 input requires at least three macro passes

Take H=20 and the ordinary distinct-rank input

    (14,36,33,34,5,26,39,32,19,6,20,31,13,15,2,27,8,9,3,35 |
     38,4,29,10,21,18,7,1,24,17,37,25,22,30,16,28,0,11,12,23).

For this SAME input, the empty prefix, EVERY one-color prefix, and
EVERY ordered two-color prefix leave a missing inverse pair inside
a current inverse component. The audit constructs such a pair and
an explicit available-inverse path for all421 prefixes including
repeated colors (1+20+20²). Thus the failure is verified independently
of a generic component optimizer or a sampling claim.

The three-color prefix(0,1,7), meaning literal insertion gaps(20,21,27),
DOES produce local cover. Therefore the minimum number of actual
macro passes to reach this certificate is exactly3 for this input.
The prefix is only an attaining witness for this fixed input; it is
not asserted universally good on all inputs or an adaptive allowed
Shellsort strategy. No actual input or array is reset during the prefix.

An earlier H6 calibration

    (6,11,1,5,9,4 |0,7,10,3,8,2)

has no empty or one-color certificate and reaches it with(0,1),
so its exact minimum is2. This illustrates why the much smaller
enumerations H<=4 had not exposed the H20 obstruction. Neither
example proves unbounded minimum prefix depth.

## Padding to every sufficiently large H

For a base h-state of2h distinct ranks and ANY H>=h, put its left
and right participants at side coordinates0,...,h−1, with all their
ranks shifted by H−h. Fill every other left slot with0,...,H−h−1
and every other right slot with H+h,...,2H−1, each once.

All dummy left values are below every participant/dummy right value;
all dummy right values are above every participant/dummy left value.
Every gate touching a dummy is numerically ordered forever. Colors
d>=h have no participant edge and are inert; colors d<h reproduce
the base standard two-element-chain insertion passes exactly.
Participants remain in their slots and keep their SAME rank set.

The current available inversion components lie wholly among the base
participants. Local missing pairs and available paths are preserved,
and the numerical shift preserves every inequality. Thus cover status
is EXACTLY the base status after the relative subword of d<h. For
each H>=20 the padded H20 input still requires exactly3 macro passes
to reach local cover, achieved by(0,1,7). Any length<=2 word either
restricts to a tested base prefix or removes an inert/repeated pass.
The H6 family similarly has exact minimum2 for every H>=6.

This is a rigorous all-size failure of one- or two-pass universal
certificate generation. It does not exclude a fixed prefix of a
larger constant length, a more general certificate, a decreasing-mass
multistep amortization, or a linear general random macroband mean.
It also does not cover smaller gap passes which may create different
entry constraints and move keys outside the macro participant class.

## Independent verification and next task

The verifier executes literal standard insertion prefixes, then builds
their numerical available inversion graph. For every failed prefix
it outputs a missing inverse pair and checks an explicit connecting
path gate by gate. The succeeding prefix is crosschecked by a second
maximum-reachability calculation. Padded input prefixes are replayed
with their SAME restricted base words and same actual participant
states. All words in the finite obstruction are enumerated, not selected
after a probabilistic search; the displayed large-H families follow
from the literal inert-padding proof.

405 remains a valid remainder theorem. The work BEFORE its cover
condition is reached must be paid; it cannot be waved away as one
or two O(H) preliminary passes. Main matching worst-case bounds and
secondary uniform-INPUT expected TOTAL NlogN remain OPEN/ACTIVE.

Completed independent audit:428 complete failed prefixes across the
two examples, with1284 explicit connecting-path gate checks;two
attaining cover prefixes checked independently by transitive closure;
200 same-word padded numerical prefixes. All checks passed. The H20
three-pass certificate pays15 shifts, the H6 two-pass certificate6.
