# Independent audit of the structured height-moment terminal

Read against scratch-agent-height-moment-sdp-61.md and main §§122--123. No shared-main-text edits.

## Verdict

The height-moment SDP is a valid polynomial-size terminal relaxation. The zero-total-variance argument, unary objective embedding, and Poincare envelope require no global joint distribution of integer heights. The application to the §116 expander family is sound. This does not yield a transition payment for actual prefix moves.

## Detailed algebraic audit

Write the moment matrix as
\[
 M=\begin{pmatrix}1&\mu^T\\\mu&H\end{pmatrix}\succeq0,
 \qquad \mathbf1^T\mu=t,\qquad\mathbf1^TH\mathbf1=t^2.
\]
Define $c=t/q$ and use the linear transformation $V$ whose $r$-th column is $e_r-ce_0$. Then
\[
 C=V^TMV=H-c(\mu\mathbf1^T+\mathbf1\mu^T)+c^2\mathbf1\mathbf1^T\succeq0.
\]
The exact total-moment equality gives $\mathbf1^TC\mathbf1=0$. Since $C$ is PSD, $C\mathbf1=0$ follows, with no probabilistic interpretation required. Equivalently the original total-variance vector $(-t,\mathbf1)$ is in the kernel of $M$, so $H\mathbf1=t\mu$; this also checks that the off-diagonal covariance constraints are genuinely restrictive.

The unary identities $M_{0r}=\sum_j jp_{r,j}$ and $M_{rr}=\sum_jj^2p_{r,j}$, together with $\sum_jp_{r,j}=1$, give
\[
 \operatorname{tr}C=\sum_{r,j}p_{r,j}(j-c)^2.
\]
For an edge difference $d=e_r-e_s$, $\mathbf1^Td=0$, hence $d^TCd=d^THd$. Consequently the edge second-moment budget stated in the SDP is exactly the budget used in $\operatorname{tr}(LC)$. If $L\succeq\gamma\Pi$ with $\Pi=I-\mathbf1\mathbf1^T/q$, PSD trace positivity gives
\[
 \operatorname{tr}(LC)\ge\gamma\operatorname{tr}(\Pi C)=\gamma\operatorname{tr}C.
\]
This matrix inequality is legitimate even when there is no distribution with all proposed moments: positivity of the trace of a product of two PSD matrices is enough.

For each unary law, elementary Cauchy gives $\sum_jp_{r,j}|j-c|\le[\sum_jp_{r,j}(j-c)^2]^{1/2}$. A second Cauchy across residues gives
\[
 T_t\le\sum_r|a_{t,r}-c|+\sqrt{q\operatorname{tr}C}
 \le q+\sqrt{qB_t/\gamma}.
\]
Every step uses only unary probabilities and the PSD matrix. There is no assumed simultaneous realization of the residue heights, nor any assumed coupling of different rank thresholds.

## Integral embedding and cardinality checks

At a completed actual checkpoint, a compatible rank threshold is a cardinality-$t$ ideal of $P$. If $P$ forces increasing current token order on each modulo-$q$ chain, the ideal occupies an integer initial segment on each chain. Its lengths sum to $t$ and its threshold Hamming distance from physical $[0,t)$ is exactly $\sum_r|\ell_r-a_{t,r}|$. The point-mass unary embedding and matrix $(1,\ell)(1,\ell)^T$ satisfy all moment constraints.

Thus independent per-threshold maxima provide an upper on any one compatible permutation's footrule when summed. Incompatible threshold maximizers can make the bound looser; they cannot invalidate it. The physical initial-segment heights are indeed floor/ceil $t/q$, also near either array end, and lie in each chain's physical capacity. No free-cardinality relaxation is used.

For $q=1$, the two total-moment equations force unary height variance zero at its integer mean $t$, hence $U_t=0$. This is a useful direct check: the complete physical-chain ideal is unique, and the SDP no longer has the constant fractional-mixture defect of the ordinary first-moment ideal LP.

## Spectral and finite-boundary checks

For $g<q$ and its complementary gap $q-g$, with $r'=(r+g)\bmod q$ and $\delta=\lfloor(r+g)/q\rfloor$, actual ideal heights satisfy
\[
 \ell_{r'}\le\ell_r+\delta,
 \qquad \ell_r\le\ell_{r'}+1-\delta.
\]
These implications remain valid when a residue chain ends before its putative successor: the ideal is a finite initial segment, and the missing-successor case is already covered by the height count. Therefore $|\ell_{r'}-\ell_r|\le1$ is a valid constraint, rather than a spectral assumption inserted for arbitrary formal residue pairs.

For the shift Laplacian normalized by $1/d$, each Fourier eigenvalue is $4d^{-1}\sum_a\sin^2(\pi kg_a/q)$. The §84 lower bound $1/8$ on the sine-square average gives $\gamma=1/2$. Summing $dq$ normalized edge budgets gives $B_t=q$, hence $U_t\le(1+\sqrt2)q$. For §116, $q=3m\le D$ for sufficiently large construction parameters, as required by the stated polynomial-size formulation.

The source note correctly separates this terminal certificate from a decreasing per-swap potential. A cheap prefix or correlated cost-plus-terminal transition inequality is still missing; neither polynomial SDP formulation size nor the analytic envelope proves that needed complexity theorem.

## Audit of main §122

The three-band family has exact formulas
\[
 M=3m(m+1)/2,\qquad
 \mathcal F=2m(m+1)+\lfloor m^2/2\rfloor,\qquad
 M-\mathcal F/2=\lfloor(m+1)^2/4\rfloor.
\]
The overlap birth law $\Delta\mathsf{St}=1+2N-L$ and the complete gap-3 example $(7,14,0)\to(6,8,2)$ are correct. Two precise scope qualifications should be retained:

- The actual legal schedule $(3,1)$ requires $m\ge2$, since $D=3m$ and legal gaps are below $D$. At $m=1$ the algebra and final gap-1 calculation remain correct, but the gap-3 prefix is not a legal pass.
- The inference $\liminf\alpha_D\ge3/5$ is along the subsequence $D=3m$. Without an assumption connecting coefficients at other sizes, it is not a statement about the liminf over every positive integer $D$.

These are scope details; they do not affect the asymptotic actual-prefix obstruction or any SDP reasoning above.
