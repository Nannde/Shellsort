# Rank clipping and the quadratic charge: exact identities and boundary obstructions

Agent 61 analysis, 2026-10-11. This investigates the distinct-rank lift of the binary retained-gap charge theorem. It proves elementary identities and two finite fine-retained obstructions to proposed intermediate steps. It does not establish or refute a Carleson theorem using a richer actual history state. The frozen contraction note and registered files are untouched.

## 1. The clipped charge theorem holds on every rank interval

For a rank interval J=[l,u], define f_J(t)=min(max(t-l,0),u-l). This is monotone, so clipping commutes with complete gap sorting and preserves p/h sortedness. The established numerical theorem gives

\[
S_q(f_Jx)\le(2+6\delta/A)T(f_Jx,f_JS_qx)
+(3d/A)[S_d(f_Jx)-S_d(f_JS_qx)].
\]

Here A=3q-h, delta=p-q, and the fine condition gives coefficient at most 5. All terms include endpoint keys outside J, clipped to one of the two constants.

If l<m<u, the clipping functions satisfy the exact pointwise identity f_[l,u]=f_[l,m]+f_[m,u]. For any pair of keys a>b, both child differences have the same nonnegative sign. Consequently every one of the following quantities is additive under a partition of J into its two children:

\[
S_g^J(x),\quad T_J(x,S_qx),\quad
\Delta S_d^J=S_d^J(x)-S_d^J(S_qx).
\]

Thus the parent-minus-children operation gives zero on the entire clipped theorem. It cannot produce the nonzero LCA inversion count. An inversion with ranks a>b contributes the overlap length of [b,a] with J, rather than an indicator that both endpoints lie in J or straddle its split.

More generally any fixed signed linear combination of clipped span potentials assigns a pair the kernel F(a)-F(b), for some one-variable F. The indicator of a proper node's cross-child pairs cannot have this form: choose b,a in its left/right children and an external rank e below the node. The desired values w(a,b)=1 and w(a,e)=w(b,e)=0 contradict F(a)-F(b)=[F(a)-F(e)]-[F(b)-F(e)]. If the only exterior ranks lie above the node, the analogous identity using w(e,a) and w(e,b) gives the same contradiction. Endpoint removal therefore needs a two-endpoint or nonlinear state; it cannot be achieved by scalar clipped inequalities alone.

## 2. Removing the external quadratic charge loses the sorted-gap inequality

Use the low-prefix count Z_r(theta)=#positions in residue r whose rank is <=theta, so c_r(theta)=-Z_r(theta). For theta inside J, write

\[
c_r(\theta)=C_r-n_r(\theta),\qquad
C_r=-\#\{i\equiv r:x_i<l\},\qquad
n_r(\theta)=\#\{i\equiv r:l\le x_i\le\theta\}.
\]

The square expands as

\[
c_r(\theta)^2=C_r^2-2C_r n_r(\theta)+n_r(\theta)^2.
\]

Clipping retains the external baseline C and its mixed product. These terms change when exterior keys move between residues. Removing C by polarization requires those mixed products and their actual time changes.

The original retained-gap inequality applies to the monotone binary threshold of the entire key order. An indicator of membership in a middle rank interval is nonmonotone. It does not inherit the one-sided charge inequality. A finite witness uses d=4,p=9,h=7,q=5,N=40 and

```
[5,0,1,4,2,8,7,10,6,11,12,3,18,21,13,9,16,15,14,20,
 29,27,23,24,17,19,22,31,37,34,28,25,26,30,33,39,35,38,36,32]
```

This is strictly p- and h-sorted, and A=3q-h=8=2(p-q). For the local interval J=[6,24), let c^J_r=-#keys in J at positions r mod d. Then

\[
c^J=(-4,-5,-6,-3).
\]

For the retained gap h=7, source residue r=3 goes to r'=2 with kappa=(3+7-2)/4=2, but

\[
c^J_3-c^J_2=3>2.
\]

The full-prefix charges satisfy the retained-gap inequality; the endpoint-subtracted local charges do not. Thus substituting local counts into the same transport gradient proof is invalid, even in the exact fine retained class.

## 3. Signed Haar differences lose universal monotonicity

Although both child clipped defects contract, their signed difference need not contract. In the root birth family take d=4,M=16, p=17,h=15,q=13,N=22 and perform the distinct lift and ranking. The only q inversion swaps ranks N-3=19 and N-5=17 at positions 0,q. The weighted defect drop is 9.

Split the whole rank interval [0,22] at 11. All affected thresholds are in the upper child. Therefore

\[
\Delta S_d^{[0,11]}=0,\qquad
\Delta S_d^{[11,22]}=9,
\]

and the signed rank-Haar difference H=S_d^[0,11]-S_d^[11,22] has Delta H=-9: it increases. The input is strictly p/h-sorted and satisfies A=26>=2delta=8. The same observation holds at arbitrarily fitting scales of the root family; all moved ranks remain in the upper half, and the signed increase is 2m+3.

This does not rule out a signed inequality with separately paid births. It rules out inheriting universal monotonicity merely by taking Haar differences of monotone threshold coordinates.

## 4. An O(N log N) allocation square function exists, but its simple form is blind

Let n_(r,J) count keys in J at positions r modulo d. The nonnegative normalized allocation energy sum_J sum_r n_(r,J)^2/|J| is at most sum_J |J|, hence O(N log N) on a balanced rank tree. Its small capacity does not by itself give a cost drop.

For a balanced dyadic tree with N a power of two, the full unweighted Haar derivative energy has the exact identity

\[
\sum_{J\text{ internal}}\frac1{|J|}\sum_r
(n_{r,J_L}-n_{r,J_R})^2
=N-\frac1N\sum_r m_r^2,
\]

where m_r is the fixed physical residue capacity. This is Parseval on each rank-residue indicator, and is independent of the permutation. It is the elementary allocation version of the already registered section 73 tensor degeneracy, not a new general no-go theorem.

For example d=4,p=9,h=7,q=5,N=8, both identity and [6,1,2,3,4,0,5,7] are p/h-sorted, satisfy the fine margin, and have this energy 6. The first pays zero q shifts, the second pays one. A full derivative Haar square cannot distinguish their payment. Rank-scale Green weights, signed cross terms, physical order, and actual lineage remain outside this degeneracy.

## 5. What M4 can and cannot supply here

M4's single-swap rank-LCA identity cancels ranks external to the swapped pair's LCA and pays descendant births by ancestor deaths. Those deaths are orientation-sensitive and depend on the internal physical support. Neither the clipped theorem nor the allocation-square energy records that support/order.

A useful next state must keep at least the endpoint external charges C_r, their mixed local products, and an order-sensitive local reserve or transport flux. Any claimed temporal Carleson payment must control the signed changes of these quantities on the same actual trajectory. The identities above identify the required missing terms; they do not prove that those terms have a near-linear packing bound.
