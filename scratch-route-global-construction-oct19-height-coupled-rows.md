# A true coupled height family of complete macro rows

2026-10-19. This concerns actual complete Shell passes on length2R,
not independently chosen gates. It supplies a new coupling for the
row-constant-height affine word. It is not yet an ordinary cost bound.

Let K divide R. An entry consists of physical rows L,R of length R,
each K-sorted. Choose any fixed offset sequence c_1,...,c_p>=0.
For every integer u>=0, start from this SAME entry and execute the
whole row word

    w_u=(R+uK+c_1,...,R+uK+c_p).

All these passes have gaps at least R and are genuine disjoint macro
matchings. Retained K-order is preserved. Write L_u(i),R_u(j) for
the actual state in counterfactual history u at a common checkpoint.
Extend each row to integers with -infinity below0 and +infinity at
and aboveR. Out-of-range edges are then inert. For u<v put
Delta=(v-u)K. The following FOUR interlacing inequalities hold at
every checkpoint:

    L_u(i) <= L_v(i) <= L_u(i+Delta),                  (HR1)
    R_v(j) <= R_u(j) <= R_v(j+Delta).                  (HR2)

They hold initially because every family member has the same K-sorted
rows. At a pass of common offset c, the actual updates are exactly

    L'_u(i)=min(L_u(i), R_u(i+uK+c)),
    R'_u(j)=max(R_u(j), L_u(j-uK-c)).                  (HR3)

For the first inequality in HR1, the old left operands are ordered
by HR1, and the right operands obey
R_u(i+uK+c)<=R_v(i+vK+c) by HR2. For its second inequality, compare
L'_v(i) with L'_u(i+Delta): the left operands are ordered by HR1,
while R_v(i+vK+c)<=R_u(i+vK+c) by HR2. Taking minima proves both.

For the first inequality in HR2, compare R'_v(j) with R'_u(j).
The old right operands are ordered by HR2, while
L_v(j-vK-c)<=L_u(j-uK-c) by the shifted inequality of HR1.
For the second, compare R'_u(j) with R'_v(j+Delta).
The old right operands obey HR2, and the left operands are ordered
by the unshifted inequality of HR1 at j-uK-c. Taking maxima proves
both. This closes an induction for the whole actual family.

No numerical-rank coarea, independent input at different heights,
or ordinary physical-prefix dominance is used. Ordinary prefix
dominance is false for the general g versus g+K comparison and is
not an interpretation of HR1--2.

For the affine construction, specialize c_j=h3^j in decreasing j
and use a common predetermined u throughout the row. Its parent
certificate remains valid. The desired genuinely stronger next
statement would bound the actual counterfactual pool

    sum_(u=0)^d W_(w_u)(x)

by a shared population cost rather than d independent worst rows.
HR1--2 do not yet prove this: two operands of a successful min gate
can both increase with u, so the success indicator need not be
monotone in u. Also the fixed two-macro-row decomposition must be
paid or localized before it can apply to unrestricted physical
length. Those are the actual remaining cost obligations; no final
Shellsort exponent is changed by this coupling alone.

An independent literal binary check examined 95,908 K-sorted two-row
entries for R=2,...,8 and every divisor K of R, with four actual height
histories and five common offsets in each case. All 479,540 coupled
checkpoints obey HR1--2. The proof, rather than this finite check,
establishes arbitrary rank arrays and arbitrary row lengths.

## A common operator, with an exact shifted input

There is a useful equivalent coupling, beyond the inequalities.
In history u, right sites j<uK are never compared, since every offset
uK+c is nonnegative. Reindex the remaining right row by j'=j-uK.
Then ALL family members execute the SAME macro comparator sequence
with offsets c_1,...,c_p, on the common left row and the right input

    R^(u)(j)=R_initial(j+uK),  0<=j<R-uK,
    R^(u)(j)=+infinity,       j>=R-uK.                 (HR4)

The extra sentinel comparisons are ordered and cost no moves, so
this equality preserves the actual whole-row move count. It is an
analysis representation; no sentinel or physical reindexing is
executed by the Shell word. Initial K-order makes these right inputs
pointwise nondecreasing in u. Ordinary comparator monotonicity then
gives L_u(i)<=L_v(i) and R_u(j)<=R_v(j+Delta); the other two
inequalities retain the stronger initial interlacing.

Increasing the right input does NOT make the total move count
monotone: with one left key5, right keys0,2, and comparator sequence
to the first then second right site, the cost is1. Replacing right0
by4 changes the left path to5->4->2 and costs2. Thus HR4 cannot be
turned into a cost monotonicity claim. Its potential use is a single
common-operator sensitivity or shared-population estimate for this
monotone family, with all columns of each history retained.
