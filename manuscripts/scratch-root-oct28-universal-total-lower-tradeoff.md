# Universal comparison-to-total transfer and the move/scan tradeoff

Let (Q=(g_1,ldots,g_p)) be any fixed legal complete-insertion word for
length (N), with repeats and arbitrary order allowed.  Write

\[
B(Q)=\sum_{j=1}^p (N-g_j)_+,
\qquad W_Q(x)=\text{successful unit shifts},
\qquad C_Q(x)=\text{key comparisons}.
\]

The insertion implementation has the exact pointwise inequalities

\[
W_Q(x)\le C_Q(x)\le W_Q(x)+B(Q).
\tag{T1}
\]

Poonen's universal theorem applies to every fixed input-independent
Shellsort increment word, including arbitrary order and repeated increments:

\[
\max_x C_Q(x)\ge c,N
   \left(\frac{\log N}{\log\log N}\right)^2
\tag{T2}
\]

for an absolute (c>0) and all sufficiently large (N).  Taking maxima in
(T1) gives the schedule-independent tradeoff

\[
\boxed{
 W_Q^*+B(Q)\ge c,N
 \left(\frac{\log N}{\log\log N}\right)^2,
 }
\tag{T3}
\]

and hence the same lower bound for worst-case TOTAL (W+C+B) and for
worst-case comparisons.  This is a genuine all-schedule statement: it does
not replace an input-dependent move term by a scan count.

The consequence for successful moves alone is conditional and exact:

\[
B(Q)\le\frac c2 N\left(\frac{\log N}{\log\log N}\right)^2
\implies
W_Q^*\ge\frac c2 N\left(\frac{\log N}{\log\log N}\right)^2.
\tag{T4}
\]

When (B(Q)) is larger, (T3) already pays the desired total lower through
deterministic scans.  What remains open is a move-only theorem for words whose
scan budget itself is of the Poonen scale or larger; comparison overhead can
carry the lower bound there without forcing successful shifts.

For the explicit Pratt word, every current gap (g=2^a3^b) has already
executed (2g) and (3g) whenever they are below (N).  The additive closure
then leaves only the adjacent (g)-distance layer potentially inverted, so
each pass has (W_g(x)<N) and (C_g(x)<2N).  There are
(\Theta((\log N)^2)) gaps and (B(Q)=O(N(\log N)^2)), giving the explicit
all-(N) upper

\[
\max_x(W_Q+C_Q+B)=O(N\log^2N).
\tag{T5}
\]

Thus the currently certified worst-case TOTAL/comparison bracket is

\[
\Omega\!\left(N(\log N/\log\log N)^2\right)
\le \operatorname{OPT}_{\rm total}(N)
\le O(N\log^2N),
\]

while (T3)--(T4) identify exactly why this does not yet determine the
successful-move optimum.

