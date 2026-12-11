# The exact (2,1) tail upper must retain layer-order losses

2026-10-10. Independent note; main manuscript unchanged. This gives an
all-k compatible counterexample to a tempting stronger simplification,
not a counterexample to the conjectured exact conditional tail upper.

Let A_r be the token at r and B_r the token at 2k+r, 0<=r<2k.
The actual fixed-image arcs are A_r<B_r and A_r<B_(r+1) when r+1<2k.
Split each layer into its even and odd indexed tokens. Let L_A and L_B
count, within both parity lists of their respective layers, the pairs
whose ranks follow increasing physical order rather than reverse order.
Let C be the number of same-parity pairs B_r<A_s, r!=s. Then

\[
 R=2k(k-1)-L_A-L_B+C.
\tag{BC1}
\]

The first term is the maximum within-layer inversions from four lists;
the only cross-layer physical inversions are precisely C. Consequently
the exact target R+S<=(7k^2-3k)/2 is equivalent to

\[
 S+C-L_A-L_B\le(3k^2+k)/2.
\tag{BC2}
\]

## A closed compatible carry witness

For k>=2, take the global token rank order

1. A_0, B_0;
2. the other even A tokens in decreasing index;
3. A_(2i+1), B_(2i+2), for i=0,...,k-2;
4. B_(2i+1), for i=0,...,k-2;
5. A_(2k-1), B_(2k-1).

Every even A token precedes its own B token, and all odd B tokens follow
all their required even A predecessors. B_(2i+2) occurs immediately after
its required A_(2i+1) predecessor and after its own even A predecessor.
The odd B_(2i+1) in step 4 follows its own odd A predecessor; the final
odd own-list arc is satisfied in step 5. Thus all actual prefix arcs hold.

Its parity rank word is

    E^(k+1) (OE)^(k-1) O^(k+1).

Let x_i be the number of odd predecessors of the i-th increasing-rank
even token. They are zero for i=0,...,k and x_(k+j)=j for j=1,...,k-1.
All satisfy x_i<=i. Therefore

\[
 S=\sum_{i=0}^{2k-1}(i-x_i)
   =\frac{3k^2-k}{2}.
\tag{BC3}
\]

B_0 precedes every later even A, giving k-1 even cross-layer inversions.
Each of the first k-1 odd B tokens precedes the final odd A, giving k-1
odd cross-layer inversions. There are no others. Hence

\[
 C=2(k-1),\qquad
 S+C=\frac{3k^2+k}{2}+(k-2).
\tag{BC4}
\]

This disproves S+C<=(3k^2+k)/2 for all k>=3. The layer losses are

\[
 L_A=(k-1)+\binom{k}{2},\qquad L_B=2\binom{k}{2}.
\tag{BC5}
\]

Thus L_A+L_B=(k-1)+3 binom(k,2), and the family does not violate (BC2).
It explicitly shows why the layer-order payer cannot be omitted.

## Where the extra k-2 enters the relaxed release geometry

For a rank prefix let a,c count even/odd A tokens and b,d even/odd B
tokens. The history requires

    b<=a, d<=c, d<=a, b<=c+1.

The +1 is the first even boundary token B_0, which has no odd predecessor.
The above witness exploits that carry. If the even A and B lists are both
in decreasing index order, their prefix sets are suffixes of the index
range. Their predecessor relation forces b<=c, so this early carry is
not available without layer-order losses. Converting repeated or long
carry occupation into L_A+L_B is the precise missing injection in the
four-count simplification of (BC2).

This note does not prove that such an injection always has sufficient
capacity. It records a compatible all-k carry witness and the exact
objective decomposition; it leaves the original (BC2) upper open.

`verify_agent_two_one_boundary_carry_61.py` verifies the explicit family,
all prefix arcs, literal two-pass tail, and (BC1)--(BC5), without input
enumeration or exponential rank-grid search.
