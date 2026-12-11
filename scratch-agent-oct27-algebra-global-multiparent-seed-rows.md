# Free multiparent coefficient branches in actual matching seed rows

2026-10-27. New positive input-independent seed-prefix construction.
Every2/3 parent is a real positive combination of completed gaps. No
improved ordinary worst-case bill is yet claimed; its current scans still
include every row/valuation pass. No frozen artifact is changed.

## MR1. Row clock with one unit of positive H-slack

LetH=2^h,B=2^b,C=BH with actualH-order and actualoldtailC. Use rows

    q_j=2^j+1,  j=b-1,b-2,...,0,

followed by terminalq=1. Consecutive nonterminal rows satisfy

    q_previous=2q_current-1.                               (MR1)

Topq=B/2+1 is larger thanB/2, so every top-row3g is inoldtailC. Some
top requests may themselves exceedN and are genuinely vacuous.
Each row has an odd coefficientc moduloH and requests in descendingv

    r_v=(c2^v modH), g_v=qH+r_v, v=h-1,...,0.

At every row transition choose ANY fixed shift t in{1,...,h}, and set

    c_previous=(3-2^t)c_current moduloH.                    (MR2)

The multiplier3-2^t is odd and invertible moduloH, including its negative
integer values; this is only a modular coefficient rule, never a negative
gap or a negative semigroup term. All actual requested gaps are positive.
The shift choices may vary by row and depend onN, but never on input keys.

## MR2. True matching parents for every branch

The2-parent is supplied by the current higher-v request as inRT1:

    2g_v=g_(v+1)+(q+k)H, k in{0,1},

withtopv replaced by the pureHmultiple(2q+1)H.
For the3-parent letp_v=(c_previous2^v modH), andw_v=(c_current2^(v+t)modH).
Then3r_v-p_v-w_v is an integer multiplea_vH byMR2. Since0<r_v<H,
0<p_v<H and0<=w_v<H, this difference is strictly larger than-2H, so

    a_v>=-1.

The earlier-row request isq_previousH+p_v. Ifv+t<h, the current-row
higher-valuation requestqH+w_v is completed. Ifv+t>=h, w_v=0 andqH
is a genuine positiveHmultiple. Therefore

    3g_v=(q_previousH+p_v)+(qH+w_v)+(1+a_v)H.                (MR3)

Every term is genuinely held and its coefficient is nonnegative. The
extra unit of physicalH-slack inMR1 is exactly what pays a possible
negative modular carry. This is why the same arbitrary branch cannot be
asserted forq_previous=2q without an additional carry check.
At the first row3g>=3BH/2>C, so no earlier coefficient condition is needed.
All actual passes are matching, and all completed parent orders persist.

Afterq=2, finishq=1 withc_1=3^(-1)c_2 modH. The earlierRT2 formula gives
3g_(1,v)=g_(2,v)+(1+j)H, j>=0;2parents come from current higher-v requests.
This terminal row is again matching and actually obtains a VS-compatible
seedf_v=H+(c_12^v modH) at every valuation.

## MR3. Whole-word integration and separate fee currencies

This is a collective seed prefix BEFORE the general valuation stages.
VS2 supplies the later3g and2g+h parents from its actually acquiredf_v
and the higher-valuation dense-tail orders completed during those stages.
Thus it can replace RS's independent seed ladders without requiring
checkpoint-equivalent arrays. General requests and the final cleanup
remain literal complete insertion passes in the same original input.

There are at mosth(b+1) requested seed passes; every actual pass has at
mostN/2 moves, C<=W+(N-g)_+ and scans=(N-g)_+. The safe total bound is
O(Nh(1+b)) for each currency. This construction does NOT yet meet RS5's
O(N logN) TOTAL gate: reducing moves while retaining all these scans
would still be insufficient.

The new freedom is free actual multiparent branching. Row choices can use
identity(t=1),reflection(t=2),inverse-minus-five(t=3),and larger odd
multipliers3-2^t, as well as the inverse3 residue represented byt=h.
It is not a single inverse-three lineage with idle steps. Nevertheless no
independence, small-bias, or joint ordinary traffic bound follows merely
from the number of choices. Actual character aliases must be proved and
any deterministic table selection must be input-independent.

RG5 still applies inside each row. The unresolved positive task is a
common all-row rank-traffic payment for a well-chosen fixed shift table,
or a changed support architecture with genuinely fewer paid scans.
The fixed-coefficient bit-reversal tensor should be tested on the SAME
new complete prefix before claiming that its repeated traffic disappears.

## MR4. Fresh literal boundary verification

The same-prefix -check.py/-audit.json run46,980 actual histories, including
all permutations throughN8, random sources throughN512 and shared
bit-reversal tensors throughN65536. Every row's2g/3g is checked BEFORE
its real insertion, every successful pass asserts matching, and every
final seed order is checked. Totals:147,435 passes,201,014 true parent
checks,95,372 final seed orders,2,319,137 moves,12,050,913 comparisons,
10,383,940 scans. The tensor's finite decrease from the fixed coefficient
version is only a diagnostic and does not establish any improved order.
