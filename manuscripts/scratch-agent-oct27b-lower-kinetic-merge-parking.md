# A collective endpoint payment for an arbitrary two-slope kinetic merge

2026-10-27. KM TARGET in the separate open note is now proved below.
The proof is finite, all-size and permits EVERY subset of crossings.
It does not yet convert CB's coupled routing distance into actual moves.

## KP1. Ordered bipartite source transpositions

Number original sources 1,...,m in increasing value order at a fixed
segment's left endpoint. Give each source a sign + or -. Select any
set A of distinct pairs (i,j) with i<j, i positive and j negative.
Execute their transpositions in any order satisfying:

* at one fixed positive i, its selected negative partners increase;
* at one fixed negative j, its selected positive partners decrease.

Start source i in abstract slot i and swap the CURRENT slots of the
named source identities. Let pi(i) be source i's final slot and M=|A|.
Then every positive source satisfies pi(i)>=i and every negative source
satisfies pi(j)<=j. More strongly, with

    T=sum_(positive i) [pi(i)-i],
    V=Inv(the final negative-source labels in slot order),

one has

    T >= M+V >= M,
    sum_i |pi(i)-i|=2T >=2M.                       KP1

The negative-label inversion count V concerns their RELATIVE ORIGINAL
source labels as they appear in current slot order; plus sources are
discarded before counting these inversions.

## KP2. The legal canonical row order

All such orders are linear extensions of the same partial order. Any
two incomparable selected transpositions have disjoint source supports,
since sharing a source imposes an order by the stated rules. Their
permutations commute. Swapping adjacent incomparable elements connects
any two linear extensions, so the endpoint pi is independent of the
chosen legal order.

Choose the legal canonical order: positive source i DECREASING, with
its negative partners increasing within its row. When processing row i,
source i is still at slot i. Every earlier transposition involved two
source identities with indices greater than i; hence all selected
negative partners currently occupy slots strictly greater than i.
The final slot of source i is therefore greater than i when the row
is nonempty. Later rows never swap this source identity. This proves
pi(i)>=i for every positive source.

For negative sources use the equally legal canonical order: negative
source j INCREASING, with its positive partners decreasing. Before its
row, source j is still at slot j, and all earlier transpositions were
supported on source indices smaller than j. All its current positive
partners occupy slots strictly smaller than j; its final slot is below
j and later rows leave this source alone. Hence pi(j)<=j. Total slot
sum is preserved, so the full footrule is exactly twice T.

## KP3. One whole row has a nonnegative parking correction

Return to the decreasing-positive canonical order. Just before row i,
let its selected negative labels be x_1<...<x_d, at current slots
p_1,...,p_d, all strictly greater than i. The successive swaps give

    x_1 -> slot i,
    x_(t+1) -> slot p_t  (1<=t<d),
    positive i -> slot p_d.

Other sources stay in their slots. Consequently this row increases T
by exactly p_d-i. T here is the total displacement of processed positive
sources; unprocessed positive sources are still at their original slots.

Let m_i be the number of NEGATIVE source slots in (i,p_d], including
the slot p_d of x_d. Processed positive sources and all other positive
slots in this interval are EXCLUDED, so m_i<=p_d-i. We claim

    Delta V <= m_i-d <= p_d-i-d.                   KP2

For a negative source z outside the selected list, let p_z be its current
slot. Negative sources in slots below i have source label below i:
earlier rows had support only on original source indices greater than i.
Thus their labels are smaller than EVERY x_t, and they create no change
of inversion relation with the selected sources. We may ignore them.

For an unselected negative z in a slot above i, count the change in its
inversion relations with the selected list:

* If z<x_1, the change is 1{p_z<p_d}. Inserting x_1 at i creates one
  inversion; deleting x_d at p_d removes one exactly when p_d<p_z.
* If z>x_d, the change is -1{p_z<p_d}, hence is at most 1{p_z<p_d}.
* If x_t<z<x_(t+1), only the replacement of x_t by x_(t+1), insertion
  of x_1, and deletion of x_d can matter. Insertion of the smaller x_1
  at i gives no inversion. Replacement at p_t changes the count by
  1-2*1{p_z<p_t}; deletion changes it by -1{p_d<p_z}. Thus the total is

      1-2*1{p_z<p_t}-1{p_d<p_z} <=1{p_z<p_d}.

Every unselected negative therefore contributes at most one if its
slot is in (i,p_d), and at most zero otherwise. Summing gives at most
the number U of UNSELECTED negative slots in (i,p_d).

Among the selected negative labels themselves, the final x_1 is the
smallest and lies first at i. The relative order of x_2,...,x_d is the
former relative order of x_1,...,x_(d-1). Therefore their inversion
count decreases by exactly

    A=#{t<d:p_t>p_d},

the former inversions involving the largest label x_d. All other negative
inversion relations are unchanged. The total Delta V is at most U-A.
Since m_i=U+1+#{t<d:p_t<p_d} and
d=1+#{t<d:p_t<p_d}+A, one has U-A=m_i-d. This proves KP2.

It follows that the quantity T-M-V is nondecreasing at every complete
canonical row. It starts at zero. This proves KP1 without assuming the
negative slots remain in label order, without a false one-swap
footrule monotonicity, and without bounding an individual source's
displacement by its degree.

## KP4. Application to the actual carried kinetic activation set

On an original CB parameter segment, label the affine original keys by
their increasing raw value at the segment's left endpoint. Crossings
inside the segment are exactly + source i/- source j pairs with i<j.
For a fixed + source their crossing times increase with the - source
label; for a fixed - source they decrease with the + source label.
Thus ANY subset, including the set activated by any actual rough prefix,
satisfies the partial-order conditions of KP1.

At each activated critical pair the actual current source assignment
switches by that original-source transposition. Let P_t(s) map actual
PHYSICAL slots to original-source labels at parameter s. The relative
endpoint source permutation is

    P_t(b) P_t(a)^(-1).

It is the ordered product of those activated transpositions, with a
harmless inverse depending on the convention; inversion leaves the
footrule unchanged. KP1 therefore proves

    sum_(physical slots k)
       |rank_a(source_at_t,b(k))-rank_a(source_at_t,a(k))|
       >= 2 * #{activated critical original-source pairs}.   KP3

The rank in KP3 is the ORIGINAL SOURCE VALUE rank at s=a. It is NOT
physical key displacement in either sample. P_t(a) can be an arbitrary
current rough routing, so the distinction is essential. This is a true
all-history collective source-routing demand, compatible with KA's
monotone activation inventory. Converting this coupled rank distance
into original-law actual insertion cost remains open.

## Independent verification

The companion new checker exhausts every selected subset of every binary
sign word through length eight under the canonical row order; it checks
the exact Delta V bound at EVERY row, directional displacement, KP1,
and exact agreement with true nonuniform two-slope crossing-time order.
Additional random larger words use nonuniform initial values and chosen
parameter intervals. This is calibration of the all-size proof above,
not its justification. No old audit is rerun and no frozen file changes.
