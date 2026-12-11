# Exact binary moment identity

For a binary finite word (x\in\{0,1\}^N), let (O=\sum_i x_i), and let
(S(x)=\sum_{i:x_i=1}i) be the sum of one positions. A direct count gives

\[
I_1(x)=ON-S(x)-\frac{O(O+1)}2.
\tag{B1}
\]

Complete d-chain insertion sorting (Q_d) preserves the number of ones in each
d-chain. In a chain, every binary inversion is a one before a zero; each insertion
move shifts one one left by exactly (d). Therefore, even when the d-chain
lengths differ at the finite boundaries,

\[
S(x)-S(Q_dx)=d I_d(x).
\tag{B2}
\]

Substituting (B2) into (B1) yields the exact identity

\[
I_1(x)-I_1(Q_dx)=d I_d(x).
\tag{B3}
\]

Since (I_1(Q_dx)\ge0), this immediately gives the stronger bound

\[
I_d(x)\le I_1(x)/d.
\]

The previous endpoint-correction inequality is therefore conservative for binary
words. The independent verifier exhausts 72,706 binary words with
(N\le12) and (d\le9), plus 3,000 random words up to length 128, including
unequal d-chain lengths.

This is a static identity. To use a weighted-spectral estimate of the form
(I_1=O(NM/\lambda)) on an actual mixed prefix, every old weighted generator and
anchor that establishes that estimate must already have been executed on the
current word. Binary projection and (B3) alone do not make an arbitrary prefix
or full word satisfy that spectral hypothesis.
