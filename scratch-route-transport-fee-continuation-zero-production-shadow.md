# One genuine periodic shadow for an entire zero-production actual word

2026-10-17. Unregistered analytic continuation. This strengthens the exact
zero-production interpretation by realizing the whole actual word on ONE
ordinary integer q-periodic affine bijection. It does not assert a
quantitative near-zero stability estimate.

Let X_0 be a genuine rank-separated n-periodic affine bijection,
X(i+n)=X(i)+n, holding q-order. Follow one fixed finite word of complete
matching passes, with genuine retained 2g,3g parents at every step.
Suppose its reverse q-spacing entropy drop is zero at every pass.
The already proved strict-equality characterization of the exact spacing
transport says that each actual source-to-destination permutation sigma_t
satisfies

    sigma_t(i+q)=sigma_t(i)+q.                              (ZS1)

A zero total drop is equivalent, because every actual drop is nonnegative.

## A single translation average at entry

Put K=n/gcd(n,q), so Kq is a multiple of n. Define

    Z_0(i)=(1/K) sum_(k=0..K-1) [X_0(i+kq)-kq].            (ZS2)

Telescoping the translated sum gives Z_0(i+q)=Z_0(i)+q. Every held strict
linear gap inequality of X_0 is inherited: its translated differences
are positive integers, so their average is at least1. Z_0 is a real
q-periodic affine array; it need not initially be an integer bijection.

Apply the SAME averaging formula at every actual checkpoint X_t and
call its output A_t. Since sigma_t commutes with q-translation,

    A_t = sigma_t acting on A_(t-1).                       (ZS3)

Here a key permutation acts by putting each source value at its genuine
destination. Sigma_t is an isolated matching of g_t-pairs. Its actual
inversion mask is q-periodic by ZS1. Every averaged source comparison
in a swapped pair is consequently still inverted, by a margin>=1;
every comparison in an unswapped pair is ordered, again by a margin>=1.
Thus the actual complete matching pass on A_(t-1) has EXACTLY the same
swap mask and produces A_t. In particular A_t is the real trajectory
from the ONE entry Z_0, not a freshly chosen average source after each
checkpoint.

This proves same-word real shadow realization including every held
matching-parent order, source position, destination position, and
successful-left indicator.

## Convert that real shadow into an ordinary integer affine bijection

Choose a generic q-periodic perturbation epsilon_i, |epsilon_i|<1/4, of
the initial values Z_0(i), making the q initial representative values
pairwise distinct modulo q. Such a perturbation exists because only
finitely many affine equalities must be avoided. Every compared pair at
every checkpoint had margin>=1. Along the prescribed matching maps the
perturbations remain bounded by1/4 and q-periodic, so all comparison
signs and genuine matching-parent inequalities remain unchanged for the
ENTIRE finite word.

The perturbed source has q distinct real keys per value period q.
Rank-standardize its infinite key set once, preserving its total order.
Since translation by q passes exactly q keys in this periodic set, the
resulting rank function satisfies R(v+q)=R(v)+q. The standardized source
is therefore a genuine integer affine bijection Y_0 with

    Y_0(i+q)=Y_0(i)+q.

The initial rank-origin shift may be chosen arbitrarily; it does not
affect any actual gap comparison or fee. Global increasing rank
standardization preserves all pass decisions, so Y_0 has the same
matching swap masks at EVERY checkpoint of the original word.

If W_n is the original actual successful-move action per n-period and
W_q is the standardized shadow action per q-period, then

    W_n/n=W_q/q.                                          (ZS4)

The masks have both periods n and q, hence their action densities agree
even when q does not divide n. ZS4 holds for every prefix and suffix of
the same shadow trajectory, not merely at the final checkpoint.

## Scope for ordinary finite inputs and for near-zero research

The statement is useful for general affine histories and their periodic
bulk limits. On an ordinary finite array, a nontrivial matching pass with
g>=q cannot have an exactly q-periodic left-move mask: repeating any
charged residue into the first q physical sites would require a genuine
key to move to a negative site. Thus exact-zero production already
forces inertia in that finite setting. Long finite restrictions can have
small boundary production and a positive periodic bulk fee, so exact
rigidity alone supplies no uniform quantitative bound.

A near-zero extension MUST retain an explicit accumulated error. It is
invalid to infer unchanged comparison signs from a small entropy drop,
or to resample a different periodic source at each pass. The positive
result here is that the exact recession class has ONE realizable ordinary
periodic trajectory, with the true ordinary action and inherited orders.
The next problem is a quantitative same-word rounding or entropy-risk
bound around this class, including its terminal periodic residual.

Exact calibration in zero-shadow-check.py uses the NON-q-periodic ordinary
source(3,0,2,1,6,4,7,5), q4, wholeword(3,2,3). Its real entry average
is(5/2,0,5/2,1), and one perturbed rank-standardized genuine shadow is
(2,0,3,1). Original period8 fees are(2,0,0); shadow period4 fees are(1,0,0).
Exact integer spacing products certify zero reverse-entropy production at
every pass; Fraction arithmetic checks all checkpoint averaging identities.
