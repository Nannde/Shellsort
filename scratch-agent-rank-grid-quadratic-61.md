# Compact rank-grid supersolutions and a sharp quadratic obstruction

Independent continuation of main §135. No shared-main-text edits. Every potential here evolves along the **auxiliary rank-revelation grid**, not along actual swap time. The no-go concerns a specified functional class; it does not exclude state-dependent, piecewise, spectral-history-specific or higher-order certificates.

## 1. A general compact symbolic supersolution

Use the §135 legal global grid node eta=((iC,jC))C, with t=sumC(iC+jC). Let H(eta) be actual postphysical threshold Hamming. Suppose explicit numbers B_s>=0 certify H(eta)<=B_s for every legal node in cardinality layer s. Put B_D=0. Define
\[
 V(\eta)=\sum_C(a_C-i_C)(b_C-j_C)+2\sum_{s=t+1}^D B_s.
 \tag{Q1}
\]
Then V(sink)=0 and every legal edge selecting an A or B token satisfies
\[
 V(\eta)-V(\eta')\ge g(\eta,\eta')+2H(\eta').
 \tag{Q2}
\]
Indeed the local product drops by bC-jC on an A edge and aC-iC on a B edge. Those dominate the exact arc rewards (min(bC,iC)-jC)+ and (min(aC,jC+1)-iC)+. The layer term drops by 2B_(t+1), dominating 2H of the arrival node. Thus the Bellman inequalities are certified by a sum of local bilinear terms and one layer-budget tail.

If postpass arithmetic gives a valid q-height graph with budget E_s and spectral gap gamma>0, the §124 integral-node argument yields
\[
 B_s=\sum_{r<q}|a_{s,r}-s/q|+\sqrt{qE_s/\gamma}
 \le q+\sqrt{qE_s/\gamma}.
 \tag{Q3}
\]
This is valid on every legal rank-grid node: its selected P-ideal extends to a global compatible assignment, and sorting the next h-chains realizes exactly that node's postphysical low sets. All postpreserved q-chain and complementary-gap constraints consequently hold there. The spectral calculation is on actual integer heights and does not require a relaxation's fictitious global distribution.

Combining gives the genuine symbolic bound
\[
 \max_{\rho\in\operatorname{Lin}(P)}[M_h+2\mathcal F_{\rm post}]
 \le\sum_Ca_Cb_C+2\sum_{s=1}^{D-1}B_s.
 \tag{Q4}
\]
With uniform spectral E_s=O(q), gamma bounded below, this is O(D^2/h+Dq). It is a compact valid upper, but generally discards the desired correlation between local inversion reward and terminal heights. It does not bound the early prefix's actual cost or give a near-linear construction.

## 2. A genuine prefix exposing a quadratic limitation

Let D=2m, m>=2. Execute gap2 on globally sorted input, then take next gap1. The completed prefix history is precisely the two increasing lists
\[
 A=(0,2,\ldots,2m-2),\qquad B=(1,3,\ldots,2m-1).
\]
Every merge-grid node (i,j), 0<=i,j<=m, is a legal P-ideal. The auxiliary edge rewards are
\[
 g_A(i,j)=(i-j)_+,\qquad g_B(i,j)=(j+1-i)_+.
 \tag{Q5}
\]
Since the next pass is gap1, every poststate is globally sorted and H is zero at every rank-grid node. Thus this is already a legitimate instance of the full reward-plus-footrule problem, with the terminal term vanishing exactly. No abstract unreachable poset or fictitious exchange is introduced.

### Exact oracle value

For any merge, let x_i be the number of B tokens before A_i in its increasing rank order. Then 0<=x_0<=...<=x_(m-1)<=m. The inversion count of the original alternating physical chain is
\[
 M=\sum_{i=0}^{m-1}|x_i-i|.
 \tag{Q6}
\]
To see this, a lower B_j produces an inversion with A_i precisely when j>=i, contributing (x_i-i)+; a higher B_j produces an inversion precisely when j<i, contributing (i-x_i)+.

Every nondecreasing vector in [0,m]^m is a convex combination of step vectors having entries 0 up to some k and m thereafter. Convexity of (Q6) therefore bounds its maximum by a step-vector value. That value is
\[
 \frac{k(k-1)}2+\frac{(m-k)(m-k+1)}2,
\]
a convex quadratic in k, whose largest endpoint value is m(m+1)/2. The B-first merge attains it. Hence the true grid oracle and true final gap1 maximum are exactly
\[
 \boxed{M^*=m(m+1)/2.}
 \tag{Q7}
\]
This is the actual two-band family from §95; its final footrule is zero here because the terminal is measured after the next gap1 pass.

## 3. Arbitrary coordinate-separable functions lose an asymptotic factor two

Suppose U(i,j)=u(i)+v(j), U(m,m)=0, pays every legal auxiliary arc reward in (Q5). At legal nodes with j=0, A-edge inequalities force
\[
 u(i)-u(i+1)\ge i.
\]
At legal nodes with i=0, B-edge inequalities force
\[
 v(j)-v(j+1)\ge j+1.
\]
Summing separately gives
\[
 \boxed{U(0,0)\ge m^2.}
 \tag{Q8}
\]
The exact quadratic
\[
 U_{\rm sep}(i,j)=m^2-i(i-1)/2-j(j+1)/2
\]
attains this lower bound and pays every edge. Thus (Q8) holds not only for separable quadratics but for arbitrary fixed one-coordinate functions. It double-counts incompatible reward-rich corner regimes, and its ratio to (Q7) approaches 2.

## 4. A single general quadratic, even with cross terms, still has a sharp loss

Allow every total-degree-at-most-two polynomial
\[
 U(i,j)=A i^2+B j^2+Cij+Di+Ej+F,
 \qquad U(m,m)=0.
\]
No sign or convexity assumption is imposed. Let dA(i,j)=U(i,j)-U(i+1,j), and dB(i,j)=U(i,j)-U(i,j+1). Direct cancellation of coefficients gives the identity
\[
 U(0,0)-U(m,m)
 =\frac m2[d_A(0,m)+d_A(m-1,0)+d_B(0,m-1)+d_B(m,0)].
 \tag{Q9}
\]
All four edges are legal. Their respective required rewards are 0,m-1,m,0. Therefore
\[
 \boxed{U(0,0)\ge m^2-m/2.}
 \tag{Q10}
\]
This is sharp. For m>=2 take
\[
 \begin{aligned}
 U_*(i,j)={}&m^2-m/2
 -\frac{m-2}{2(m-1)}i^2-\frac12j^2+\frac1mij\\
 &-\frac{m}{2(m-1)}i-\frac12j.
 \end{aligned}
 \tag{Q11}
\]
It is zero at (m,m). Its edge drops are
\[
 d_A=1+\frac{m-2}{m-1}i-\frac jm,
 \qquad d_B=j+1-\frac im.
\]
On an A-edge, 0<=i<=m-1 and 0<=j<=m. Thus dA>=0 and
\[
 d_A-(i-j)=1-\frac{i}{m-1}+j(1-1/m)\ge0.
\]
On a B-edge, 0<=j<=m-1 and 0<=i<=m. Thus dB>=0 and dB-(j+1-i)=i(1-1/m)>=0. These prove all paying inequalities, not just the four corner constraints.

Consequently the **best single quadratic rank-grid supersolution** for this actual prefix has entry value m^2-m/2, whereas the exact oracle is m(m+1)/2. Cross terms improve the separable budget only by m/2; the asymptotic factor-two loss survives. Any candidate quadratic in a global rank variable t=i+j is also within this class after substitution.

## 5. Precise scope and spectral interpretation

The no-go is for a single fixed polynomial on all legal nodes of this one actual prefix, normalized at the sink, paying every auxiliary rank edge. It does not rule out a piecewise quadratic function, layer-dependent coefficients, a max/min of quadratic branches, higher-order terms, or a history where spectral constraints exclude the adversarial corner nodes. The example itself has no nontrivial residue spectral mixing, so it is not a no-go for expander-specific certificates.

A quadratic with nonnegative multipliers of constraints that vanish identically on this legal grid is still subject to (Q10). State-dependent multipliers or nonlinear legal-node constraints can move the candidate outside the single-quadratic class and are not excluded. The symbolic certificate (Q1)--(Q4) remains a valid spectral-budget interface; its local reward part is precisely where more refined common-order information could improve the factor-two overcount.

These results concern a finite rank-revelation DAG. They are not statements that U falls at every actual swap, and they do not yield or exclude O(D log D) whole-schedule complexity. Their value is an exact functional-class limitation and an explicit analytic supersolution that can be checked without enumerating local orders or solving an optimizer.

## 6. Exact diagnostics

An independent Fraction audit checks (Q9), (Q11), sink normalization and every edge inequality for m2 through64. A local grid DP independently confirms the exact oracle m(m+1)/2. Finite checks support the symbolic proofs and do not replace them. The required dual-catalog completeness fix is separately recorded in verify_agent_height_transport_dual_61.py: both exhaustive merge-position generation and an independent permutation-set comparison are enforced, with explicit duplicate rejection; all five finite rational dual files continue to pass.
