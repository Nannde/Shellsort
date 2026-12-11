# Finite inversion multiplicity and an (I_d)-birth witness

Let a finite input be sorted at positive gaps (p,h), with
`p ≡ q ≡ 1 (mod d)`, `h ≡ s (mod d)`, and (A=sq-h>0). For a q-chain
inversion with offset (t=sk+j), (0\le j<s), write

\[
tq=kh+jp+\alpha d,
\qquad
\alpha=\frac{k(sq-h)-j(p-q)}d.
\]

If (alpha\ge1), set (u=i+kh+jp) for the inverted pair
((i,i+tq)). Since (u<i+tq<N), the p/h-sorted paths give
(x_i\le x_u), so (x_u>x_{i+tq}) is a d-chain inversion. For fixed
((u,i+tq)) and fixed residue index (j), the equation determines (k), and
then (i), uniquely. Thus a d-inversion has at most one preimage for each of
the (s) possible (j)'s: multiplicity is at most (s). The boundary is safe
because (u<v<N); no path leaves the finite array.

If (alpha=0), then (u=v), and the sorted path gives (x_i\le x_v), so
there is no inversion. For (alpha<0), the strict condition is

\[
k(sq-h)<j(p-q).
\]

For each fixed (i,j), this has exactly

\[
\left\lceil\frac{j(p-q)_+}{sq-h}\right\rceil
\]

nonnegative integer solutions (k). Therefore

\[
W_q\le Nsum_{j=1}^{s-1}
\left\lceil\frac{j(p-q)_+}{sq-h}\right\rceil+sI_d(x),
\]

with the usual comparison bound (C_q\le W_q+N). For the fine (s=3) condition
`3q-h >= 2(p-q)_+`, the first term is at most (2N), giving

\[
W_q\le 2N+3I_d(x).
\]

The (I_d) term is necessary: complete q-sorting need not preserve (I_d), even
when p/h sortedness and the fine inequality hold. The exact retained fine
witness is

\[
d=4,quad N=32,quad p=17,quad h=15,quad q=13,
\]

with input

`[1,7,4,12,6,13,15,0,3,18,8,20,5,10,14,2,24,9,25,19,31,30,16,27,23,11,22,28,21,29,17,26]`.

It is p- and h-sorted, `3q-h=24 >= 2(p-q)=8`, and q-sorting produces

`[1,7,2,12,6,13,15,0,3,16,8,20,5,10,14,4,24,9,25,19,31,30,18,27,23,11,22,28,21,29,17,26]`.

Here (I_4) rises from 28 to 29. The verifier also retains the smaller d=2
witness (I_2:2\to3), exhaustively checks 18,336 binary fine inputs (which happen
to have no birth), and runs 1,500 random multiplicity checks. The binary result
is coverage only and cannot support (I_d)-monotonicity.
