# A bounded integrated spatial entropy with the fully sorted zero class

2026-10-17. New unregistered positive potential theorem. It does not yet
prove a fee inequality, paid compression, or a whole-Shellsort improvement.
All states, thresholds, and passes below belong to one actual ordinary input.

Let X be the rank-separated extension of an ordinary length-N permutation,
holding q and q+1. At rank threshold u let a_r(u) be the physical q-runner
lower-set counts, with the fixed extension a_{r+q}=a_r-1. Write

    z_{h,r}(u)=h+a_{r-h}(u)-a_r(u),       1<=h<q.

These are the h consecutive spatial chip masses. They are nonnegative
integers, each at most q+1, and sum_r z_{h,r}=h(q+1). Put phi(x)=x log x,
phi(0)=0, and define the EXACTLY centered integrated bank

    A_q(X) = (1/q^2) sum_{u=0}^{N-1} sum_{h=1}^{q-1}
               [ sum_r phi(z_{h,r}(u)/h)
                  -(h+1)log(1+1/h) ].                         (A1)

THEOREM. This is one nonnegative genuine-input potential, with

    0 <= A_q(X) <= (9/4)N.                                   (A2)

Every actual g-pass holding genuine q,q+1,2g,3g at entry decreases A_q.
Along a whole common legal matching word its losses therefore telescope
against a SINGLE initial O(N) bank. Moreover

    A_q(X)=0  iff the ordinary permutation X is fully sorted. (A3)

NONNEGATIVITY. For each h the integer occupancies z_{h,r} have total
h(q+1). Their convex-sum minimum has q-h coordinates equal to h and h
coordinates equal to h+1. After dividing masses by h, the minimum is
(h+1)log(1+1/h), exactly the subtracted term in (A1). This uses the actual
integer profiles; a continuous uniform minimum would give a weaker zero
class and a different centering.

CAPACITY. Since z_{h,r}<=q+1,

    sum_r phi(z_{h,r}/h) <= (q+1)log((q+1)/h).

For q>=2, monotonicity of log((q+1)/x) and log(1+x)<=x give

    sum_{h=1}^{q-1}log((q+1)/h)
       <= integral_0^{q-1}log((q+1)/x) dx <= q+1.

Dropping the nonnegative centering term in the upper estimate gives
A_q <= N(q+1)^2/q^2 <= 9N/4.

ACTUAL MONOTONICITY. Write g=tq+s. The genuine binary matching update is
b_r=a_r-u_r+u_{r+s}, with e_r=a_r-a_{r-s}-t-1_{r<s} and u_r=(e_r)_+.
For each fixed h the exact identity is

    e_r-e_{r-h}=z_{h,r-s}-z_{h,r}.

Choose alpha_{h,r} as the secant slope of x_+ between e_{r-h} and e_r,
with the same complementary endpoint convention as the nearest-chip
diffusion proof. The real held-2g inequalities at both endpoints imply
alpha_{h,r}+alpha_{h,r+s}<=1. Direct subtraction of the actual count update
then gives

    z'_{h,r}=(1-alpha_{h,r}-alpha_{h,r+s})z_{h,r}
               +alpha_{h,r}z_{h,r-s}
               +alpha_{h,r+s}z_{h,r+s}.                      (A4)

This is a symmetric nonnegative doubly stochastic matrix, with coinciding
cyclic indices combined. Convexity of phi proves contraction for every h
and every actual rank threshold simultaneously. Centering changes no loss.
The proof uses 3g to identify the binary update with the actual complete
insertion pass, as in the established matching model; it does not replace
ordinary insertion by a freely chosen binary matching.

ZERO CLASS. If (A1) is zero, every h=1 profile is a balanced mass-q+1
integer vector: one coordinate is 2 and every other coordinate is 1.
In the physical count gauge, z_{1,r}=1+a_{r-1}-a_r, with the cyclic twist
at r=0. Such a vector says the lower set is a single spatial half-line:
its runner counts have one drop by 1 and are otherwise equal. This holds
at every actual rank threshold. Hence all actual lower-rank sets are
ordinary spatial prefixes, which forces the entire permutation to be
increasing. Conversely, for an increasing permutation each z_1 profile
has one 2 and the others 1; its h-window sums have exactly h coordinates
h+1 and q-h coordinates h, so every bracket in (A1) is zero.

THE REJECTED SINGLE-PASS FEE BRIDGE. A uniform actual inequality

    W_g(X)^2/N <= C [A_q(X)-A_q(g-sort(X))],   g>=q,          (A5)

would pay any O(log^2 q)-pass smooth prefix by O(N log q) successful shifts
through Cauchy-Schwarz. This would be stronger than the original desired
O(N log^(3/2) q) fee and would have the paid bootstrap's all-N consequence.
(A5) is FALSE, as is any uniform finite-power or qualitative positive-density
single-pass coercivity. Here is the scale dilution that the potential theorem
alone does not prevent. Take the exact q0=32, g0=36 neutral affine entry in
scratch-route-entropy-fee-continuation-neutral-bridge.md. For integer k>=1 put

    Q=32k,   G=36k,
    X_k(ki+j)=k X_1(i)+j,   0<=j<k.

This is a genuine affine Q-periodic bijection. It holds Q,Q+1,2G,3G: Q and
the two long parents follow from scaling; at an internal block site Q+1
compares two consecutive within-block keys, while at a block endpoint it
uses the original strict q0+1 order. The actual G-pass swaps the same four
blocks per old period, hence W/Q=4/32=1/8 for EVERY k.

Its count vectors, after removing a common gauge constant, have uniformly
bounded height depending only on the fixed base state, not on k. Consequently
z_h=h+O(1) for every h. For h above twice this fixed height, convex Taylor
remainder bounds the centered window entropy by O(Q/h^2). The finitely many
smaller h have entropy O(Q). Thus the sum over h is O(Q), and the per-key
integrated bank is O(1/Q). Since its actual loss is at most its initial bank,
the loss tends to zero while the move density stays 1/8. Restricting to long
finite intervals and rank-compressing, with the same fixed-boundary argument
as the neutral bridge, gives genuine ordinary diagonal examples as well.

Independent literal matching and all-length bank evaluations give losses
.00171780,.000338571,.0000809742,.0000198984,.00000493632 for k=1,2,4,8,16.
These values are diagnostics; bounded-height dilution is the uniform reason.

The true fully sorted zero class and bounded capacity therefore do NOT give
a uniform amount of entropy payment for a positive move density. Subsequent
research must use a whole-word account or an observable retaining the scale
and rank-order information lost in this uniform spatial averaging. The
potential theorem (A1)--(A4) remains valid; no global fee or gain follows.

The companion transport-agent integrated script samples this ALL-length
bank on actual affine-periodic matching passes. That narrower input class
is not a proof for all ordinary inputs. In particular, no new registration,
frozen verifier, Lean source, or whole-Shellsort theorem is changed here.
