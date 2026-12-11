# Localized Lipschitz transport reduces the affine band gate to its entry core

Root continuation, 2026-10-11. This is a conditional discrete interface. It does not assert that the registered source orbit has a macroscopic entry falling arm. All arithmetic below is exact, and no continuum approximation or shape stability is used.

Let an integer affine bijection be written as X_i=i+v_{i mod d}, with sum v=0 and d>=4. A complete gap q pass with q=1 mod d has the exact span quantity S(v,q) of section 230 and energy E(v)=sum_a v_a^2. Thus E(v)-E(v')=2qS(v,q).

## 1. Periodic bubble transport inequality

For any real circular function phi with |phi_{a+1}-phi_a|<=1, put Phi(v)=sum_a phi_a v_a. Then a complete positive q pass satisfies

\[
 |\Phi(v')-\Phi(v)|\le S(v,q).
\tag{LT1}
\]

Proof. If an adjacent q-chain pair based at residue a is inverted, write its positive key span as z=v_a-v_{a+1}-q>0. Swap every d-translate of this pair. The pairs are disjoint because a and a+1 are distinct residues. The new displacement entries are v_a-z and v_{a+1}+z, so the swap preserves the affine bijection and conserved sum. Its changes are

\[
 \Delta\Phi=z(\phi_{a+1}-\phi_a),\qquad
 \Delta E=-2qz.
\tag{LT2}
\]

Repeatedly choose any inverted adjacent residue pair. Integer E is nonnegative and decreases by at least 2q per step, so this periodic bubble procedure terminates. Each swap also preserves the torus key multiset {v_j+qj mod dq}, including the seam swap, which replaces lifts only by multiples of dq. The terminal vector is q-sorted and hence is the unique canonical fold with this torus multiset and conserved sum on the q-cycle (section 229). Summing the second identity gives sum z=(E(v)-E(v'))/(2q)=S(v,q). Summing the first and using the circular Lipschitz bound proves LT1. This proof also handles inversions involving arbitrarily distant original keys; the elementary transport itself is always adjacent in the q-chain.

For a sequence of positive passes q_j, telescoping therefore gives

\[
 |\Phi(v_{\rm end})-\Phi(v_{\rm entry})|
 \le\sum_j S_j,\qquad
 E_{\rm entry}-E_{\rm end}\ge2q_{\min}
 |\Phi(v_{\rm end})-\Phi(v_{\rm entry})|.
\tag{LT3}
\]

The same fixed phi is used in every pass. A negative anchor is outside this positive-mesh sequence; it may determine its entry vector but its cost is not needed in LT3.

## 2. Exact compact tent on the entry falling core

Assume the entry vector is odd around a half-integer reflection center c, and the ending vector has the same reflection. Let h be a positive integer with 2h<d. The 2h consecutive vertices centered at c have coordinates x=-h+1/2,-h+3/2,...,h-1/2. Assume every edge between these vertices belongs to the entry trimmed falling core. At entry use a retained sorted positive normalization p and let C_in be the full trimmed-core slack. At the end assume the vector is Q-sorted for Q=1 mod d, where p>Q. No condition on its ending arm, support, or slack is needed.

Define phi to vanish outside these 2h vertices and, on them, set

\[
 \phi(x)=\operatorname{sgn}(x)\min\{|x|,h-|x|\},\qquad
 A_h:=\sum_x|\phi(x)|=\left\lceil h^2/2\right\rceil,
 \qquad \sum_x\phi(x)x=(h/2)A_h.
\tag{LT4}
\]

This is circular 1-Lipschitz; the boundary jumps to zero have magnitude 1/2. Pairing positive coordinates x and h-x proves its first-moment identity.

For x>0, reflection and nonnegative slope deficits give

\[
 v_{\rm entry}(x)=-px+e_{\rm in}(x),\qquad
 0\le e_{\rm in}(x)\le C_{\rm in}/2,
 \qquad v_{\rm end}(x)=-Qx+e_{\rm out}(x),\qquad e_{\rm out}(x)\ge0.
\tag{LT5}
\]

Indeed, summing entry deficits p+delta v between -x and x gives 2(v_entry(x)+px), lying between zero and C_in. At the end, global Q-sortedness gives Q+delta v>0 on every edge, so the same interval sum gives 2(v_end(x)+Qx)>=0. That interval need not lie on any ending falling arm. Reflection handles the negative coordinates, and the ending error has a favorable sign in the tent pairing.

Therefore

\[
 \Phi(v_{\rm end})-\Phi(v_{\rm entry})
 \ge\frac{A_h}{2}\bigl((p-Q)h-C_{\rm in}\bigr).
\tag{LT6}
\]

If C_in<=(p-Q)h/2, then this is at least (p-Q)h^3/8. Combining with LT3 gives

\[
 E_{\rm entry}-E_{\rm end}
 \ge\frac{q_{\min}(p-Q)h^3}{4}.
\tag{LT7}
\]

A strong rising-block floor, a common ending core, and an assertion that the ending falling center agrees with the entry center are all unnecessary. The fixed odd reflection of the full vector suffices. Interior rising plateaus are allowed.

## 3. Actual narrow-mesh consequence

Suppose a regular band has q_min>=M/2 and p-Q>=M/4, and its entry has a centered trimmed falling core containing the above vertices with h>=kappa d and 2h<d. Suppose also C_in<=(p-Q)h/2. Section 237 supplies a small entry slack from the previous band reset and the exact negative-anchor core copy, once the mesh is sufficiently fine. Then

\[
 E_{\rm entry}-E_{\rm end}\ge M^2h^3/32.
\tag{LT8}
\]

For completeness the per-move gate can be derived directly. Before a positive q pass let the vector be sorted at p_old=q+Delta. For an initial chain inversion of index distance kq, write k=td+u, 0<=u<d. Summing u adjacent p_old-sorted inequalities gives v_a-v_(a+u)<=u p_old. Hence its key span is at most u Delta-tdq<=d Delta. Thus S<=d Delta L for the exact periodic inversion count L. If q<=M and every Delta<=2M/r, summation gives E_entry-E_end<=4M^2 d L_band/r. It follows that

\[
 L_{\rm band}\ge\frac{r h^3}{128d}
 \ge\frac{\kappa^3}{128}r d^2.
\tag{LT9}
\]

For the registered central windows, the first decrement also satisfies Delta<=2M/r: the previous lower window ends at most M+3M/(4r_prev), while the current upper window begins at least M-3M/(8r)-1; r_prev>=r and M/r sufficiently large give the bound. Subsequent decrements are at most M/r+O(1). For the initial source p=M+1, the first decrement is at most 3M/(8r)+2 and the same bound holds once M/r>=16/13 (a weaker sufficient condition is M/r>=4). These endpoint checks are schedule hypotheses, not substitutes for the arm floor.

The missing premise is explicit: a macroscopic centered falling core at entry to every required actual band (or an aggregate cubic-arm lower over these bands). No common ending core is required. Reflection and small slack alone do not prove a macroscopic entry arm: a short or constant profile is possible in the general local class. Section 233 transfers the resulting periodic reserve to the same finite input only after that missing premise is proved. A proved uniform aggregate bound sum_band r_band h_band^3>=c d^3 sum_band r_band would also suffice through LT9, provided the entry-slack condition holds on its contributing bands.

This is an exact conditional reduction, not a full-word lower. It has not been Lean verified.
