# Short reachable histories: commutative counting audit and limits of tail weights

Independent follow-up to §§111,113,115, prepared in coordination with the cycle-dual agent. No shared-main-text edits. The counterfamily below uses a genuine completed Shellsort prefix, not merely an arbitrary static poset.

## 1. A logarithmic separation at a short completed prefix

For every sufficiently large odd prime (m), §84 supplies a spectral expander gap set (Q_m\subset(m,2m)) with
\[
 k:=|Q_m|\le2\lceil128\log m\rceil\le258\log m,
\]
and, for every (D>2m) and every permutation fixed by all its gaps,
\[
 \mathcal F(x)\le3(1+\sqrt2)m(D-1).
 \tag{S1}
\]
Only the spectral statement is needed; its additional no-short-modular-relations property is unnecessary here.

Take
\[
 R=\lfloor\log m/64\rfloor,\qquad D=2mR,\qquad S=\langle Q_m\rangle.
 \tag{S2}
\]
For (λ:=\log m\ge128), (R\geλ/128). Every representable positive integer below (D) has a representation using fewer than (2R) generators, because each generator exceeds (m). Counting *multiplicity vectors*, rather than ordered words, gives
\[
 |S\cap[0,D)|\le\binom{k+2R}{2R}
 \le\left[e\left(1+\frac{k}{2R}\right)\right]^{2R}
 \le(e\cdot16513)^{2R}
 <e^{22R}\le m^{11/32}<\sqrt m.
 \tag{S3}
\]
The stars-and-bars bound counts all vectors of nonnegative multiplicities with total at most (2R), so it safely overcounts collisions and includes zero. Its validity does not depend on uniqueness of representation.

Execute the (k=O(\log m)=O(\log D)) gaps in decreasing order on the globally sorted input. All passes are completed and make zero moves. Standard insertion records the generator edges (i\to i+h); their transitive closure is exactly the semigroup position poset (P_S), and the output token word remains identity. Thus §115 gives
\[
 \Psi(\mathrm{id},P_S)
 =W_D(S)
 \ge\binom D2-D\sqrt m
 =(1-o(1))\binom D2.
 \tag{S4}
\]
This is a genuinely reachable sorted-input history.

Let
\[
 K(\pi,P):=\max_{\rho\text{ a total extension of }P}
 \operatorname{Inv}_{\rho}(\pi).
\]
For (P=P_S), its extensions are exactly the rank assignments fixed by every gap in (Q_m). Conversely, each such assignment reproduces the no-swap trace of the sorted-input prefix. Thus (S1) applies to **every** compatible assignment, not only the original sorted assignment. The elementary §71 inequality at (h=1) gives
\[
 K(\mathrm{id},P_S)\le2\sup\mathcal F
 \le6(1+\sqrt2)m(D-1).
 \tag{S5}
\]
Meanwhile (S\cap[1,m]=\varnothing). Put reversed contiguous rank bands in disjoint physical blocks of length (m), in increasing order across blocks. This permutation is fixed by all gaps in (Q_m), since those gaps exceed (m), and gives
\[
 K(\mathrm{id},P_S)\ge\lfloor D/m\rfloor\binom m2
 =R m(m-1)=\Theta(Dm).
 \tag{S6}
\]
Hence
\[
 \boxed{\quad
 K=\Theta(Dm),\qquad
 \Psi=\Theta(D^2),\qquad
 \Psi/K=\Theta(R)=\Theta(\log D).
 \quad}
 \tag{S7}
\]
In particular, the proposed universal constant (Psi\le C K) fails even at sorted-input checkpoints of (O(\log D)) completed Shellsort passes. The trivial opposite inequality (K\le\Psi) remains valid.

The same family shows that replacing a final-(Psi) upper by a terminal certificate of (O(Dm)) can be asymptotically sharper by a logarithmic factor. This is not a whole-schedule improvement: the expander prefix's worst-case cost still has to be paid on the same input, and this witness has (m\asymp D/\log D), so its terminal budget remains quadratic divided by a logarithm.

## 2. The maximum compatible inversion is itself a true transport potential

For any reachable state ((\pi,P)), let (Q) be the history obtained after recording one actual comparison outcome and taking closure. Restricting compatible total orders gives (K(\pi,Q)\le K(\pi,P)). For an actual inversion swap of tokens (a,b), every extension of (Q) agrees that the earlier token is larger. Apply §111's ordinary inversion difference separately to each extension:
\[
 \operatorname{Inv}_{\rho}(\pi^{\rm swap})
 \le\operatorname{Inv}_{\rho}(\pi)-1
 \quad(\rho\in\operatorname{Lin}(Q)).
\]
Taking maxima yields
\[
 \boxed{K(\pi^{\rm swap},Q)\le K(\pi,P)-1.}
 \tag{S8}
\]
No-swap comparisons cannot increase (K). Therefore all future moves are at most (K), and appending the final gap 1 realizes the maximum (K) over assignments compatible with that checkpoint. This explains exactly why the (Psi/K) gap matters.

Equation (S8) is a size-independent monotonicity theorem, but computing (K) by enumerating extensions is **not** an asymptotic complexity advance. The useful new task is to dominate (K) by inexpensive structural certificates, such as (S1), and combine them with actual prefix costs.

## 3. What additive rank-tail weights cannot improve by themselves

§111 permits nonnegative interval-upset weights (w) and proves
\[
 \sum_e w(J_e)\le\Phi_w(x_0)-\Phi_w(x_T).
\]
Suppose a proposed **fixed** combination of these inventories aims to pay one unit for every possible swap simply by requiring (w(J_e)\ge1). If all adjacent rank pairs are allowed as future swap intervals, then
\[
 w([t,t+1])\ge1\quad(0\le t<D-1).
]
Interval monotonicity forces (w([b,a])\ge1) for every nontrivial interval. Consequently
\[
 \Phi_w(x)\ge\operatorname{Inv}(x)
]
for every assignment, and uniformly maximizing the entry inventory gives at least (K). The constant weight (w=1) already attains that value. Thus this fixed positive additive-tail scheme cannot improve on maximum compatible inversion merely by choosing more ancestor rectangles.

This statement is deliberately limited: it does not exclude state-dependent weights, charges using the full local difference rather than only the swapped interval's weight, signed combinations, physical-gap stopping rules, or certificates coupling different compatible orders. The logarithmic separation (S7) identifies precisely the coupling that pairwise inventory loses: almost every pair is individually unresolved, while only (O(Dm)) can be inverted simultaneously in any common total order.

A useful composable upper is any certified (U(\pi,P)\ge K(\pi,P)); one may use it as a terminal factor after a pass, even when (U) itself has not been proved to decrease at every swap. For this expander family, (U=6(1+\sqrt2)m(D-1)) follows from a finite spectral certificate and is strictly sharper than (Psi). A full near-linear result still requires a joint certificate for actual prefix moves plus this terminal bound, and has not been established here.
