# A valid structured height-moment SDP terminal certificate

2026-10-10. This verifies the parent's proposed positive relaxation. Main
text is not edited. It captures the §116 spectral gain without enumerating
linear extensions. It does not bound the early prefix's actual cost.

## Variables and feasible embedding

At a completed state `(pi,P)`, suppose `P` forces the increasing token order
of every current physical residue chain modulo `q`, with `1<=q<=D`. This
holds when `q` belongs to the completed prefix semigroup. A low-rank ideal
of cardinality `t` then intersects each residue chain in an initial segment
of integer length `ell_r`, `0<=ell_r<=N_r`, where `N_r` is that chain's
physical length. Let `a_{t,r}` be the analogous residue-chain lengths of
the physical initial segment `[0,t)`. Both height vectors have total `t`.
The threshold Hamming distance is exactly

\[
 \sum_{r<q}|\ell_r-a_{t,r}|.
 \tag{S1}
\]

For each threshold `1<=t<D`, introduce a symmetric real matrix `M` indexed
by `0` and the `q` residues, and unary probabilities `p_{r,j}` for
`0<=j<=N_r`. Impose

\[
 \begin{gathered}
 M\succeq0,\quad M_{00}=1,\quad p_{r,j}\ge0,\quad
 \sum_jp_{r,j}=1,\\
 M_{0r}=\sum_jjp_{r,j}=:\mu_r,\qquad
 M_{rr}=\sum_jj^2p_{r,j},\\
 \sum_r\mu_r=t,\qquad\sum_{r,s}M_{rs}=t^2.
 \end{gathered}
 \tag{S2}
\]

In this notation the residue labels on `M` mean indices `1,...,q`, distinct
from its constant coordinate 0; no residue is accidentally merged with the
constant index.

For every valid ideal height constraint
`|ell_r'-ell_r|<=1`, impose

\[
 M_{r'r'}+M_{rr}-2M_{rr'}\le1.
 \tag{S3}
\]

Additional known one-sided mean constraints and other valid quadratic
inequalities can be added but are not needed for the bound below.
Maximize the linear objective

\[
 T_t:=\sum_{r,j}p_{r,j}|j-a_{t,r}|.
 \tag{S4}
\]

Every true ideal embeds: choose the point mass at `j=ell_r` and the rank-one
matrix `(1,ell)(1,ell)^T`. Thus the SDP maximum `U_t` rigorously upper bounds
the true maximum threshold Hamming distance over cardinality-`t` ideals.
Consequently,

\[
 F^*(\pi,P)\le\sum_{t=1}^{D-1}U_t,
 \qquad K(\pi,P)\le2\sum_{t=1}^{D-1}U_t.
 \tag{S5}
\]

The second uses the conservative general `Inv<=2 footrule` bound. Individual
threshold optima can still be incompatible; (S5) is an upper and does not
assert equality or a constant approximation for general histories.

## Why total second moment is essential

Let `H` be the residue block of `M`, `c=t/q`, and define

\[
 C=H-c(\mu\mathbf1^T+\mathbf1\mu^T)+c^2\mathbf1\mathbf1^T.
 \tag{S6}
\]

This matrix is PSD because it is the Gram transform of `M` under the vectors
`e_r-c e_0`. By (S2),

\[
 \mathbf1^TC\mathbf1=t^2-2ctq+c^2q^2=0.
\]

For a PSD matrix, zero quadratic form implies kernel membership, so
`C 1=0`. Thus there is no constant height fluctuation remaining. The empty/
full mixture that defeated the simple fractional order-ideal relaxation has
the correct mean total, but positive variance of its total height; it fails
`sum M_rs=t^2`.

Unary first and second moments yield

\[
 \operatorname{tr}C
 =\sum_{r,j}p_{r,j}(j-c)^2.
 \tag{S7}
\]

This step uses only SDP moments, not the existence of any global joint
distribution of integer heights.

## Spectral certificate

Suppose valid edges come from shifts `g_1,...,g_d` modulo `q`, and set

\[
 L=\frac1d\sum_{a=1}^d\sum_{r<q}
       (e_{r+g_a}-e_r)(e_{r+g_a}-e_r)^T.
 \tag{S8}
\]

Assume the explicit finite matrix inequality

\[
 L\succeq\gamma(I-\mathbf1\mathbf1^T/q),\qquad\gamma>0.
 \tag{S9}
\]

Summing (S3) gives `tr(LC)<=q`. Since `C` is PSD and kills the constant
vector, (S9) implies

\[
 \gamma\operatorname{tr}C\le\operatorname{tr}(LC)\le q.
 \tag{S10}
\]

For each unary law, `E|j-c|<=sqrt(E(j-c)^2)`; summing and applying Cauchy
gives

\[
 \begin{aligned}
 T_t&\le\sum_{r,j}p_{r,j}|j-c|+\sum_r|a_{t,r}-c|\\
 &\le\sqrt{q\operatorname{tr}C}+q
 \le q(1+\gamma^{-1/2}).
 \end{aligned}
 \tag{S11}
\]

The rounding inequality uses the actual physical initial-segment heights:
each `a_{t,r}` is either `floor(t/q)` or `ceil(t/q)`, so its distance from
`c` is less than one. This holds also for thresholds near either array end.
No free-cardinality ideal or invalid fractional height interpretation enters.

Equations (S9)--(S11) themselves are analytic upper certificates for the SDP;
one need not trust an SDP optimizer's floating-point bound. For a given
finite graph, an exact rational PSD certificate for (S9), or a proven
spectral theorem, suffices. The nonlinear proof uses PSD quadratic forms
and Cauchy; it does not require listing every local-order choice.

More generally, take any valid arithmetic height-difference edges `e={r,s}`
with nonnegative weights `w_e`, moment budgets
`M_rr+M_ss-2M_rs<=E_e`, and graph Laplacian
`L=sum_e w_e(e_r-e_s)(e_r-e_s)^T`. If (S9) holds, put
`B_t=sum_e w_e E_e`. Exactly the same proof gives the envelope

\[
 \boxed{U_t\le\sum_r|a_{t,r}-t/q|
                  +\sqrt{q B_t/\gamma}
              \le q+\sqrt{q B_t/\gamma}.}
 \tag{S11a}
\]

Budgets may depend on the threshold or on additional history constraints.
Every edge constraint and the Laplacian spectral inequality must be valid;
arbitrary formal residue differences cannot be inserted without a proof.
For the normalized shift graph, the weights are `1/d` per shift and residue,
so `B_t=q`, recovering (S11).

## Application to §116 and size

For §116 use `q=3m`, shifts `g=m+a`, and their complementary prefix gaps
`q-g=2m-a`. Ideal closure gives the finite-array inequalities

\[
 \ell_{r'}\le\ell_r+\delta,\qquad
 \ell_r\le\ell_{r'}+1-\delta,
 \quad r'=(r+g)\bmod q,\quad\delta=\lfloor(r+g)/q\rfloor,
\]

so all (S3) are valid. Fourier modes of (S8) have eigenvalues
`4 d^{-1} sum_a sin^2(pi k g_a/q)`. The §84 spectral assertion is at least
`1/8` for the average sine square, hence (S9) holds with `gamma=1/2`.
Therefore

\[
 U_t\le(1+\sqrt2)q,
 \quad F^*\le(1+\sqrt2)q(D-1),
 \quad K\le2(1+\sqrt2)q(D-1).
 \tag{S12}
\]

This captures exactly the logarithmic gain that rank-interval matching
misses in §116. The matching relaxation has Theta(D^2) value there; the
structured moment certificate gives O(Dm)=O(D^2/log D).

For each threshold, `sum_r(N_r+1)=D+q<=2D` unary variables, one `(q+1)`-order
PSD matrix, and polynomially many edge constraints suffice. Across all
thresholds the finite construction has polynomial size in `D`. This is a
claim about the formulation and mathematical upper certificate; numerical
SDP accuracy and bit complexity must be handled if one uses optimization
to generate unproved coefficients.

The SDP is a terminal upper, not a proven per-swap paying potential. Applying
(S5) at a checkpoint gives a bound on arbitrary future moves because the
exact `K` pays them, but no claim is made that this relaxed upper decreases
by one per swap. For a joint cost certificate one would need to preserve
the prefix's correlation with the terminal SDP value or prove a suitable
pass transition inequality. No cheap multiscale prefix, near-linear full
schedule, or optimal asymptotic complexity theorem follows from (S12).
