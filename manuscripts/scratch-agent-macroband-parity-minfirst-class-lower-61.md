# A schedule-class H log H lower beyond the exact bit-reversal list

2026-10-11. Independent analytic extension. The unrestricted minimum over
all macroband orders is still open. Earlier frozen files are unchanged.

For H a power of two, define a class C_H of diagonal orders recursively.
C_1 contains [0]. An order in C_{2m} first lists every even diagonal
in the order [2d:d in sigma], for some sigma in C_m. It then lists
every odd diagonal, with 1 first and the remaining odds in any order.
Thus the odd remainder need not itself follow bit reversal or any
recursive rule. The class has size

\[
 |C_{2m}|=|C_m|(m-1)!.
\]

Every order in C_H has actual worst cost at least

\[
 \boxed{H+\frac H2\log_2H.}
\]

The same input works for the whole class: with
P_H(i)=H-1-bitrev_H(i), set L_i=2P_H(i)+1 and R_i=2P_H(i).
It has exactly that swap count and final halves P_H and H+P_H.

The proof is the closed-profile induction from
`scratch-agent-macroband-bitreversal-closed-lower-61.md`. At H=2m,
the even phase is two shifted/unshifted smaller inputs in sigma,
and the induction applies for every sigma in C_m. Its outputs are
the same four rank blocks as in that note. The first odd diagonal 1
then performs exactly m swaps. Afterward all left-even ranks are
below all right-odd ranks, while all left-odd ranks are below all
right-even ranks. Every remaining odd comparator is consequently
a no-op in any order. The actual recurrence is unchanged:
T(2m)=2T(m)+m, T(1)=1.

This is a class-wide same-input lower, not a sum of stage extrema.
It rules out an O(H) worst-case bound for every order in C_H. It
does not prove an Omega(H log H) lower for arbitrary orders: odd
comparators interspersed through the even prefix can route active
ranks between parity components, and an odd phase beginning above
1 need not incur the stated m toll or preserve the output profile.

In particular the reflected bit-reversal order, even recursive then
odd recursive reversed, lies outside this class for H>=4. At H=8
its exact list [0,4,6,2,3,7,5,1] has a 21-swap actual witness

\[
 [15,4,14,7,12,8,10,1\mid13,3,11,2,6,5,9,0].
\]

That concrete witness exceeds 2H-1=15, rejecting that particular
linear constant for the reflected candidate. It does not reject
an O(H) bound with an unspecified constant, and no rate is inferred
from the finite example. No unrestricted-order lower or linear
worst-order construction has been proved here.
