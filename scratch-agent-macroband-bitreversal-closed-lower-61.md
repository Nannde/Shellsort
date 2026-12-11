# A closed-profile H log H actual lower family for bit-reversal macroband sorting

2026-10-11. Independent analytic infinite family and actual comparator
verifier. No earlier frozen file or shared manuscript edited. This gives
an actual lower for bit reversal; an all-input matching upper remains open.

Let H=2^k, including H=1. The triangular macroband diagonal d compares
(L_i,R_{i+d}) for 0<=i<H-d. Process diagonals in bit-reversal order

\[
 \pi_1=[0],\qquad
 \pi_{2m}=[2d:d\in\pi_m]\mathbin{+}[2d+1:d\in\pi_m].
                                                               \tag{1}
\]

Define the half profile P_H(i)=H-1-bitrev_H(i). Give the full network
the one explicit distinct-rank input

\[
 \boxed{L_i=2P_H(i)+1,\qquad R_i=2P_H(i).}        \tag{2}
\]

The actual successful swap count and final values are exactly

\[
 \boxed{T_H=H+\frac H2\log_2H,\qquad
 L_i^{\rm fin}=P_H(i),\quad
 R_i^{\rm fin}=H+P_H(i).}                         \tag{3}
\]

Thus bit reversal has worst-case actual cost Omega(H log H). Both
input halves have relative profile P_H, and both final halves retain
that relative profile. This compatibility holds at every level; the
proof does not splice independent maximizers with incompatible profiles.

## Proof by the even and odd phases

At H=1, the input is L_0=1,R_0=0. Its sole comparator swaps, giving
T_1=1 and the stated output.

Suppose H=2m. The bit-reversal identity is

\[
 P_{2m}(2a)=m+P_m(a),\qquad
 P_{2m}(2a+1)=P_m(a).                             \tag{4}
\]

During the even phase, diagonal 2d compares equal parities and is
exactly two independent size-m triangular networks in order pi_m.
Their inputs are

\[
 (L_{2a},R_{2a})=2m+(2P_m(a)+1,2P_m(a)),\qquad
 (L_{2a+1},R_{2a+1})=(2P_m(a)+1,2P_m(a)).
\]

The first is the smaller input shifted by 2m; the second is an
unshifted copy. By induction their actual cost is 2T_m. Their outputs
at the even/odd boundary are

\[
 \begin{aligned}
 L_{2a}&=2m+P_m(a),& R_{2a}&=3m+P_m(a),\\
 L_{2a+1}&=P_m(a),& R_{2a+1}&=m+P_m(a).
 \end{aligned}                                   \tag{5}
\]

The first odd diagonal is 1, because pi_m begins with 0. Its m
left-even/right-odd pairs compare 2m+P_m(a) with m+P_m(a), so all
swap. Its m-1 left-odd/right-even pairs are already ordered, since
all their left ranks are below m and all right ranks are at least 3m.

After this diagonal all values on left-even positions lie in [m,2m),
and all values on right-odd positions lie in [2m,3m). Thus every
later left-even/right-odd comparison is a no-op, regardless of its
endpoints. Left-odd ranks stay in [0,m), and right-even ranks stay
in [3m,4m), so every comparison of the other cross parity also remains
a no-op. This is a whole-trajectory rank-block argument, not an
assumption that arbitrary odd phases have linear cost.

The odd phase therefore costs exactly m. Its final values are

\[
 L_{2a}=m+P_m(a),\quad L_{2a+1}=P_m(a),\quad
 R_{2a}=3m+P_m(a),\quad R_{2a+1}=2m+P_m(a),
\]

which are precisely P_H and H+P_H by (4). We have proved the closed
actual recurrence

\[
 T_{2m}=2T_m+m,\qquad T_1=1.                    \tag{6}
\]

Solving it gives (3). No optimality at an intermediate size is needed.

## Relation to the three-copy upper and its closure obstruction

The registered general bit-reversal upper gives F(2m)<=3F(m), where
F is worst actual cost over arbitrary inputs. This note's one input
activates two parity copies and exactly m cross comparisons. It does
not claim three maximizing copies are simultaneously realizable at
every scale, or that F(H)=3^k.

The difference matters: finite maximizers can change their half
relative profiles, which prevents a naive repeated three-copy lift.
Here the input profile P_H and the output profile P_H agree by proof,
and the cross phase is explicitly separated into successful first
diagonal and permanently inactive later diagonals. The construction
therefore supplies a valid infinite-family lower despite that separate
maximizer-closure obstruction.

Together with the general upper, the established bit-reversal range is
Omega(H log H) through O(H^{log_2 3}). It remains open here whether
this particular order has an all-input O(H log H) bound. This lower
also says nothing about the minimum over all diagonal orders.

## Verification

`verify_agent_macroband_bitreversal_closed_lower_61.py` constructs (1)--(2)
and executes every actual comparator. It checks the exact even-boundary
values (5), all first-odd successes, every later-odd no-op, the recurrence
counts, and the final/profile closure. All H=1,2,...,512 powers of two
passed. The all-scale statement is the induction above, not a finite
growth fit.
