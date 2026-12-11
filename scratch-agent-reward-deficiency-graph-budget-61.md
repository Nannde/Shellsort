# Reward deficiency supplies a shared graph-energy budget

2026-10-10. Independent proof and audit; no shared-main edits.

## Physical common fixed-image scope

Let \(D=2kh\), \(h\ge2,k\ge2\). Suppose a permutation \(x\) is simultaneously
sorted for gap \(kh\) and selected gaps \(kh+s\), \(s\in A\subseteq
\{1,\ldots,h-1\}\). Let \(G\) be a simple undirected connected graph on the
residues \(0,\ldots,h-1\), with maximum degree \(\Delta\). Each edge
\(\{c,c+s\bmod h\}\) used in \(G\) must have both offsets \(s,h-s\) in \(A\).
Set \(\gamma=\lambda_2(L_G)>0\), \(\rho=\gamma/\Delta\).

Let \(R\) be next-gap-\(h\) moves, \(F\) the resulting physical footrule,
and \(T=F/h\). Put
\[
                  R_0=3h\binom{k}{2},\qquad d=R_0-R.
\]
These constraints and conclusions are physical permutation statements;
they apply to every common fixed-image state, regardless of token labels
or earlier routing. A richer comparison history only restricts the set.
They do not bound the actual cost of producing that state.

## A threshold's partial lists pay for reward loss

The physical two-token lists are \((r,r+kh)\), \(0\le r<kh\).
At any low-rank threshold \(t\), list occupancy \(\eta_r\) is 0,1,2.
Within target residue \(c\), let \(p_c,f_c\) count partial and full lists;
the chain low count is \(n_c=2f_c+p_c\).

Every two lists of one target chain are naturally alternating physically
and have cross-inversion ceiling 3. Therefore \(R\le R_0\).
Two partial lists have both first ranks below both second ranks, so their
contribution is at most 2. Pairwise deficits are nonnegative and partition
the reward, yielding simultaneously at every actual threshold
\[
                         \sum_c\binom{p_c}{2}\le d.
                         \tag{G1}
\]

The same \(d\) is used at every cut; it is not summed repeatedly.
For every integer \(p\ge0\), \(p\le\binom p2+1\), hence
\[
                      \sum_c p_c^2\le3d+h.
                      \tag{G2}
\]

## Literal offset arcs give graph gradients

Gap \(kh+s\) sortedness implies that a full list \(r\ge s\) has a
nonempty predecessor list \(r-s\). In a fixed residue this map is injective,
and there is at most one missing predecessor at the physical boundary.
Thus, when \(c-d\equiv s\pmod h\),
\[
 f_c\le f_d+p_d+1,\qquad
 n_c-n_d\le p_c+p_d+2.
\]
The complementary offset gives the reverse inequality, so every edge has
\[
                       |n_c-n_d|\le p_c+p_d+2.
                       \tag{G3}
\]

For integers \(p,q\ge0\),
\((p+q+2)^2\le4(p^2+q^2+2)\); its difference is a positive
semidefinite quadratic minimized at \(p=q=1\). Consequently
\[
\begin{aligned}
 E_t:=\sum_{\{c,d\}\in E(G)}(n_c-n_d)^2
 &\le4\Delta\left(\sum_c p_c^2+h\right)\\
 &\le4\Delta(3d+2h).
\end{aligned}
\tag{G4}
\]

This is the shared reward/height budget, not an independent energy cap.

## Poincaré, integer physical-prefix heights, and coarea

After the \(h\)-pass the low set has chain heights \(n_c\), mean \(t/h\).
The ordinary prefix of length \(t=qh+r\) has heights \(a_c=q+1\) for
\(c<r\) and \(q\) otherwise. Poincaré and Cauchy give
\[
 \sum_c|n_c-t/h|
 \le\sqrt{hE_t/\gamma},\qquad
 \sum_c|a_c-t/h|=\frac{2r(h-r)}h\le h/2.
\]
Thus the actual postpass threshold Hamming satisfies
\[
 H_t\le h\left[\sqrt{\frac{12d/h+8}{\rho}}+\frac12\right].
\]
Summing the \(D-1\) nontrivial cuts gives the convenient slightly looser
bound
\[
 \boxed{T\le D\left[\sqrt{\frac{12d/h+8}{\rho}}+\frac12\right].}
 \tag{G5}
\]

## Mixtures and explicit relaxation cuts

For any probability distribution on actual common fixed-image inputs,
take expectation in (G4) at each threshold:
\[
 \mathbb E E_t\le4\Delta[3(R_0-\mathbb E R)+2h].
 \tag{G6}
\]
Expected Cauchy and Poincaré then imply
\[
 \mathbb E T\le D\left[
  \sqrt{\frac{12(R_0-\mathbb E R)/h+8}{\rho}}+\frac12\right].
 \tag{G7}
\]
Equation (G6) is a valid linear reward/energy constraint for models that
retain these observables. It can be added explicitly to a mixture, LP,
or SDP formulation. Weak factor marginals do not automatically satisfy it
unless it is imposed or their common realizability proves it. It is not
claimed uniformly stronger than older independent soft-height bounds.

## Exact baseline attainment and an extensive joint deficit

On the literal selected-gap fixed image, \(R_0\) is attained. Let
\(s_{\max}=\max A\) and \(C=2s_{\max}+1<2h\). Assign first token \(r\)
score \(-2r\), and second token \(r+kh\) score \(-2r+C\), ranking by score.
Own-list arcs increase by \(C\); offset-\(s\) arcs increase by \(C-2s>0\).
Within each \(h\)-chain, consecutive list scores differ by \(2h>C\), so
whole lists occur in descending physical order and attain all pair maxima.
For richer imposed history, \(R_0\) remains a ceiling and need not be attained.

A separate common fixed-image terminal witness assigns
\[
 x_{c+ah}=k(h-1-c)+a,\qquad
 x_{c+(a+k)h}=kh+k(h-1-c)+a
 \quad(0\le c<h,\ 0\le a<k).
\]
All first-list tokens are lower than all second-list tokens, so every
selected gap is sorted. Its next \(h\)-pass is a no-op and
\[
 F=2\sum_{a,c}|k(h-1)-(k+1)c-(h-1)a|.
\]
For each \(a\), the median-distance bound gives at least
\((k+1)\lfloor h^2/4\rfloor\) in the inner sum. Therefore
\[
 T_{\max}\ge\frac{2k(k+1)\lfloor h^2/4\rfloor}{h}
 \ge\frac49k^2h>\frac5{12}k^2h.
 \tag{G8}
\]

If \(k\ge32(1+2\sqrt{2/\rho})\) and
\(d<\rho k^2h/12288\), (G5) gives
\[
 T\le2kh[k/32+2\sqrt{2/\rho}+1/2]\le k^2h/8.
\]
For the literal common fixed-image class, where both witnesses belong,
\[
 \boxed{\max R+\alpha\max T-\max(R+\alpha T)
       \ge\min\{\rho/12288,\alpha/4\}\,k^2h}
 \tag{G9}
\]
for every \(\alpha\ge0\). The joint objective can still be large;
this is a genuine common-choice gain, not a whole-prefix near-linear bound.

## Independent literal-history audit

The accompanying verifier
\( \texttt{verify\_agent\_reward\_deficiency\_graph\_61.py} \)
passed 1,760 actual common fixed-image assignments and 137,280 literal
rank cuts on cycle and complete residue graphs, \(2\le h\le9\),
\(2\le k\le12\). It generated random extensions directly from all physical
gap arcs, and independently constructed both witnesses. It checked the
partial-pair loss, every edge gradient, shared energy, Poincaré/coarea,
exact reward attainment, and terminal median lower. A separate ternary
occupancy enumeration checked 65,399 small literal history ideals.
