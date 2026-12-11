# A same-input quadratic lower for median-preorder macroband sorting

2026-10-11. Independent analytic proof and actual-comparator verifier.
This concerns the triangular macroband submodel; it does not extend the
earlier full-Pratt recursive stock analyses or claim a lower for every
possible macroband gap order.

## Model and the result

Let N=2H. Write left positions as L_i=i and right positions as R_k=H+k,
with 0<=i,k<H. Macro gap H+j, 0<=j<H, is exactly the matching

\[
 D_j=\{(L_i,R_{i+j}):0\le i<H-j\}.                \tag{1}
\]

Execute every D_j once. A successful comparator exchanges an inverted
left/right pair. Every left value can only decrease and every right value
can only increase, so all completed comparisons stay sorted forever.
The resulting permutation nevertheless depends on the gap order.

For each H=2^k, k>=1, consider either depth-first median preorder:

* lower median: on inclusive [lo,hi], process floor((lo+hi)/2), then
  recursively its lower interval, then its upper interval;
* upper median: use ceil((lo+hi)/2), with the same recursive order.

There is one explicit permutation for each convention with actual cost

\[
 \boxed{\frac{H^2}{8}+\frac H4
          =\frac{(H/2)(H/2+1)}2=\Theta(H^2).}      \tag{2}
\]

Thus these median-first schedules have quadratic worst-case move cost.
They cannot satisfy an O(H log H) actual-cost recurrence from a sorted
middle diagonal. The construction uses one input for the entire order,
rather than summing extremizers for incompatible recursive subproblems.

## Parity-filtered order lemma

For H=2^k, the lower-median preorder visits the even gaps in precisely
the order 0,2,...,H-2. The upper-median preorder visits the odd gaps in
precisely the order 1,3,...,H-1.

For the lower case, the root H/2-1 is odd when k>=2. Its left interval
has size 2^{k-1}-1: the perfect median tree on this interval has odd
internal vertices and even leaves, and left-before-right traversal visits
those even leaves increasingly. Its right interval is an even translation
of the lower-median tree of size 2^{k-1}, to which induction applies.
H=2 is immediate. This proves the first assertion.

For the upper case, the root H/2 is even. Its left interval is the upper
tree of size 2^{k-1}; its right interval of size 2^{k-1}-1 is a perfect
tree with even internal vertices and odd leaves. Apply induction and
left-before-right traversal. Again H=2 is immediate.

This lemma asserts the filtered order, not that every filtered gap is a
leaf; the unbalanced endpoint of an even-size interval needs that care.

## Explicit rank assignment

Put M=H/2. Use ranks 0,...,4M-1, divided into a low block [0,M), an active
middle block [M,3M), and a high block [3M,4M).

For both conventions set

\[
 L_{2a}=3M-2a-1,\qquad L_{2a+1}=a,
                     \quad 0\le a<M.             \tag{3}
\]

For lower median set

\[
 R_{2b}=3M-2b-2,\qquad R_{2b+1}=3M+b.             \tag{4L}
\]

For upper median instead set

\[
 R_{2b+1}=3M-2b-2,\qquad R_{2b}=3M+b.             \tag{4U}
\]

These are permutations of all 4M ranks. All odd left positions carry
low ranks; one right parity carries high ranks; the active left-even and
other right parity together carry exactly the middle ranks.

## Hidden comparisons remain no-ops

In the lower case, active comparisons are precisely left-even/right-even
edges, hence even diagonals. An odd diagonal compares an active left rank
with a high right rank, or a low left rank with an active right rank. On
even diagonals the other edges compare low left ranks with high right
ranks. All these hidden comparisons are already ordered.

This stays true after every active swap: active values remain in the middle
rank block, while the low and high values never move. Thus **every** hidden
comparator is a no-op throughout the whole trajectory. The upper case is
identical with right parities exchanged: active edges occur only on odd
diagonals, and every other comparator stays ordered.

In particular the early sorted middle diagonals can impose no restriction
on the active lower/upper rectangles: all their comparisons are hidden by
the rank blocks, apart from the H=2 base case.

## Exact active trajectory and payment

Identify active left L_{2a} with \(\ell_a\), and active right R_{2b}
(lower case) or R_{2b+1} (upper case) with \(r_b\). The eligibility condition
is a<=b. Active diagonal 2d or 2d+1 is exactly

\[
 \{(\ell_a,r_{a+d}):0\le a<M-d\}.
\]

By the parity-order lemma these smaller triangular diagonals are processed
in ascending order d=0,1,...,M-1, even though the full order is median-first.
Its input values are

\[
 \ell_a=3M-2a-1,\qquad r_b=3M-2b-2.
\]

Immediately before active pass d, for each a<M-d the endpoint values are

\[
 \ell_a=3M-2a-d-1,\qquad
 r_{a+d}=3M-2a-d-2.                               \tag{5}
\]

For d=0 this is the input. For d>0, left \(\ell_a\) took the second
value at pass d-1, and right \(r_{a+d}\) took the previous left value
of \(\ell_{a+1}\); substituting gives (5). Each pair is inverted by
exactly one rank and therefore swaps. The matching endpoints are distinct,
so pass-order within a diagonal is immaterial.

Every eligible active comparator consequently succeeds, giving

\[
 \sum_{d=0}^{M-1}(M-d)=M(M+1)/2.
\]

This proves (2) as actual moves. At the end,

\[
 \ell_a=2M-a-1,\qquad r_b=3M-b-1,
\]

so the active cross region is entirely sorted even though its initial
internal half orders remain descending. The invariant that completed
diagonals stay sorted is fully respected by the lower-bound trajectory.

## Scope of the obstruction

The result excludes these two standard depth-first median preorders and
any direct O(H log H) recurrence asserted for them from middle-diagonal
order constraints alone. It does not show that every gap order has
quadratic worst cost. In particular it leaves the min-over-orders
worst-cost problem open; a different recursive traversal could avoid the
monotone parity-filtered order used here.

The macroband's semigroup image is unchanged by its order because sums of
two gaps are at least N. That image statement contains no information
that prevents this trajectory. The counterexample directly distinguishes
the fixed image from the actual transformation and successful-move cost.

## Verification

`verify_agent_macroband_median_parity_lower_61.py` constructs both median
orders and explicit inputs, verifies their filtered parity orders, executes
every comparator, asserts that all hidden comparisons stay ordered, checks
the exact active endpoint values (5), and verifies every completed diagonal
remains sorted after each subsequent pass. It also asserts the final values
and exact move count. All 16 cases H=2,4,...,256 under both conventions passed:
22,100 successful active swaps, 65,790 hidden no-op comparators, and 87,890
checks of persistent completed-diagonal order. The infinite-family statement
is proved by (3)--(5), not inferred from these finite audits.
