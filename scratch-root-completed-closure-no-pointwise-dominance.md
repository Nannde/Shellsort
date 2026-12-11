# Both signs persist for the same complete sorting words: a paid residue lift

2026-10-15. Root alone. Main-direction continuation after the independent
423/424 audit425. This supplies explicit full-sort witnesses in BOTH
directions, rather than choosing a schedule from one favorable source.
Not Lean-verified. It is not a comparison of worst-input maxima.

## Two literal sixteen-position calculations

Let A=(4,9,10,11,1) and B=(4,5,11,1). Both sort every input, because
their last pass is1. The q-major reverse-chain original from425 is

    z_minus=(15,11,7,3,14,10,6,2,13,9,5,1,12,8,4,0).

Literal actual costs are

| input | W_A | C_A | W_B | C_B | W_B-W_A | C_B-C_A |
|---|---:|---:|---:|---:|---:|---:|
| z_minus |72|90|62|82|-10|-8|
| z_plus  |48|77|58|86|+10|+9|

The second ordinary original is

    z_plus=(14,15,11,7,13,9,10,4,12,5,6,3,8,0,1,2).

It also pays the exact same maximum first gap4 pass W=C=24, reaching
the4-sorted entry

    x_plus=(8,0,1,2,12,5,6,3,13,9,10,4,14,15,11,7).

After that shared paid prefix, A's gap9,10,11,1 costs are respectively
(W,C)=(0,7),(1,6),(2,5),(21,35); B's gap5,11,1 costs are
(6,15),(0,5),(28,42). Both end at the SAME fully sorted permutation.
The finite witness is verified by two independent numeric methods:
literal adjacent chain swaps with exact key-comparison counts, and
initial chain inversion/record counts followed by whole-chain sorting.
It does not depend on any optimizer upper or a fractional relaxation.

## Exact unbounded physical lift with a common suffix state

For any integer d>=1 take N=16d. For either original z above define

    Z_(kd+r)=16r+z_k,       0<=k<16, 0<=r<d.

This is an ordinary permutation of0..16d-1: each physical residue r
receives the disjoint rank interval16r,...,16r+15. Use the two fixed
complete sorting words

    A_d=(4d,9d,10d,11d,d,1),
    B_d=(4d,5d,11d,d,1).

All passes before the final1 are multiples of d, so they preserve each
physical residue class and reproduce the16-position relative-order
history there EXACTLY. Their actual move and comparison totals are
therefore multiplied by d. This includes the first4d acquisition pass,
which costs W=C=24d on both source families.

After the d-pass both histories have the IDENTICAL output

    Y_(kd+r)=16r+k.

The final1 pass hence pays exactly the same fee on either history.
This proves the all-size differences

    on Z_minus: W_(B_d)-W_(A_d)=-10d,
                C_(B_d)-C_(A_d)=-8d;

    on Z_plus:  W_(B_d)-W_(A_d)=+10d,
                C_(B_d)-C_(A_d)=+9d.

For d=1 the added final1 is a repeated inert legal pass in both words;
it changes their absolute comparisons equally, not their difference.
For d>1 the last1 pass is generally active but identical in both.
The scaled words need not hold every nonmultiple global band gap before
their last1; no such claim is needed or made. They are genuine legal
complete Shellsort words on every input of size16d.

## What this changes in the main investigation

425 rules out interpreting424's local prefix loss as a whole-word loss
on its source. The present second witness rules out the opposite leap:
the full-sort improvement on that source is NOT a pointwise dominance
theorem for adding5. Both moves and comparisons can have either sign,
even when the first acquired order is paid maximally and the final
comparison is made after an identical suffix checkpoint.

Consequently an optimization proof cannot infer an ordering of whole-word
worst-case costs from either local comparison or either single complete
source. The maximum for A_d may be attained on a different input from
the maximum for B_d. A useful potential must charge actual paid prefixes
jointly with a valid envelope on their possible suffix entries, retaining
the output information that separates these witnesses. A source with
cheap acquisition is a calibration; a source with expensive acquisition
is another calibration. Neither alone selects the final schedule.

All-size main matching bounds remain open. The user-added uniform-input
average-total direction also remains open: these explicit witnesses carry
no proved distributional mass or expectation bound.
