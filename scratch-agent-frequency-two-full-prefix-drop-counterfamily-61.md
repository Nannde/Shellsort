# Frequency two bypasses every mandatory anchor in the selected older prefix

2026-10-11. Independent exact source/prefix cost-drop counterfamily. No frozen files are edited. No Lean verification is claimed. This is a selected legal full older-prefix statement, not a statement about all gapwords or the full-word complexity optimum.

The crucial change is the distinct initialized source ordered lexicographically by

\[
 (\sigma(i),i),\qquad \sigma(i)=2i\bmod g.
\]

Because g is odd, sigma permutes the g color classes. The mandatory T=3M/2 pass that folds the frequency-one source now has the small positive color step 2T mod g=15. All exact anchors up to the first current regular q consequently have small positive color steps. Their total source disagreement has sparse boundary support.

## Parameters and actual prefix

Use the fitting family of the frozen exact-mixer construction: g=2^m-5, R=m, M=2^n=5 mod g, n>=m^2 and n<m^2+g, r=r_M, h=M-5. Let

\[
 t=\left\lceil\frac{M-28r}{32rg}\right\rceil,
 \quad K=(M-5)/g-8t,
 \quad q=Kg-2=M-(7+8tg),
 \quad N=qR.
\]

Eventually K>0, q=1 mod8 and 3M/4<=q<M-5. Its ell=M-q lies in [M/(4r),3M/(8r)], hence q belongs to the allowed highest current central window. Put J=min{j:2^j M>=N}. Then J<=ceil(log2 R) and 2^J<2R.

Execute the actual complete older bands from 2^J M down through 2M. In each older band S=2^j M keep all exact anchors [S-1,S-5,3S/4,S/2] and choose every regular gap from its allowed central window to be g(8z+3). These gaps are multiples of g and are 1 mod8 because g=3 mod8. After the older bottom anchor M, execute current anchors k=M-1 and h=M-5, then the first current regular q. All passes act on the same initialized source.

The regular selections exist eventually: their grid spacing is 8g, whereas the central-window lengths are S/(4r_S)+O(1). Uniformly over J=O(log R) older bands, r_S=O(n+log R)=O(m^2+g), while M>=2^(m^2). Thus M/(g max r_S) tends to infinity and every required window eventually contains a grid point. Windows are disjoint; regular residue 1 mod8 differs from the negative-anchor residue 7, mixer residue 3, and divisible-anchor residue 0. Sorting all events in descending physical-gap order gives a legal prefix. Gaps >=N are vacuous and may be omitted from the actual word. The allowed later events supply a continuation to a complete legal word; no cost conclusion about that continuation is made.

The source is g-sorted. Every complete sort preserves attained g-sortedness. Therefore all selected older regular passes are actual no-ops on every intermediate state, even though they are retained as genuine earlier events.

## Generalized colored boundary support

For H>=0 let E_H be sites whose original sigma-color belongs to [0,H) union [g-H,g). Suppose a current array agrees with the source outside E_H. A complete v-sort has color step

\[
 a_v=2v\bmod g,\qquad L_v=\lceil N/v\rceil.
\]

Its output agrees with the source outside E_(H+a_v(L_v-1)). A chain meeting the old support lies entirely within the enlarged colored boundary; a chain not meeting it has the exact source values. A nonwrapping positive-color chain is already sorted, and every site of a wrapping chain lies in the enlarged boundary. If the enlarged width exceeds g/2 the claim is trivial. This argument permits arbitrary values in the old support.

Each specified sigma-color occurs at most ceil(N/g) times, so a established width H bounds the number of changed physical sites by 2H ceil(N/g).

For every older band j>=1, the four exact transformed phases are

\[
 10\,2^j-2,\quad 10\,2^j-10,
 \quad15\,2^{j-1},\quad5\,2^j.
\]

Eventually these are positive and less than g, because 2^J<2R and g grows exponentially in R. The negative and mixer gaps are at least half their band scale and each contribute at most 20R boundary width. The interior and bottom anchors contribute at most 10R each. Thus every full older band contributes at most 60R. The current k-pass has phase 8 and contributes at most 16R; h has phase zero. The actual state y immediately before q consequently satisfies

\[
 y=x\quad\text{outside }E_H,
 \qquad H\le70R(J+1),
 \qquad A:=\#\{i:y_i\ne x_i\}\le A_*:=2H\lceil N/g\rceil.
\]

This includes the exact half anchor T, the exact older bottom M, and both current anchors. There is no half-fold exception for this source frequency.

## Exact source q-cost and robust actual-entry lower bound

The source q-chain colors advance by -4. Assume g>4R. At lag j, its R-j starting levels each contain K full cycles of colors with the final two physical roots removed. Their missing colors at level i are g-4-4i and g-2-4i. They remain outside the wrapping interval [0,4j), because i<=R-j-1 and g>4R. Exactly 4Kj roots wrap and produce noninverted pairs. Hence

\[
 W_q(x)=\frac{qR(R-1)}2-\frac{2K}3R(R^2-1).
\]

A changed input site participates in at most R-1 q-pairs. Therefore the actual full-prefix entry obeys

\[
 W_q(y)\ge W_q(x)-A_*(R-1),
\]

\[
 \frac{W_q(y)}N\ge\frac{R-1}2-O(R^2\log R/g+R^2\log R/M)
 \longrightarrow\infty.
\]

The complete q-pass shift count is this inversion count because the initialized values are distinct.

## Ordinary unweighted I_8 net-drop bound

Put B=4(R-1). The complete source q-sort changes each site's color by circular distance at most B. Only physical 8-chain pairs meeting a wrap-color site or with old colors within 2B can change their inversion indicators. A prescribed sigma-color occurs on an 8-chain at most ceil(N/(8g)) times because gcd(16,g)=1. Thus the same indicator-count argument as the frozen note gives

\[
 |I_8(x)-I_8(Q_qx)|\le H_*:=
 2B\lceil N/g\rceil\lceil N/8\rceil
 +N(4B+1)\lceil N/(8g)\rceil.
\]

The q-sorted outputs Q_qy and Q_qx differ in at most A_*R sites, since only q-chains meeting a changed input site can differ. A changed site meets fewer than ceil(N/8) physical I_8-pairs. Consequently

\[
 |I_8(y)-I_8(Q_qy)|
 \le H_*+A_*(R+1)\lceil N/8\rceil.
\]

Let a=3q-h, which is at least M eventually. Then

\[
 \frac8{aN}|I_8(y)-I_8(Q_qy)|
 =O(R^3\log R/g+R^3\log R/M)\longrightarrow0.
\]

No claim that ordinary I_8 decreases monotonically through the older word is used.

## The actual retained previous regular and gate scope

Let p_actual be the last regular gap of the older 2M band. It is a genuine executed g-multiple pass, lies above M, is 1 mod8, and remains sorted at the actual q-entry by preservation of attained sortedness. The current h=M-5 is likewise genuinely executed and retained.

The lowest older central window gives p_actual-M<=3M/(4r_(2M))+O(1). Together with ell<=3M/(8r_M) and r_(2M)>=r_M,

\[
 0<p_{actual}-q\le\frac{9M}{8r_M}+O(1)<2M/r_M
\]

eventually. Also a=3q-h>=M>=2(p_actual-q). Thus the previous-positive, exact-mixer, central-window and scale-fit hypotheses refer to actual earlier passes of the selected complete older prefix. The hypothetical p=(K+2)g is not used as a substitute for p_actual.

For every pair of fixed constants C,c>=0, the actual entry states of this selected legal-word family eventually violate

\[
 W_q(y)\le CN+c\frac8a[I_8(y)-I_8(Q_qy)].
\]

This is an actual selected-full-older-prefix no-go for that specific cost/net-drop interface. It does not assert a lower bound for every legal gapword, does not refute a static I_8 inventory bound, and does not settle the complete-word worst-case optimum. The frequency-one half-fold theorems remain correct; frequency two supplies a different initialized source that avoids that fold.

The demonstrated word membership is the registered central-window, mesh and high-fit mixedword selection. No separate section 227 weighted spectral or AL3 selection certificate is established here, and the counterfamily is not asserted against every policy imposing such extra certificates. The single-q cost Theta(NR) may still be o(B) for the registered full-word budget B; this result does not exclude a full-word O(B) upper bound.
