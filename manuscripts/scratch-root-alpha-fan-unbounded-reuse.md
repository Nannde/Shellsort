# A single d-inversion fan witness has unbounded target reuse

2026-10-11. Analytic counterfamily to the proposed s=3 fan-reuse bound. The valid per-target alpha-fan lemma is retained. The static cost/inventory gate is not decided by this result.

Fix integer r>=2 and d=4, p=4r+1, h=4r-1, q=4r-3. Write A=3q-h=8(r-1), delta=p-q=4. The fine margin A>=2delta holds. Let S=<p,h> and let b_i=1[i in S] on a finite interval that contains all positions below. Upward closure makes b p/h-sorted. The distinct lift (N+1)b_i+i, followed by one rank compression, is also strictly p/h-sorted and has the same inversions across the two colors.

Set n=2r-1 and

\[
 u=nh,\qquad z=u+4r=np+2,\qquad
 L=\lfloor(2r+1)/5\rfloor.
\]

Then b_u=1 and b_z=0. Indeed any semigroup element has representation m h+2a with 0<=a<=m. A representation of z must have m of the same odd parity as n. For m<=n, write m=n-2j, j>=0; it would require a=2r+jh>n-2j=m. For m>=n+2 it requires a<=2r-h<0. Thus no representation exists.

For each k=1,...,L define

\[
 i_k=u-kh=(n-k)h,\quad t_k=3k,\quad
 v_k=i_k+t_kq=u+kA,\quad \alpha_k=kA/4=2k(r-1).
\]

We have b_(i_k)=1 and b_(v_k)=0. To prove the latter, a hypothetical representation v_k=m h+2a must have m=n+2k-2j. For j<=0 it gives a=jh-3k<0. For j>=1 the condition a<=m requires

\[
 j(h+2)\le n+5k.
\]

But k<=L implies n+5k<=4r<h+2=4r+1. No positive j can satisfy it.

Thus each (i_k,v_k) is an actual initial q-inversion with offset t_k. Its retained mapping has j=0 and endpoint u=i_k+kh fixed. The alpha-fan includes every intermediate z'=u+4ell, selecting (u,z') whenever x_(z')<x_u, and otherwise selecting (z',v_k), plus the final pair (u,v_k). Because alpha_k>=r and x_z<x_u, the very same pair (u,z) belongs to all L target fans. If alpha_k=r it is their endpoint pair, still counted once.

Take N=v_L+1 (or any larger finite N). All positions are valid and the retained gaps are physically present. Since L~2r/5, one d-inversion pair is reused by an unbounded number of distinct target fans on strict p/h-sorted distinct inputs. Every target still has alpha_k distinct witnesses internally; that statement is unaffected.

The construction disproves a universal multiplicity bound of 3 or any fixed constant for this particular fan allocation. It does not show that every alternative or fractional allocation must have unbounded congestion. In particular it does not refute W_q<=CN+c(d/A)I_d(x). No full older-prefix or prescribed mixer compatibility is claimed.
