# The lex-color counterfamily has linear first-q cost after the selected full older prefix

2026-10-11. Combine the frozen half-fold proof, the independent actual pre-half boundary-support proof, and the independent post-half good-edge proof. This is a source-specific full-older-prefix theorem for selected legal central gaps. It is not an all-input cost gate or a full-word complexity upper bound. No Lean verification.

Use d=8 and the frozen exact-mixer family g=2^m-5, R=m, M=2^n=5 modg with n>=m^2 and n<m^2+g, q=Kg-2 in its first central window, N=qR. Initialize the distinct lex-color input once. In all higher dyadic bands select the regular gaps from the grid g(8z+3), so they are g-multiples and have residue 1 mod8; keep all mandatory anchors exactly. All later choices can be filled by allowed gaps and the final tail, so this prefix belongs to a complete legal standard word.

The pre-half theorem proves that the actual state x' just before T=3M/2 differs from the source x at at most

\[
 A_0=2H\lceil N/g\rceil,\qquad H\le30R(J+1),\quad
 J\le\lceil\log_2R\rceil.
\]

The earlier selected windows contain gridpoints uniformly for sufficiently large m. Initial g-sortedness is retained by every complete sort, so all earlier and intervening g-multiple regular passes are actual no-ops, including the remaining positive gaps in the older band 2M after its interior T anchor.

Thus the chronological nontrivial operators between that state and the first regular q of the current band are precisely T, the older bottom M anchor, and the current negative k=M-1 anchor. The current mixer h=M-5 is a g-multiple and hence is inert. No fabricated p=(K+2)g pass is inserted. The actual previous positive gap lies in the older band and need not equal that p; the cost theorem does not use it.

For the exact source, let E be the half-profile bad set with |E|<=A_*=(360R+8)ceil(T/g)ceil(N/T). For G=M or M-1, consider adjacent G-sites outside E. Their T-level difference is 0 or 1, and alpha=G modg is 5 or 4. If the level difference is zero the lower parity is unchanged and the lower-block count does not increase. If it is one, the parity flips and the block count changes by only -1/0 or 0/1 according to that parity. The exact half-profile formulas give doubled-color increase at least 2alpha>0 in the same block, and an upper-to-lower change is impossible. Therefore each good G-chain is already sorted.

Let B_M be all M-chains meeting E and B_k all k-chains meeting B_M. Complete M and k passes can modify only these chain hulls, and

\[
 |B_k|\le A_*L_ML_k,\qquad
 Q_kQ_MQ_Tx=Q_Tx\text{ outside }B_k,
 \quad L_M=\lceil N/M\rceil,\quad L_k=\lceil N/k\rceil.
\]

Combining the proved single-half bound with site-edit stability through the actual operators gives the actual first-q entry z=Q_hQ_kQ_MQ_Tx', with any intervening g-multiple passes included as no-ops, and

\[
 W_q(z)\le25N+2R+A_*R+A_*L_ML_k(R-1)
            +2H\lceil N/g\rceil\lceil N/T\rceil L_ML_k(R-1).
\]

In the frozen family,

\[
 W_q(z)/N\le25+O(R^5\log R/g+R^5\log R/M)=25+o(1).
\]

The original W_q(x)/N=(R-1)/2-O(R^2/g) diverges. The complete selected older history therefore invalidates the direct use of that original q-cost as a full-prefix net-drop counterexample. Comparisons on this first q-pass are also O(N), since C_q<=W_q+N. The costs already paid by the earlier anchors are not declared free and are not included in this single-pass upper bound.

A conservative exact normalized bound, useful without computing the huge order of 2 modg, is obtained with Jbar=ceil(log2R):

\[
 W_q(z)/N\le25+P_R/g+Q_R/M,
\]

where P_R=2(360R+8)R^3+60R^5(Jbar+1) and Q_R=(8+4(360R+8)R^3)/3+40R^5(Jbar+1). It uses ceil(N/T)<=R, L_M,L_k<=R, T/N<=1, and N>=3MR/4. Because M>=2^(R^2), the verifier can certify this bound by exact rational arithmetic using M's lower bound, with no materialization or claim to have executed the astronomical word. For R=64 it lies below 25.00000003, while the original normalized q-cost is above 31.49.

The theorem is about this initialized source and these selected complete older words. It does not cover all central choices, all input permutations, all later regular passes, or arbitrary legal schedules. It does not prove the general net-I_d-drop inequality: a different actual source may still violate it. The remaining broad problem is to represent arbitrary inputs by controlled profile/channel states and pay their exceptional-chain hulls across time, or find a different full-prefix adversary. Matching global worst-case bounds remain open.
