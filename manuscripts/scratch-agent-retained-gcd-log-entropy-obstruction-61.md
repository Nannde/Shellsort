# Retained p/h sortedness alone cannot support a constant log-entropy charge

Agent 61 continuation, 2026-10-11. This is a finite single-pass obstruction to a particular potential interface. It does not refute a schedule that retains additional gaps or any full-word optimum. It is independent of the universal fixed-lag monotonicity theorem.

Fix

\[
d=8,\qquad q=25,\qquad p=33,\qquad h=27.
\]

These have p=q=1 mod d and h=3 mod d, and the fine margin holds:

\[
A=3q-h=48\ge2(p-q)=16.
\]

For any integer L>=1, take N=3qL=75L and binary input b_i=1 if 3 divides i, and b_i=0 otherwise. Because p and h are divisible by 3, the array is p- and h-sorted. It is not d-sorted. Lift b to y_i=(N+1)b_i+i and rank once. This yields a distinct-key p/h-sorted permutation x, with exactly the same q-inversions as b.

Each q-chain has length 3L, and q=1 mod 3. For a chain starting in residue a modulo 3, the binary patterns are respectively 100, 001, and 010 repeated L times. Their inversion counts are L(L+1), L(L-1), and L^2. Among a=0,...,24 there are 9,8,8 such chains. Hence the actual insertion shifts are exactly

\[
W_q(x)=25L^2+L=\frac{N^2}{225}+\frac N{75}. \tag{1}
\]

The inversions of q-chain offset at most two number exactly 2qL-(q-1). Consequently the long inversion cost is

\[
W_{q,\mathrm{far}}=q(L-1)^2+(L-1),
\]

also Theta(N^2/q) along this family.

Now let a proposed potential use O(log N) selected physical lags and all N-1 distinct-rank thresholds, with each coordinate

\[
\log(1+D_{\ell,\theta}),\qquad
D_{\ell,\theta}=\#\{i:x_i>\theta\ge x_{i+\ell}\}.
\]

Every coordinate is universally nonincreasing under complete gap sorting, as proved in the companion note. But each D is at most N, so the entire initial potential is O(N log^2 N). Its drop is no greater than that initial capacity. Equation (1) therefore rules out a uniform bound

\[
W_q(x)\le C_0N+C_1\,[\Phi(x)-\Phi(S_qx)]
\]

with constants C_0,C_1 independent of N on the arbitrary p/h-sorted retained class. The same obstruction applies if an aggregate d-defect threshold count is used inside each logarithm: its coordinate bound is at most N^2, so its capacity still has the same asymptotic order (or O(N log N) if only one coordinate is used).

The construction fits the high-scale fine mesh as well. Keep d=8, choose M divisible by 8 with M=2 mod 3, and put q=M-7, p=M+1, h=M-5. Then p,h remain divisible by 3, q=1 mod 3, and the exact same formula is W=qL^2+L at N=3qL. For example M=16400 and r=128 satisfy M>=16rd and p-q=d<=2M/r. Both retained gaps lie at the advertised scale, and the fine margin is 3q-h=2M-16. Fix this fitting scale and let L grow; the entropy-capacity obstruction remains unchanged.

The obstruction exploits the common retained gcd 3, while q is a unit modulo that gcd. A more complete retained prefix may remove it. Thus a log-entropy charging theorem must either use additional retained sortedness, a coefficient growing with scale or N, or a larger initial capacity. Monotonicity by itself is not a cost-dissipation theorem.
