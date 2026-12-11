# The exact M and M-1 anchors act only in the half-profile boundary chain hull

2026-10-11. Independent continuation of the frozen single-half-anchor note. This note does not edit that note, its verifier, its audit, or any registered source. No Lean verification is claimed.

Use the distinct lexicographic-color source x with odd g, even M=5 mod g, T=3M/2, q=Kg-2, N=qR, R>=2, g>240R+30, and T/2<=q<M-5. Put k=M-1 and h=M-5. Define

\[
 A_*=(360R+8)\lceil T/g\rceil\lceil N/T\rceil,
 \quad L_M=\lceil N/M\rceil,
 \quad L_k=\lceil N/k\rceil.
\]

Then the exact complete sequence [T,M,k,h] satisfies

\[
 W_q(Q_hQ_kQ_MQ_Tx)
 \le25N+2R+A_*R+A_*L_ML_k(R-1).
\]

Any extra retained gap that is a positive multiple of g is inert, including p=(K+2)g when such a gap is present. The upper bound does not require p to be an actual previous regular pass. For the fitting family R=m, g=2^m-5, q=Theta(M),

\[
 W_q/N\le25+O(R^4/g+R^4/M)=25+o(1).
\]

Thus the exact older-band bottom anchor M and the current negative anchor M-1 do not recreate divergent q-cost on this source. This is a source-class and explicit-sequence theorem, not a general net-I_8-drop payment theorem.

## Half-profile data

The frozen single-half proof supplies y=Q_Tx and an exceptional set E of at most A_* physical sites. Outside E, write i=a+bT, where a=i mod T, b=floor(i/T), c=a mod g, and

\[
 u_i=(2i+15b)\bmod g,\qquad D=60R.
\]

The root color c is farther than D from 0, g/2, and g, and D<u_i<g-D. Let L_a=ceil((N-a)/T) be the T-chain length. Let e_a in {0,1} be the parity of the lower color block, and let

\[
 n_a=\left\lfloor\frac{L_a+1-e_a}{2}\right\rfloor
\]

be its length. Good roots have e_a=0 in the lower half of the root-color circle and e_a=1 in the upper half. More exactly the parity-switch threshold is (g-15)/2; the D-margin keeps good roots away from that threshold.

The doubled output colors are the exact ordinary equalities

\[
 2c_y(i)=u_i+15e_a\quad (b<n_a),
\]

\[
 2c_y(i)=g+u_i+15(1-e_a)-30n_a\quad (b\ge n_a).
\]

Every lower-block color lies below g/2, and every upper-block color lies above g/2. These formulas and margins hold even in the central spatial slab; that slab is never treated as arbitrary contamination below.

## Every good adjacent small-positive-phase edge is already sorted

Take any gap G with 0<G<T and alpha=G mod g in {1,2,3,4,5}. Suppose both physical endpoints i and i+G are outside E. Put

\[
 d=\lfloor(i+G)/T\rfloor-\lfloor i/T\rfloor\in\{0,1\},
 \qquad a'=a+G-dT.
\]

The root-color update is c'=c+alpha-ds mod g, where s=T mod g=(g+15)/2. The good-root margins imply:

- If d=0, e'=e. Also a'>a, so L'<=L, with L-L'<=1; hence n'<=n.
- If d=1, e'=1-e. Also a'<a, so L'>=L, with L'-L<=1. If e=0, n'-n is in {-1,0}; if e=1, n'-n is in {0,1}.

The ordinary u-increment is

\[
 u_{i+G}-u_i=2\alpha+15d.
\]

Indeed this increment is congruent modulo g to the stated quantity, and it is at most 25<D. The starting u-margin therefore excludes a modular wrap. There is no transport-error or small-R issue.

An upper-to-lower transition is impossible. For d=0 the physical level b is unchanged and n'<=n; for d=1 the level increases by one and n'<=n+1. Thus b>=n implies b+d>=n'. Lower-to-upper transitions are strictly ordered by the separation of the color blocks.

If both endpoints are lower, their doubled-color increment is

\[
 2\alpha+15d+15(e'-e)\ge2\alpha>0.
\]

If both are upper, it is

\[
 2\alpha+15d-15(e'-e)-30(n'-n)\ge2\alpha>0.
\]

The inequalities follow directly from the two cases above: at d=1, e=0 gives n'-n<=0, while e=1 gives n'-n<=1. Therefore every such good adjacent G-edge is strictly sorted, including edges crossing the central spatial slab.

## Chain-hull support of the subsequent anchors

Apply the edge lemma to G=M, alpha=5. Let B_M be the union of the complete M-chains meeting E. Then

\[
 |B_M|\le A_*L_M.
\]

Every M-chain outside B_M has all of its adjacent edges already strictly sorted. Its complete M-sort is inert. Thus Q_My equals y outside B_M.

Next apply the edge lemma to G=k=M-1, alpha=4. Let B_k be the union of complete k-chains meeting B_M. Then

\[
 |B_k|\le A_*L_ML_k.
\]

A k-chain outside B_k has every input value unchanged from y, and all its sites lie outside E. Its adjacent k-edges are already strictly sorted, so its complete k-sort is inert. Consequently

\[
 Q_kQ_My=y\quad\text{outside }B_k.
\]

This is an exact support statement. It excludes entire contaminated input chains when needed, not just the endpoints of a single comparison. The central slab contributes no extra support set.

Each physical site belongs to at most R-1 q-pairs because N=qR. Comparing inversion indicators on the same physical pairs gives

\[
 |W_q(Q_kQ_My)-W_q(y)|\le A_*L_ML_k(R-1).
\]

Combine this with the frozen single-half bound W_q(y)<=25N+2R+A_*R to obtain the theorem.

The h=M-5 pass is inert. The source is g-sorted, complete sorts preserve g-sortedness, and h is a positive multiple of g. The same statement applies to any optional p or regular gap that is a multiple of g. No monotonicity of W_q under unrelated complete gap sorts is asserted or used.

## Controlled pre-half perturbations

If x' differs from x at A_0 physical sites, the three complete passes T,M,k can propagate those differences to at most

\[
 A_0\lceil N/T\rceil L_ML_k
\]

physical sites. Hence

\[
 W_q(Q_kQ_MQ_Tx')\le25N+2R+A_*R+A_*L_ML_k(R-1)
       +A_0\lceil N/T\rceil L_ML_k(R-1).
\]

If x' is also g-sorted, h and all intervening g-multiple regular passes remain inert. If an independent older-prefix lemma establishes A_0=O(NR log R/g), its extra contribution is O(NR^5 log R/g)=o(N) for R=m and g=2^m-5.

This note does not independently establish the older-prefix support hypothesis or the window gridfit needed to choose all regular gaps as g-multiples. Once those statements are supplied, this explicit local-sequence theorem applies without needing p=(K+2)g to be an actual previous regular pass. The resulting O(N) q-cost on this controlled source class does not prove the general full-prefix net-drop gate or settle the global optimal gapword problem.
