# Reflection row with odd parent 7 and envelope exponent 1/3

2026-10-27. Corrected independently audited reflection branch. “Reflection t=2” means the coefficient identity

    c_previous=(3-2^2)c_current=-c_current,

while the physical odd parent is L=7=3+2^2. It is not a direct 3-parent construction. Entry acquisition of H,H+1 is charged separately.

## RF1. Conditional reflected-row lemma

Let H=2^h, c odd modulo H, and put

    r_v  = c 2^v mod H,
    r'_v = -c 2^v mod H,
    Y_v  = 10*2^((h+2v)/3),
    A_v  = ceil(Y_v).

Assume a genuinely retained prior row has gaps

    f_v=H q_v+r_v,  q_v<=A_v,  v=h-1,...,0,

processed in descending valuation order. The reflected row requests

    g'_v=H A_v+r'_v,  v=h-1,...,0.              (RF1)

The assumption q_v<=A_v is the only prior-row hypothesis. For initial c=1, the actual entry already holds

    f_v=2^v(H+1)=H2^v+2^v,  2^v<=A_v,

so no first table is free under an unproved assumption. For other c, the prior row must have been acquired and paid for elsewhere.

## RF2. Actual parents of the reflected row

For v<h-1, the residue identity

    2r'_v=r'_(v+1)+k_2H,  k_2>=0

gives

    2g'_v=g'_(v+1)+(2A_v-A_(v+1)+k_2)H.

Since A_(v+1)<=2A_v, this is a nonnegative positive combination of the next reflected-row gap and held H. At v=h-1, 2r'_(h-1)=H, so the double is a positive multiple of H.

The reflection residue identity is

    7r'_v=r_v+2r'_(v+2)+k_7H,  k_7>=-2,       (RF2)

where an out-of-range v+2 term is zero. Using the retained prior gap f_v=Hq_v+r_v, the reflected gap satisfies

    7g'_v=f_v+2g'_(v+2)
       +(7A_v-q_v-2A_(v+2)+k_7)H.              (RF3)

The coefficient is nonnegative. Indeed q_v<=A_v, k_7>=-2, and

    1+2Y_(v+2)/Y_v=1+2^(7/3)<7.

Ceiling losses are bounded by four and Y_v>=10; if v+2>=h, the absent term only makes the inequality stronger. Thus 7g'_v is actually held before its module. Every parent in RF2/RF3 is a real held order; no negative physical gap occurs.

## RF3. Paid compilation of the odd parent

If 2g and 7g are held, then 9g=7g+2g is already held. The literal module executes only the two possible passes

    3g, g.

Before the 3g pass, 6g=3(2g) and 9g are held. Before the g pass, 2g and 3g are held. Therefore every executed pass is matching, and each costs at most 3n, including comparisons and scans. A helper already in the current positive semigroup is skipped pointwise.

There are at most h reflected modules, so this branch costs at most

    2h passes,  TOTAL<=6nh,  scans<=2nh,          (RF4)

in addition to separately charged entry and prior-row costs. The initial c=1 row is the actual 2^v(H+1) entry stock; arbitrary coefficient rows remain conditional paid inputs.

Reflection alternates c and -c, so repeated reflection does not enlarge the coefficient orbit. It is a legitimate O(nh) opposite-stock preconditioner for a later geometric or variable-base row, but it is not by itself a root-cover theorem or a complete PST fee bound.

## RF4. Audit

The companion checker uses an exact integer cube-root ceiling for A_v, checks the initial c=1 row from the true H,H+1 entry, checks every reflected 2-parent and 7-parent before its module, executes only 3g,g, and runs literal modules after first executing the entry passes on a nonvacuous array. It checks the matching bound for every executed helper. The fresh run covers h=8,...,12: 400 arithmetic parent checks, 50 helper-parent checks, 25 executed helper passes, and two literal input histories with 4,795,950 moves, 5,111,773 comparisons, and 319,748 scans. These checks validate this branch only; they are not an asymptotic fee claim.
