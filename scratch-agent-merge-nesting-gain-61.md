# Expected token nesting closes the four-token shared-height gap

Independent follow-up to §§126--127. No shared-main-text edits. This note gives an exact rational certificate for a strict continuous-relaxation gain, not merely an exact integer formulation.

## 1. The actual reachable state and the finite LP

Use the §126 state obtained by completing gap 3 on a sorted four-token input:
\[
 \pi=(0,1,2,3),\qquad P=\{0\to3\}.
\]
Next gap is $h=q=2$, with physical chains $C=(0,2)$ and $E=(1,3)$. Write $S,U$ for their shared swap-choice marginals and $R=S+U$ for next-pass reward.

For each threshold $t=1,2,3$, the complete two-chain factor law has entries $(s,u,k,l)$ with $s,u\in\{0,1\}$ and $k,l\in\{0,1,2\}$. The local increasing token lists are $(0,2)$ or $(2,0)$ in C and $(1,3)$ or $(3,1)$ in E. Token low sets take their respective first k and l tokens. Total-moment equality forces $k+l=t$ pointwise. Forbid low token 3 when token 0 is high, and forbid postphysical low at position 3 with high at position 0. These give exactly the 19 feasible §126 atomic entries.

Each threshold law has total one. Its s- and u-marginals are the same S,U across thresholds. Let
\[
 m_v^t:=\Pr(v\text{ is a low token at threshold }t),\qquad
 H_t:=\mathbb E\,|\text{postphysical low set}\mathbin\triangle[0,t)|.
\]
The new constraints are only expected membership nesting
\[
 m_v^t\le m_v^{t+1}\quad(v=0,1,2,3;\ t=1,2).
 \tag{N1}
\]
They do not require a common global law on nested threshold sets.

Since q-chain capacities are 2, each unary height law on 0,1,2 is uniquely determined by its first and second moments. Thus the §125 moment-terminal objective is exactly $R+2\sum_tH_t$ for this finite LP; no moment upper is silently replaced by a stronger exact physical objective.

The two-list flow formulation has the same finite projection here: each 1-by-1 merge grid has two paths, corresponding to the swap bit. A cut can lie at its source, its sink, or one of the two middle vertices. The middle-vertex cut masses are bounded by the corresponding path marginals; source/sink cuts carry no token-order distinction. Any such cut law can be extended by conditional path labels to the atomic entries, with shared path marginals. Conversely the atomic entries induce valid marked flows. Thus the result applies also to the continuous marked merge-flow relaxation in this case.

## 2. Integer-coefficient certificate

The following inequalities hold on every feasible atomic entry, hence after taking expectations under the corresponding threshold factor law:
\[
 \begin{aligned}
 H_1+U&\le1+m_1^1,\\
 H_2&\le1-m_1^2+m_2^2,\\
 H_3+S+m_2^3&\le2.
 \end{aligned}
 \tag{N2}
\]
They are direct finite cut checks. At threshold 1, a nonzero physical Hamming distance is 2 and requires low set {1}, forcing u=0 and membership of token 1. At threshold 2, the only nonzero-Hamming admissible cut is C-full/E-empty, with low set {0,2}, Hamming 2, token-1 membership zero and token-2 membership one. At threshold 3, nonzero Hamming requires C-one/E-full and low set {0,1,3}; it forces s=0 and token-2 membership zero. The remaining zero-Hamming states satisfy the displayed inequalities as well.

Add (N2), and use only two of the eight expected nesting constraints:
\[
 \boxed{
 R+\sum_{t=1}^3H_t
 \le4+(m_1^1-m_1^2)+(m_2^2-m_2^3)
 \le4.
 }
 \tag{N3}
\]
Together with $R\ge0$ this implies $\sum_tH_t\le4$. Therefore
\[
 R+2\sum_tH_t\le8-R\le8.
 \tag{N4}
\]
This is an explicit exact rational dual certificate with integer coefficients; the LP optimizer is unnecessary for the upper proof. It rules out **all fractional mixtures** retaining the old value 12.

The bound 8 is attained with shared no-swap orders and deterministic nested low sets
\[
 \{1\}\subset\{0,1\}\subset\{0,1,3\}.
\]
These correspond to the actual compatible initial ranks $(1,0,3,2)$, reward zero, and post-footrule 4. Thus the strengthened continuous relaxation has exact value 8, agreeing with the true joint objective for this state.

## 3. A whole family of exact weighted tradeoffs

The same certificate proves more than one objective value. For every $\alpha,\beta\ge0$,
\[
 \boxed{
 \max[\alpha R+\beta\sum_tH_t]
 =\max\{4\beta,\;2\alpha+2\beta\}.
 }
 \tag{N5}
\]
If $\alpha\le\beta$, use (N3) and $R\ge0$ to obtain $4\beta$. If $\alpha\ge\beta$, also use $R\le2$ to obtain $4\beta+2(\alpha-\beta)=2\alpha+2\beta$. Both endpoints are realized by compatible actual assignments: $(1,0,3,2)$ gives $(R,\mathcal F)=(0,4)$, while $(1,3,0,2)$ gives $(R,\mathcal F)=(2,2)$. Hence (N5) is exact simultaneously for the nested fractional relaxation and the true assignment problem.

Without expected nesting, the same state's shared relaxation has the exact tradeoff
\[
 \max[\alpha R+\beta\sum_tH_t]
 =\max\{6\beta,\;2\alpha+2\beta\}.
 \tag{N6}
\]
Indeed §126 gives $\sum_tH_t\le6-2R$, and $0\le R\le2$. The two endpoints are respectively the known nonnested deterministic ideal family at R=0 and the true R=2 assignment. Thus expected nesting removes the false terminal endpoint $(0,6)$ and replaces it by $(0,4)$.

For the relevant $(\alpha,\beta)=(1,2)$, these are 12 versus 8. For reward-dominated coefficients $\alpha\ge2\beta$, both optima agree; nesting does not automatically improve every objective. This parameter family is a precise convex tradeoff statement, not an asymptotic schedule family.

## 4. Scope and remaining obstacle

Only the first moments of token memberships need to be nested here; no joint law across different thresholds is imposed. The success is special to the two-token chains and the one-arc history, where the unary height distributions are determined by the available moments. For longer chains, first and second moments do not determine the full unary height law, and the §125 objective may exceed the physical cut-Hamming expectation even after expected token nesting. Likewise shared base edge marginals need not encode a common whole-path law in larger merge grids.

Thus this theorem supplies a genuine rational strict gain in the continuous transition interface and an exact family of weighted objectives. It does not establish that expected nesting closes every finite or long-chain gap, that the relaxation is exact for general histories, or that a multiscale near-linear certificate follows.

## 5. Independent verification

SciPy 1.17.0 HiGHS LP runs reproduce the §126 value 12 and the expected-nesting value 8. Separate formulation using only the four cut vertices in each 1-by-1 merge grid gives the same value 8. An exact integer check verifies all three (N2) inequalities on all 19 admissible atomic entries; the two primal witnesses are actual compatible assignments. Floating-point solver values are diagnostics; (N2)--(N6) constitute the rational proof.

## 6. Why the four-token proof does not extend by the same identification

There is a fully actual-mixture counterexample to identifying the unary SDP objective with the factor cut-Hamming expectation once q-chain capacities reach 3. This does not by itself prove a gap between the two global optima, but pinpoints the missing constraint.

At D=6, run gap 4 on sorted input. Its actual history is $P=\{0\to4,1\to5\}$. Next gap is $h=q=2$. Consider half a mixture of the compatible global token orders
\[
 (1,3,5,0,2,4),\qquad(0,1,2,3,4,5).
\]
Both reproduce the no-swap gap-4 trace and have the same no-swap local merge paths on C=(0,2,4), E=(1,3,5). All expected token nesting constraints are satisfied because the threshold laws arise from a common distribution on true global orders.

At threshold t=3, their postheight vectors are respectively $(0,3)$ and $(2,1)$. Thus
\[
 \mu=(1,2),\qquad H=\begin{pmatrix}2&1\\1&5\end{pmatrix},
 \qquad\mathbf1^TH\mathbf1=9.
\]
The corresponding full moment matrix is PSD as an actual mixture. The physical initial-segment heights are $a=(2,1)$. The true height marginal laws give expected total Hamming 2. But the SDP permits the alternative unary laws on heights 0,1,2,3
\[
 p_C=(1/3,1/2,0,1/6),\qquad
 p_E=(1/6,0,1/2,1/3).
\]
They have exactly the same means and diagonal second moments, while
\[
 \mathbb E_{p_C}|j-2|=4/3,
 \qquad\mathbb E_{p_E}|j-1|=4/3.
\]
Hence the unary objective at this one threshold is $8/3$, greater than the true factor cut-Hamming expectation 2. All base path flows, cut factors, nesting, and derived moments can remain unchanged; only the unconstrained higher unary moments differ. No useful nontrivial cross-residue height edge follows from S+=<4,2> at q=2, so this example satisfies the stated valid arithmetic constraints too.

This is a precise caution for extending (N3): when capacities are at least 3, deriving first and second moments from marked cuts is not enough to identify the unary objective with physical cut occupancy, even when the marked cuts already come from common, fully nested, true assignment distributions. A sharper formulation could link full height histograms to the cut factors where tractable, or use additional valid localizing moments. No asymptotic impossibility of such strengthening is asserted.
