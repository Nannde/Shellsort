# Exact half anchor destroys the original descending-color q-cost

2026-10-11. Independent note; no registered file is edited. This is a proved statement about the exact source followed by the single mandatory pass T=3M/2. It is not a full-prefix theorem and does not assert that the net-I_8-drop gate is valid on arbitrary entry states. No Lean verification is claimed.

Let g be odd, M be even, M=5 mod g, and T=3M/2. Put q=Kg-2, N=qR, R>=2. Suppose

- T/2 <= q < 2T/3 (equivalently 3M/4 <= q < M);
- g>240R+30.

Initialize distinct values in lexicographic order of (i mod g,i), and let y=Q_T x. Then

\[
 W_q(y)\le 25N+2R+A_*R,
 \qquad
 A_*=(360R+8)\lceil T/g\rceil\lceil N/T\rceil.
\]

In particular, if q=Theta(M), R=m, g=2^m-5 and the frozen fitting family chooses M with M/g tending to infinity, then

\[
 \frac{W_q(Q_Tx)}N\le25+O(R^2/g+R^2/M)=25+o(1).
\]

The original source has W_q(x)/N=(R-1)/2-O(R^2/g), which diverges. Thus the exact half anchor is a concrete mechanism that destroys this source's claimed divergent cost. The inequality is an upper bound; its constant 25 is deliberately coarse.

## Two-block formula

Write s=T mod g=(g+15)/2. On a T-chain with root a, length L, and root color c=a mod g, even source levels have colors c+15j mod g and odd levels have colors c+s+15j mod g. Put D=60R. Declare the chain root bad if its color is within D of 0, g, or g/2. There are at most 4D+4 such colors.

Every other root has two unwrapped increasing parity blocks. Their initial colors differ by s or g-s; their separation exceeds 15L because L<=R and g>240R+30. The lower block lies strictly below g/2, and the upper block strictly above g/2. Consequently the complete T-sort places the entire lower parity block before the entire upper parity block. Let e in {0,1} be the parity of the lower block, and n_a its size.

For a physical position i=a+kT on a good chain, define

\[
 u_i=(2i+15k)\bmod g.
\]

If i belongs to the lower output block, its doubled output color is congruent modulo g to u_i+15e. If i belongs to the upper output block, its doubled output color is congruent to u_i+15(1-e)-30n_a.

Call a physical site phase-bad if u_i is within D of 0 or g. There are at most 2D+4 exceptional phase residues. On each physical T-layer, multiplication by 2 permutes residues modulo g, so each specified u-residue occurs at most ceil(T/g) times. Including all bad roots and all phase-bad sites gives at most A_* physical sites. The two-block formulas become the ordinary equalities

\[
 2c_y(i)=u_i+15e \quad\text{(lower)},
\]

\[
 2c_y(i)=g+u_i+15(1-e)-30n_a \quad\text{(upper)}.
\]

The margin D exceeds every displayed correction, and the blocks lie on the correct side of g/2, so no unspecified modular lift is involved.

## Constant-lag order outside the exception set

Every T-chain has length either floor(N/T) or ceil(N/T), and its lower-block size satisfies |n_a-N/(2T)|<=1. All physical sites with i<N/2-2T are therefore in their chain's lower output block, and all with i>N/2+2T are in the upper block. Discard the central slab |2i-N|<=4T; it contains at most 4T+2 sites.

Consider i and i+jq in one q-chain, with j>=18, with neither endpoint exceptional nor in that slab. Write Delta k=floor((i+jq)/T)-floor(i/T). Since 2q=-4 mod g,

\[
 u_{i+jq}-u_i\equiv -4j+15\Delta k\pmod g.
\]

The integer on the right has absolute value below 15R, while u_i has margin D=60R. Thus this is an equality in ordinary integers, without a modular wrap. Also

\[
 -4j+15\Delta k\ge (15q/T-4)j-15\ge(7/2)j-15.
\]

For two lower-block endpoints the remaining correction decreases by at most 15. For two upper-block endpoints it decreases by at most 45: parity contributes 15, and the lower-block counts of any two T-chains differ by at most 1, contributing 30. Hence even the upper-block doubled-color difference is at least (7/2)j-60>0. If the first endpoint is lower and the second is upper, their colors are already strictly ordered. The opposite transition is impossible outside the slab, because physical indices increase. Every such lag-j pair is therefore noninverted.

Only lags 1 through 17 can contribute ordinary inversions, at most 17N total. Every exceptional site belongs to at most R-1 q-pairs; the same holds for every discarded slab site. This proves

\[
 W_q(y)\le17N+(A_*+4T+2)R
 \le25N+2R+A_*R,
\]

using T<=2q and N=qR. The final q-pass shift count equals this inversion count because values are distinct.

## Stability under a sparse earlier perturbation

Let x' differ from x at A physical sites, with no assumption on which values replace them. A complete T-sort can alter only the T-chains meeting these sites. There are at most A affected chains, each of length at most L_T=ceil(N/T). Hence Q_T(x') differs from Q_T(x) at at most A L_T sites. A changed physical site belongs to at most R-1 q-pairs, so

\[
 |W_q(Q_Tx')-W_q(Q_Tx)|\le A L_T(R-1).
\]

This is an inversion-indicator comparison at the same physical q-pairs, not a claim that gap sorting decreases q-inversions. Consequently the proved upper bound survives any independently established earlier perturbation with A=O(NR log R/g): since L_T=O(R), the extra cost is O(NR^3 log R/g)=o(N) for R=m and g=2^m-5. This is a conditional stability statement; this note does not prove that the full older prefix has that sparse support.

## Relation to the full-prefix question

Regular older gaps chosen as multiples of g are inert: initial g-sortedness survives every complete gap sort. This observation does not remove the exact nonmultiple anchors. The argument above starts from the exact lexicographic source, so it does not automatically survive small-phase older anchors before T or the negative anchor M-1 after T. A site-edit perturbation before T can spread to an entire T-chain, and a complete unrelated gap sort can increase q-inversions; no monotonicity of W_q under arbitrary gap sorting is used.

The accompanying verifier checks the exact formulas, the lag-18 order certificate, and the upper bound on finite materialized instances. It also records the costs after the actual subsequent [M-1,M-5,p] passes as finite diagnostics only. Symbolic certificates use the dyadic fitting family of the frozen note and the exact mandatory T. Materialized algebraic instances have M=5 mod g and all exact local gaps, but are not represented as high-fit dyadic schedule instances unless separately labeled.

The proved scope is sufficient to reject the direct inference that the old counterfamily remains costly after adding the mandatory half anchor. It is insufficient to establish the full-prefix gate or refute it. A successful full-prefix counterexample must preserve or recreate divergent q-cost after this fold, or use a source outside this descending-color family.
