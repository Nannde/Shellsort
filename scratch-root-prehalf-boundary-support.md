# Exact older anchors have sparse support before the mandatory half fold

2026-10-11. Independent actual-prefix support theorem for the lexicographic-color source. It applies up to and including the older band 2M's interior anchor 3M/2, but it says nothing about the subsequent bottom M anchor or current band anchors. No registered artifacts are edited; no Lean verification.

## Boundary support lemma

Fix a common distinct key labelling x_i ordered lexicographically by (i modg,i), 0<=i<N. For 0<=H define E_H as physical positions whose original phase i modg belongs to [0,H) union [g-H,g). If H>=g/2 it covers every physical position. Suppose y agrees with x outside E_H. Execute a complete v-sort with v modg=a, 0<=a<g, and let L=ceil(N/v). Then the new array agrees with x outside

\[
 E_{H+a(L-1)}.
\]

If a chain contains an old support site, every original phase in that chain is within circular distance a(L-1) of the old boundary set, so the whole chain lies in the enlarged set. If a chain contains none, its input is the exact source on that chain. A nonwrapping chain has increasing colors, or (when a=0) a single color with increasing second coordinate, hence is already sorted. A wrapping chain's original phases all lie within a(L-1) of the boundary. If the enlarged set is the full circle the conclusion is trivial. These observations cover all chains and prove the claim without an assumption on the numerical values inside the old support.

The number of changed sites is therefore at most 2H ceil(N/g) whenever support width H has been established. Repeated sorts obey the same lemma by induction. In particular zero-phase passes do not expand support. Independently, every zero-phase gap is a multiple of g and is sorted whenever the initial g-sortedness is retained, so those actual passes are inert.

## The actual older prefix before 3M/2

Take the frozen exact-mixer family g=2^m-5, R=m, M=2^n=5 modg, q=Kg-2 in [3M/4,M), and N=qR. Set J to be the least integer with 2^J M>=N, so J<=ceil(log2 R). Starting at the actual top band 2^J M, execute all earlier bands with their exact negative, mixer, interior divisible and bottom divisible anchors, and select each older regular gap to be a multiple of g with residue 1 mod8. In band 2M stop just before the exact interior pass T=3M/2.

For each j>=2 the four exact anchor phases are

\[
 5\,2^j-1,\quad 5\,2^j-5,\quad
 15\,2^{j-2},\quad 5\,2^{j-1}.
\]

For sufficiently large m they are all positive and smaller than g, because 2^J<=2R and g~2^m. In band 2M, before its interior anchor, the two nonmultiple phases are 9 and 5. All preceding regular phases are zero. Empty passes at gaps>=N have L=1 and hence contribute zero width.

For a full earlier band, the negative and mixer gaps are at least half their band scale, so their a(L-1) widths are at most 10R each. The two divisible anchors contribute at most 5R each. The remaining pre-half negative and mixer passes together contribute at most 14R. Thus the actual pre-half array x' agrees with the source outside a boundary set of width

\[
 H\le30R(J+1),\qquad
 A:=\#\{i:x'_i\ne x_i\}\le2H\lceil N/g\rceil
 =O(NR\log R/g+R\log R).
\]

These are actual complete-pass statements on a single initialized finite distinct input, including all nonmultiple older anchors before the half fold. The regular passes are not replaced by hypothetical no-ops: their g-divisibility and sortedness imply that they are actual no-ops.

The multiple-g regular selection exists in every required central window eventually. Since g=3 mod8, the gaps g(8z+3) have residue 1 mod8 and form a grid of spacing 8g. Each allowed window has length asymptotic to its band scale divided by 4r_j. The frozen family has M/(r_M g) tending to infinity; moreover J=O(log R) and the registered bound r_(2M)<=r_M+3 gives r_j<=r_M+3J. Thus all older windows uniformly exceed the grid spacing. Windows are disjoint, and regular residue 1 differs from every fixed anchor residue, so the selected descending word remains legal.

## Combine with the exact half-anchor cost theorem

The frozen single-half theorem and its site-edit stability imply

\[
 W_q(Q_Tx')\le25N+2R+
 (360R+8)\lceil T/g\rceil\lceil N/T\rceil R
 +2H\lceil N/g\rceil\lceil N/T\rceil(R-1).
\]

Consequently, on this same actual selected older prefix, immediately after T=3M/2,

\[
 W_q(Q_Tx')=O(N),
\]

because R=m, g=2^m-5 and the extra normalized cost is O(R^3 logR/g+R^3 logR/M), which tends to zero. The q-pass in this statement is a diagnostic pass from that actual state; the complete prescribed word still has further passes between T and q. No claim that those further passes preserve q-cost is made.

In particular the lexicographic source's original divergent q-cost cannot be carried through all earlier small-phase anchors and the mandatory half fold by simply assuming it remains unchanged. The remaining chronological obligation includes the older bottom M anchor and current [M-1,M-5,p] evolution after T. The result does not prove the full-prefix net-drop gate, an all-input upper bound, or matching optimal complexity.
