# An unbounded retained-fine (I_d)-birth family

For every (d\ge4) and every multiple (M>3d) of (d), set

\[
q=M-d+1,\qquad p=M+1,\qquad h=M-d+3,\qquad N=q+2d+1.
\]

Thus (q\equiv p\equiv1\pmod d), (h\equiv3\pmod d), and

\[
3q-h=2M-2d\ge2(p-q)=2d.
\]

Define a ternary array of length (N) by setting every entry to zero except

\[
x_0=x_h=x_p=3,\qquad x_q=1,\qquad x_{q+2d}=2.
\]

The p- and h-chain sortedness is immediate from the locations: the only low
special entries occur at (q) and (q+2d), and their possible p/h predecessors
have value zero; the value-three locations do not see a lower value at a later
p or h step. The q-chain beginning at zero is

\[
0\mapsto q,
\]

because (2q>N) for (M>3d). No other special locations share a q-chain with a
lower later key. Consequently the complete q-pass makes exactly one move,
swapping the values at positions 0 and q.

Direct chain inversion counting gives

\[
I_d(x)=\frac{q-1}{d}+4,
\qquad
I_d(S_qx)=\frac{q-1}{d}+5.
\]

The same statement holds after replacing keys by
`(N+1)x_i+i` and rank-compressing: equal ternary levels become increasing by
index, so no additional q inversion is introduced, and all strict comparisons
used above are preserved.

This is an unbounded finite p/h-sorted family with a fine (s=3) gate and an
exact (I_d) birth. For any desired registered phase count (r), choose a
multiple (M\ge16rd); then (p-q=d\le2M/r). The verifier checks small exact
instances, the (M=8192,d=4,r=128) fit point, and (M=131072,d=64,r=128).
It makes no claim about affine source orbits, arbitrary prefixes, or a full-word
complexity upper bound.
