# Q-close first-swap reserve and dense-prefix hole bound

Independent audit; no manuscript edits.  This note records the exact first
swap in the Q-close binary-anchor construction and the general displacement
bound used for dense old prefixes.

## 1. First-swap reserve birth

Let (Q=2^s), (N=Q^2), (q=Q-1).  Define a bijection (p) by

\[
p(0)=3Q/4,
\quad p(Q-1)=5Q/8,
\quad p(r)=Q/2+(r-Q/4)
\quad(Q/4\le r<3Q/8),
\]

and fill the remaining (p)-values in increasing order.  Put

\[
y[r+kQ]=p(r)Q+k.
\]

Every binary anchor (2^jQ) is sorted in (y), because each (Q)-chain has
increasing (k).  The first comparison in the complete (q)-pass is

\[
(i,j;A,B)=(0,Q-1;3N/4,5N/8).
\]

For the rank node (J=[N/2,3N/4)), split at (m=5N/8), and define

\[
K_J(x)=\#\{s<t:x_s\in[m,3N/4),\ x_t\in[N/2,m)\}.
\]

The producer (A=3N/4) is outside (J), while (B=5N/8) is in its upper
child.  After swapping (B) from position (q) to position (0), the only
new (K_J)-pairs are with lower-child tokens at positions

\[
r\in[Q/4,3Q/8).
\]

Indeed (y[r]=p(r)Q\in[N/2,5N/8)) exactly on this interval, and these are all
interior to ((0,q)).  Consequently

\[
K_J(y^{\rm after\ first})-K_J(y)=Q/8.
\]

The physical offsets of these births from the producer position (0) are the
values (r\in[Q/4,3Q/8)), hence are Θ(Q) although (Q-q=1).  This is a
first-swap statement only; later q-pass swaps may remove the reserve.  The
elementary far-stall score of this first swap is exactly (1), since

\[
\min(1,(0-A)_+/q)+\min(1,(B-q)_+/q)=1.
\]

For the two-paid embedding, swap (y[0]) and (y[Q]) in the input.  The
gap-(Q) pass has exactly that one move and returns to (y).  All larger
binary gaps remain sorted: their residue chains skip either (t=0) or (t=1),
so they do not see the inserted adjacent inversion.

## 2. Hole bound for a dense old prefix

Let (S) be the additive semigroup of preceding gaps, and let (x) be fixed
by all gaps in (S).  For rank (a=x_p) at position (p), if (p>a+q),
then every (g\in S\cap[q+1,p]) gives (x_{p-g}<a).  Therefore

\[
(p-a-q)_+\le H_q^+(p):=\#\{g\in[q+1,p]:g\notin S\}.
\]

Similarly, if (p<a-q),

\[
(a-p-q)_+\le H_q^-(p):=\#\{g\in[q+1,N-1-p]:g\notin S\}.
\]

Summing over positions gives the safe static bound

\[
F_q(x):=\sum_a(|p_a-a|-q)_+
\le 2W_q(S),
\qquad
W_q(S):=\sum_{g>q,\,g\notin S}(N-g).
\]

For a complete q-pass, the far wrong-way birth satisfies

\[
\beta_q^{\rm far}\le F_q(x_{\rm post})
\le2W_q(S).
\]

If the semigroup has conductor (c\le q+1+\varepsilon q), then

\[
W_q(S)\le N(c-q-1)\le\varepsilon Nq,
\qquad
\beta_q^{\rm far}/q\le2\varepsilon N.
\]

Without conductor control, the quantile consequence is

\[
\#\{a:|p_a-a|>q+t\}\le 2W_q(S)/t.
\]

This is a static capacity bound, not a common-input lower.  Random-band
semigroup experiments with (K\asymp\log N) missing multiples show that a
sparse *count* of holes does not control (W_q); weighted tail mass or actual
rank-packet coupling is still needed.
