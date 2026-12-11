# Missing small-gap sortedness becomes a bounded-multiplicity inversion defect

Root continuation, 2026-10-11. This proves a finite single-pass bound for every input retaining two actual sorted gaps. It does not assume d-sortedness, numerical affine errors, or a protected interior. The temporal defect occupation remains unbounded by this theorem. No result here is Lean verified.

## 1. General finite defect certificate

For a finite array x of length N, let

\[
 I_d(x)=\#\{(u,v):0\le u<v<N,\ d\mid(v-u),\ x_u>x_v\},
\qquad
 S_d(x)=\sum_{\substack{0\le u<v<N\\d\mid(v-u)}}(x_u-x_v)_+.
\]

Assume only p- and h-sortedness, with p=q=1 mod d, h=s mod d, s>=2, and A=sq-h>0. Set

\[
 K=\sum_{j=1}^{s-1}\left\lceil\frac{j(p-q)_+}{sq-h}\right\rceil.
\]

For a q-chain inversion (i,v), write v=i+tq, t=sk+j, 0<=j<s, and

\[
 \alpha d=k(sq-h)-j(p-q),\qquad u=i+kh+jp,
 \qquad v=u+\alpha d.
\]

If alpha=0, p/h-sortedness implies x_i<=x_u=x_v, so no inversion is possible. If alpha<0, the number of possible k for each fixed i,j is at most the corresponding ceiling in K; these pairs therefore number at most NK.

If alpha>=1, then i<=u<v<N. The p/h path is a sequence of positive increments entirely between i and u. It proves x_i<=x_u, and the original inversion proves x_u>x_v. Thus (u,v) is an actual d-chain inversion, with raw key span at least that of (i,v). All boundary positions are included.

For a fixed witness (u,v) and fixed j, the equation

\[
 k(sq-h)=(v-u)+j(p-q)
\]

uniquely determines k, and then i=u-kh-jp. Consequently a d-chain inversion has at most s preimages. The complete q insertion pass therefore satisfies

\[
 W_q(x)\le NK+sI_d(x),\qquad C_q(x)\le W_q(x)+N.
\]

For s=3 and 3q-h>=2(p-q)_+, K<=2 and every inversion of offset at least three maps to a d-chain witness. Hence

\[
 W_q(x)\le2N+3I_d(x),\qquad
 \sum_{\substack{q\text{-inversions}\\t\ge3}}(x_i-x_{i+tq})\le3S_d(x).
\]

This is an all-input bound conditional only on attained p/h sortedness. It identifies a genuine defect for the missing d-sortedness. Summing it over time still requires a bound on the occupation of the current I_d, rather than substituting its initial value.

## 2. A finite fine-mesh birth family, at arbitrary fitting scales

Unweighted I_d is not nonincreasing even in the fine retained class. Let d>=4 be dyadic, M be divisible by d with M>=4d, and put

\[
 p=M+1,\quad h=M-d+3,\quad q=M-d+1,
 \quad N=q+2d+1=M+d+2.
\]

Define a numerical array b on 0,...,N-1 by b_0=b_h=b_p=3, b_q=1, b_(q+2d)=2, and b_i=0 elsewhere. It is p- and h-sorted. The only nonzero retained successors of 0 are p,h; every other nonzero entry has no p/h successor inside the array, since M>=4d.

Every q-chain is already sorted except (0,q), whose values are 3,1. The complete q pass exchanges only this pair. Break ties by y_i=(N+1)b_i+i, then rank-compress once. The resulting distinct permutation has the same retained sortedness and the same unique q inversion; the complete q pass still only exchanges positions 0,q.

Write m=(q-1)/d. The d-inversion count can be enumerated exactly. Position 0 has m+2 lower later entries in its d-chain, position h has one lower successor, and position p has the lower successor q+2d. Thus I_d=m+4 initially. After the pass, position 0 still exceeds every zero in its d-chain, while the value moved to q gains one inversion against q+2d. Its later value at p is higher than the moved value, so no extra tie-derived inversion arises. Consequently

\[
 I_d(x)=m+4,\qquad I_d(S_qx)=m+5.
\]

The scale conditions are not an artifact of a tiny nonfitting instance:

\[
 p-q=d,\qquad 3q-h=2M-2d\ge2d,
\]

and for any chosen r with M>=16rd, the registered fine decrement bound d<=2M/r also holds. For example d=4,M=8192,r=128 gives I_d 2051 to 2052, with N=8198. Choosing d=64,M=131072,r=128 gives the same exact counts with N=131138. Thus the fine retained sortedness and central fitting constants do not make I_d telescope.

This family gives one extra inversion, not an asymptotically large total cost or a no-go for every weighted potential. A candidate potential must explain how this birth is paid. Rank-span-weighted defects, fixed-lag threshold dissipation, and stopping-time occupation are the next possible interfaces; a monotone weighted defect alone is not yet a cost-dissipation theorem.
