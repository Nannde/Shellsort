# Every retained anchor bounds the actual inverse mask's discrete boundary

2026-10-18. Unregistered positive all-size structural continuation. This
provides a common multi-anchor activation graph on the SAME output and
actual matching mask. It is not yet a common wholeword fee estimate.

Let X be one ordinary finite array of N distinct keys, genuinely R-sorted,
with 0<R<g. Assume its complete g-insertion pass is an isolated matching,
for example because 2g and 3g were genuinely held. Let Y be its actual
output and b_i be1 exactly for the successful inverted pair(i,i+g).
Extend b_i by0 outside 0<=i<N-g. Define h=g-R>0.

For every integer 0<=k<N-h one has the pointwise inequality

    |b_k-b_(k-R)| <= 1[Y_k>Y_(k+h)].                 (MB1)

Thus whenever the output predecessor pair at k is ordered, the two inverse
bits are EQUAL. This is a two-sided constraint, not just an implication
in one direction. It applies simultaneously to every genuinely retained
anchor R<g, with one common b and Y.

Proof of the only two possible violations when Y_k<Y_(k+h):

* If b_(k-R)=1,b_k=0, the actual preimage at k-R is Y_(k+h).
  At k it is at most Y_k: it is either centered, or shifted down from
  its g-predecessor, because the up-bit b_k is0. The old R inequality
  X_(k-R)<X_k is violated. The selected b_(k-R) certifies that k-R is
  a valid coordinate, so this remains valid at the finite boundary.
* If b_k=1,b_(k-R)=0, the preimage at k+g is Y_k. At k+h it is at
  least Y_(k+h): it is either centered or shifted up, since its down-bit
  is precisely b_(k-R)=0. The old R inequality X_(k+h)<X_(k+g) is
  violated. Selection of b_k certifies k+g<N. All coordinates exist.

Both use genuine g-order of Y to compare a shifted value with its center.
No independent numerical source, periodic padding, or selected threshold
enters the argument. Strict distinct keys eliminate equality cases.

## Run compression and exact finite boundary payment

On each residue class modulo R, view the finite string of actual bits
b_r,b_(r+R),... together with zero bits at both ends. A transition between
zero and one can occur only at a genuine output h-inversion k by MB1.
Every maximal selected run has TWO such transitions. Consequently

    2 * number_of_selected_R_runs <=
        D_h(Y):=#{k:0<=k<N-h, Y_k>Y_(k+h)}.          (MB2)

This is the exact-lag defect count, stronger than using every h-chain
inversion. Run lengths can be arbitrarily large: the R2,g3 family in
`scratch-route-actual-positive-inverse-bulk.md` has one selected run,
two defects, and (N-2)/2 genuine successful moves. MB2 compresses the
activation boundaries; it deliberately does not identify boundary count
with mass or successful-move fee.

For ALL retained anchors R<g, put edges between inverse sites i and i+R
whenever Y_(i+R)<Y_(i+g). Join an inverse site to a fixed zero exterior
vertex whenever its corresponding ordered link reaches the bit domain
boundary. MB1 says the entire selected mask is constant on every connected
component of this ONE graph, and every component meeting the zero exterior
is inert. Conflicts between components can further restrict selection;
the statement never drops the ordinary matching conflicts.

This can replace a directed implication-only view by common equality
components on every nondefective old-anchor edge. In particular, charging
all different anchors independently is unnecessary: their ordered links
are imposed together on the same activation set.

## The next positive quantitative obligation

The conductor/deadline theorem eventually removes all predecessor defects
for earlier gaps. MB1 then collapses the corresponding inverse-mask graph
to its zero exterior. To pay earlier mass, one must follow how later real
swaps change these equality edges or their physical key endpoints, and
bound the total mass of components unlocked across levels. Merely counting
the lost edges or run boundaries is insufficient by the bulk family.
The useful new object is component MASS with exact defect-supported
boundary, retaining all old anchors together; no common mass bound has
yet been proved.

## Quantitative mass payment by a genuinely common signed-anchor path

Let A be any finite set of genuinely retained anchors 0<R<g. If integers
n_R satisfy the exact arithmetic identity

    g=sum_(R in A) n_R R,

then the SAME actual output satisfies

    2 W_g(X) <= sum_(R in A) |n_R| D_(g-R)(Y).       (MB3)

Proof: extend the one actual binary mask by zero to Z and let tau_a be
translation by a. Matching disjointness says b_i*b_(i-g)=0 for all i, so

    ||b-tau_g b||_1=2 sum_i b_i=2 W_g(X).

Telescoping along any signed anchor path representing g, followed by the
triangle inequality and translation invariance of l1, gives

    ||b-tau_g b||_1 <= sum_R |n_R| ||b-tau_R b||_1.

Each norm on the right is bounded by its actual output defect count by
MB1. All sums are finite, including the zero exterior boundary. This
proves MB3. One may minimize the displayed arithmetic expression over
all signed representations, but each defect count is still measured on
the SAME Y; no per-anchor maximized source is inserted.

For example, when q,q+1 are genuinely held and g=tq+s>q+1,
0<=s<q, one legal representation is

    g=(t-s)q+s(q+1),

so

    2W_g(X) <= |t-s| D_(g-q)(Y)+s D_(g-q-1)(Y).     (MB4)

Alternative representations and extra retained anchors can be cheaper.
MB4 itself has coefficients as large as order q, so it is NOT a
sub-log-squared wholeword estimate. It supplies a valid quantitative
mass bridge where a one-anchor zero-defect lock had supplied only zero
rigidity, and it exposes exactly which common predecessor inventories
must now be paid. The long bulk family has only anchor2 below g3;
there is no signed representation of3 by2, so it does not violate MB3.

## A simultaneous spectral form, with the actual arithmetic constant

For any nonnegative c_R and any finite Lambda for which

    |1-exp(i g theta)|^2 <=
        Lambda sum_R c_R |1-exp(i R theta)|^2
    for EVERY real theta,                             (MB5)

Parseval on the SAME zero-extended actual mask gives

    2W_g(X) <= Lambda sum_R c_R D_(g-R)(Y).         (MB6)

Indeed a zero-one mask has squared l2 translation difference equal to
its l1 translation difference, and its g-translation difference has
squared norm2W by the actual matching conflict. MB1 bounds every anchor
gradient. MB5 is an arithmetic obligation on the retained anchor set;
it is not assumed to have a uniform constant. In particular q,q+1 alone
have weak resonances, and a conductor formula does not make them an
expander. MB3 and MB6 are alternative common-mask payments, not
independently purchasable budgets to be summed without justification.

Fresh direct checker `scratch-route-actual-positive-mask-boundary-check.py`
tested299214 literal ordinary pass histories, including443208 retained
anchor instances. It checked the pointwise finite inequality, the exact
two-boundary run count, and MB4 whenever q,q+1 were both actually held.
No earlier verifier or registration was imported or executed. These
finite checks validate implementation; MB1--6 are proved above for all N.
