# Linear actual one-child traffic from a metric midpoint priority

2026-10-19 positive construction continuation. This strengthens the
paid DR class, but does not cover arbitrary ordinary rows or solve
the whole-word worst-case problem. Sections MW4--MW6 below give a
compatible deterministic priority selection on the existing spaced DE
support. This does not pay a general multi-branch ordinary history.

## MW1. One input-independent metric tree on the actual colors

Let A be any finite distinct offset set in (0,q). Build a binary
search tree with initial physical search interval (0,q). At each
nonempty node with inherited interval (l,r), choose from its actual
colors a pivot d minimizing |d-(l+r)/2|, breaking ties by smaller d.
Recurse with (l,d) and (d,r). Give the node pivots any priority order
consistent with ancestor-before-descendant. Its Cartesian tree in
ordinary ASC offset order is exactly this metric tree.

For every nonempty root-to-leaf branch, with search widths w_j,

    w_(j+2) <= (3/4) w_j,
    sum_j w_j <= 8q.                             (MW1)

If a child has width at most 3w_j/4, the asserted grandchild bound is
immediate. Otherwise suppose it is the left child, so d>l+3w_j/4.
The closest-midpoint rule forces every smaller remaining color to
be at most l+r-d<l+w_j/4: any intermediate point would have been
closer to the parent's midpoint. All those colors are below the
left child's midpoint (l+d)/2. Its pivot is therefore their MAXIMUM.
Its right subtree is empty and its only possible nonempty grandchild
has width at most w_j/4. The right-child case is the reflection.
Summing each pair of levels proves MW1. No spacing or randomness
assumption on A is needed.

## MW2. The actual DR population fits the inherited metric interval

Use the exact finite DR one-child theorem from
scratch-joint-history-oct19-descending-row-one-child.md. At a current
bank let S,T be its source/sink window origins, z=T-S, and m the
common real window length. Its feasible GLOBAL offsets lie in

    [z,z+m]=[z,U].

Initially this interval is [0,q]. Suppose it is contained in the
current tree search interval [l,r]. For a successful pivot d put
a=d-z. DR's two possible surviving children have the following
actual window parameters:

    right child: z'=d, m'=m-a, U'=U;
    left child:  z'=z, m'=2a-m, U'=2d-U<=d.

These are the real finite source/sink windows, not a resampled bank.
The right child is contained in [d,r]; the left child, if nonempty,
is contained in [l,d]. Outside gates are permanently inert as in DR.
Thus throughout the ONE actual ordinary history,

    m_j <= w_j.                                  (MW2)

At an inert pivot d the actual bank can be clipped to the SAME right
window WITHOUT a swap when z<d<U. Indeed DR's active-offset suffix makes every
color <=d permanently inert. Every future active offset >d uses
only the old source prefix of length m-a and old sink suffix of
that length. The zero pivot itself says every aligned pair of this
new window is ordered. Its two rows are still DESC. Thus the exact
right-child parameters above hold also at an inert pivot, with zero
fee. This clipping is essential: merely leaving the old bank in
place after an inert node would not prove m_j<=w_j.
If d<=z, take the right tree child and leave the bank unchanged;
its lower endpoint is already at least d. If d>=U, take the left
tree child and leave the bank unchanged, since its upper endpoint
is already at most d. These two exterior zero-pivot cases preserve
MW2 without asserting an active-offset suffix past the bank boundary.

## MW3. Whole finite ordinary fee for the DR class

At a node at most m_j actual matching gates can succeed. Combining
MW1 and MW2 yields

    W_actual_DR_bank <= sum_j m_j <= 8q.          (MW3)

The same proof, starting with arbitrary physical origins, uses the
initial search width in place of q. In particular the full finite
two-DESC-row q-held population, including every boundary gate, has
linear fee for this ONE input-independent priority. No average over
inputs or executed words is taken.

The ordered numerical populations of DR6 remain valid independently;
their real bank lengths sum to the physical population. Summing a
fresh initial width q per population would not prove a linear total.
MW7 below instead shows that the SAME global metric tree already
has a linear restricted-interval charge, so no new priority or fresh
q budget is needed for each of those populations.

## Remaining whole-word obligation

For arbitrary ordinary rows, the one-child invariant can fail. The
existing q-held median-priority quadratic examples are not excluded
by MW3. The compatibility proof below permits a modified DE10 priority
while retaining the same O(log q/loglog q) broad height order in
all its polynomially many coordinate orders. A shared charge for actual
multi-branch ordinary history is still needed. MW3 supplies a linear genuine class
which such a decomposition may use; it is not a global upper bound.

Fresh scratch_joint_history_oct19_metric_one_child.py enumerates all
Catalan ordinary two-DESC-row vertically held populations through
q=9, with three independently sampled offset subsets per population.
Its 20,748 whole histories contain 51,138 actual tree-path nodes,
3,016 inert pivots (including exterior pivots), and 124,832 actual
successful gates. It checks the real finite windows and their held
conditions, every two-level metric-width contraction, the weighted
fee bound, and equality of complete output and move count with the
ENTIRE literal fixed-priority word, including the ignored branches.
All passed. The argument above, rather than the bounded enumeration,
is the all-size proof.

## MW4. Existing support spacing bounds the metric-tree height

The live DE12--DE13 construction in
scratch-route-transport-word-oct19-directed-expander-word.md already
has d=|A|=O(log q) and pairwise offset spacing at least

    rho=floor[q/(2^20 d)]>=q/(2^21 d).

The last inequality holds throughout the active large-q range, where
q/(2^20 d)>=2. Keeping this floor is necessary in the exact finite bound.

No support modification is required here. By MW1, after every two
levels a nonempty branch's physical width contracts by 3/4. An open
interval of width below rho contains at most ONE offset. Hence the
metric tree's vertex height is at most the integer

    J=2 ceil(log(2^21 d)/log(4/3))+3=O(log(d+1)).       (MW4)

The estimate allows offsets arbitrarily close to 0 or q: the spacing
is between selected offsets, not between an offset and the two
exterior boundaries. Once width falls below rho there can be one
remaining vertex, which is included by the final additive constant.

## MW5. How many priorities retain the metric tree

For the metric tree T on d vertices, let s_v be the number of vertices
in the subtree rooted at v. Under a uniformly random execution order,
the event E that EVERY ancestor precedes its descendants has exact
probability

    P(E)=1/product_v s_v.                              (MW5)

This is the rooted-tree hook formula, and follows directly by induction:
the root must be first (probability 1/d); the two induced child
permutations are uniform and independent; their interleavings impose
no further condition. Also

    sum_v s_v=sum_w (depth(w)+1)<=d J.

By AM--GM, product_v s_v<=J^d. Thus

    P(E)>=J^(-d)=exp[-O(d loglog(d+2))].                (MW5a)

This is stronger than using only 1/d!, which would lose the
sublogarithmic simultaneous height conclusion.

## MW6. One deterministic order retains the broad coordinate tests

Let F_q be the same family of at most 4q^2 total coordinate orders
used in DE10. Let R_d count the successive record minima in a uniform
permutation of d objects. For a fixed Cartesian-tree site, ancestors
on each side are dominated by R_d. Consequently, for any integer k,

    P(some F_q tree has height>2k)
       <=8q^2 d P(R_d>=k).                            (MW6)

Define k to be the smallest integer in {1,...,d+1} for which

    8q^2 d P(R_d>=k)<(1/2) J^(-d).                   (MW6a)

This is a finite computable definition: R_d has its exact rational
distribution given by

    E z^(R_d)=product_(j=1)^d [1+(z-1)/j],

and at k=d+1 its tail is zero. MW5a and MW6 imply a positive
probability that BOTH E and every height test hold. Select the
lexicographically first execution order satisfying these two finite
conditions. This defines ONE input-independent deterministic order;
the actual execution itself is never randomized.

Writing u=1+log q, the size bound d<=C_0 u, MW4, and

    P(R_d>=k)<=(e H_d/k)^k,
    H_d<=1+log d,

give, for a sufficiently large absolute C and all sufficiently large q,

    k<=C u loglog(u+e^e)/log u
      =O(log q logloglog q/loglog q)=o(log q).         (MW6b)

Indeed for this trial k, log[k/(e H_d)]>=(1/2)log u
eventually. The negative logarithm of its tail is then at least
(C/2)u loglog(u+e^e), while the right-hand condition requires only
d log J+log(16q^2 d)=O(u loglog(u+e^e)). Choosing C larger
than that absolute constant proves MW6a. The bounded initial range
is covered by the exact finite definition of k; no asymptotic
inequality is asserted without that finite fallback.

For this SAME selected order:

* every actual whole DR bank has W<=8q by MW1--MW3;
* every certified actual one-child source in any F_q order has at
  most 2k active phases, including input-dependent left/right choices;
* ASC's Cartesian height is still at most J=O(log d), automatically
  because its tree is exactly T.

The old additional O(log d) tests in all the small-parameter H_q
coordinate frames have NOT been shown to survive this new condition.
They must not silently be claimed as simultaneous here. The broad
F_q height bound is slightly weakened from DE10's O(log q/loglog q)
to MW6b, which is nevertheless o(log q). Its use still requires a
genuine actual one-child certificate in the claimed coordinate frame.

All endpoint expansion, displacement moments, global support spacing,
codegree and relation estimates are independent of stage priority,
so this modification changes none of those structural hypotheses.
This compatibility result adds no gaps and no passes. It upgrades a
genuine paid source class without yet resolving the ordinary
multi-branch whole-word obligation.

### MW6c. Geometric packing removes the extra triple logarithm

The J^d bound in MW5a is valid, but spacing plus the metric contraction
gives the stronger bound product_v s_v<=exp(C_* d), with C_* an
absolute constant. In particular the original broad DE10 height ORDER
O(log q/loglog q) can be retained, with changed absolute constants.

For each integer b>=0 put in class b those search nodes whose width
w is in [2^b rho,2^(b+1) rho). Within one such class, no ancestor
chain has more than six nodes: after six descendant steps MW1 gives
a factor at most (3/4)^3<1/2. Distinct search intervals are disjoint
or nested. Their total width within the class is therefore at most
6q (integrate their pointwise multiplicity, which is at most six).
The number of class-b nodes is at most 6q/(2^b rho).

A width-w interval contains at most 1+w/rho selected colors. Thus
s_v<=2^(b+2) in class b. Nodes with width below rho have s_v=1
and contribute zero. Summing every nonnegative scale gives

    sum_v log s_v
      <=sum_(b>=0) [6q/(2^b rho)](b+2)log2
      =36 log2 (q/rho)
      <=36 log2 * 2^21 d = C_* d.                    (MW6c)

This proof uses the actual spatial intervals; the general statement
for all height-O(log d) trees would be false. The fixed spacing
constant makes C_* large but absolute, which affects only constants
and the finite initial range.

Consequently replace the exact test MW6a by the stronger-probability
version

    8q^2 d P(R_d>=k)<2^(-C_0 d-1),
    C_0=36*2^21.                                    (MW6d)

This rational right-hand side equals exp(-C_*d)/2, so the finite
test uses only integer/rational arithmetic. Again k=d+1 always
works and its tail is exactly computable. A trial
k=C u/log u has log[k/(eH_d)]>=(1/2)log u eventually, so its tail's
negative logarithm is at least Cu/2. The right-hand exponent in
MW6d is C_* d+O(u)=O(u). A sufficiently large absolute C therefore
gives

    k=O(log q/loglog q).                             (MW6e)

The same lexicographically first intersection selection now retains
this stronger broad height order together with the actual DR and
MW7 restricted-bank linear fees. The old H_q small-parameter gates
other than ASC are still not claimed. No execution is randomized.

## MW7. The SAME tree pays every restricted bank by its own length

Let I=[alpha,beta] be ANY interval of length m>0 contained in the
global search interval (including either exterior endpoint). On a
root-to-leaf branch P of the metric tree, charge a node only if its
pivot is in the interior of I, with charge at most min(m,w), where
w is that node's search width. Then

    sum_(charged nodes in P) min(m,w)<=18m.            (MW7)

Here is why the ambient q does not reappear. Before the first pivot
in I all charges are zero. Charge that first pivot at most m. In its
surviving child, at least one search boundary is now inside I. If the
search width is already at most 2m, MW1 pays the entire remaining
branch by 16m. Otherwise its midpoint lies strictly OUTSIDE I on
the side of the other boundary. Any subsequent pivot inside I must
then be the extreme remaining I-color nearest that external midpoint:
any less extreme I-color would be farther away. The intervening
pivots outside I only tighten boundaries and have zero charge.

At the next pivot inside I, if the width has fallen to at most 2m,
the same 16m bound applies. If not, the extreme-pivot observation
applies. Its child toward the external boundary has NO remaining
color in I; its other child has both search boundaries inside I,
so width at most m. This node costs at most m and the latter child
costs at most 8m by MW1. These alternatives prove MW7 with slack.
No assumption about the number of selected colors inside or outside
I, or about their spacing, was used.

For an actual finite DR bank with original feasible interval I of
length m, every node that can cost anything has pivot in I. Its
actual bank length never exceeds m, and MW2 keeps it at most the
current search width. Thus its ENTIRE literal history under the
SAME global metric priority has

    W_actual_restricted_DR<=18m.                       (MW7a)

In particular the ordered numerical populations of DR6, whose aligned
physical windows have lengths m_j with sum_j m_j=q, satisfy

    W_actual_ordered_populations<=18 sum_j m_j=18q.     (MW7b)

All cross-population comparisons are already ordered and never move
any key, because their physical population order agrees with their
strict numerical population order. Population boundaries therefore
stay fixed in this one actual history. MW7a pays each inherited
population by its own real length; it does not choose a separate
word for each population or sum an independently maximized ambient
q cost. General interleaved populations can have external injections
and are not included in MW7b.
