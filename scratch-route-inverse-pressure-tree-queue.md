# Plane-tree queue form of the exact binary matching update

2026-10-18. Positive exact reformulation for access-lemma discovery, not
an asserted fee domination. All states are the SAME genuine lower ideal.

Work in m=q+1 runner counts a, extending a_(r+m)=a_r-1, and use
z_r=1+a_(r+1)-a_r. The initial and every real later state is q,m-held,
so z>=0, sum z=m-1 and its cyclic Lukasiewicz word is z-1.
For any real matching gap g, the predecessor excess at frontier r is

    e_r=a_r-a_(r-g)=sum_(j=r-g)^(r-1)(z_j-1).

Write g=km+s,0<=s<m. The chip mass of each full period is m-1,
so this becomes the exact queue-window formula

    e_r=sum_(j=r-s)^(r-1) z_j - s - k.                  (QW1)

Let u_r=max(e_r,0). The complete actual binary matching update is

    a'_r=a_r-u_r+u_(r+g),
    z'_r=z_r+u_r-u_(r+1)+u_(r+1+g)-u_(r+g).           (QW2)

A legal named rank edge at p is a left fee precisely when e_(p modm)>=0,
and a right action precisely when e_((p+g)modm)>0; true parents prevent
both. Ties are retained. These equations are exact in the swapped-anchor
plane-tree frame and involve no separately chosen periodic input.

For static-window node gaps g around m*J, QW1 asks for a cyclic subtree
queue window with surplus roughly J. Thus the Gray residue sweep can be
viewed as a search among surplus windows in ONE evolving Lukasiewicz
word. The tree hook ratio pays the interleavings of the initial lastchild
remainder. A successful access-lemma argument would have to show that
repeated paid windows either grow a laminar remainder by a fixed factor
or consume one of those actual interleavings, with the full QW2 update
included. The equations alone do not establish either alternative.

In particular e>=0 is NOT determined just by tree depth: it is an
interval offspring surplus (a pending-child queue difference), while
depth counts ancestors. Equating those two would incorrectly identify
many genuine states. Likewise source components can contain diamonds:
q16,g122,N156, the <16,17> downward closure of{122,138,139,155} has
active source set{0,1,16,17,33};0,16,17,33 form a diamond. A boundary or
dual-tree surgery is required, not a claim that the source graph itself
is a tree. The independent concrete component-diamond.py preserves this
ordinary witness; it is not a global obstruction or a stopping result.

## Keep numeric component contacts in the record

The actual-fee route subsequently strengthened the numeric inverse Horn
representation: all its implications pair up into EQUALITIES (including
boundary zero components), leaving hard exclusions between equality
components. That theorem and its independent numeric checks are in
scratch-route-actual-positive-numeric-components.md. I did not rerun its
checker.

For any numeric inverse variable i, let I_i=(Y_i,Y_(i+g)). Along an
old-R equality edge i<j=i+R, old order makes both interval endpoints
increase, and the equality condition is exactly their overlap. Each
component therefore has a connected numeric union interval. However
these hulls do NOT determine compatibility. The actual-fee route gives
N10,g5,Yidentity,S={6,9}: five singleton interval hulls overlap pairwise,
while their actual component conflict graph is only a5-cycle. In
particular two independent selected components can have overlapping
numeric hulls. A proposed Hook injection must retain the actual positional
old-order contacts and cannot replace them by interval overlap conflicts.
The generic graph realization with large anchors further shows why only
the true static-window child image/Gray structure can supply the missing
control; the arbitrary component grammar is not itself a low-fee theorem.
