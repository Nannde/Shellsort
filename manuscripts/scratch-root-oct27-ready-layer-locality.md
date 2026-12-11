# Shallow ready layers leave a long initial interval unchanged

2026-10-27. This is an exact locality limit for the IR preconditioner,
not a lower bound for general Shellsort words. It explains why the
preconditioner cannot directly supply small ready roots. The separate
minimal-generator diagnostic below is finite evidence only.

## RL1. Locations and values of every staircase jump

Let H=2^h, 1<=k<=h, S0=<H,H+1>, and Sk=T^k(S0), where
T(S)={x>=0:2x,3x in S}. Use the exact IR staircase compiler.
For every d=1,...,k put m=k-d+1 and D=2^d 3^m. Every odd
j in [1,2^d) supplies exactly two jumps:

    t_minus=j/2^d,       f_k(t_minus)=t_minus-1/D,
    t_plus=j/2^d+1/D,    f_k(t_plus)=t_minus.

These are all 2^(k+1)-2 jumps. This follows by induction from IR3:
scaling either period increments d and preserves m, and the new
central pair has d=1,m=k. All plus positions are strictly below1.

Write R=Hj/2^d, an integer. If H>=2*3^k, so rounding a jump up
to the residue grid does not cross a later jump, the actual Apéry
generators requested at these jumps are respectively

    g_minus = R + H ceil((H+1)/D - j/2^d),
    g_plus  = R + (H+1) ceil(H/D).                 (RL1)

In the plus formula the residue is R+ceil(H/D); if that equals H,
the compiler omits it. The minus formula follows by substituting the
jump value in IR2. For the plus formula floor((H+1)j/2^d)=R.

In this resolved-grid case both generators satisfy

    g >= H(H+1)/D >= L_k := H(H+1)/(2*3^k).       (RL2)

For minus use ceil(z)>=z and R=Hj/2^d. For plus use
ceil(H/D)>=H/D and R>=0. Finally D<=2*3^k because
D/(2*3^k)=(2/3)^(d-1)<=1.

The same lower bound holds for every new jump generator even without
the grid-size restriction. Indeed e(t)=t-f_k(t) equals 1/D at each
jump and increases with slope1 between jumps. After the first jump,
e(t)>=1/(2*3^k). Before the first jump f_k(t)=0 and the Apéry minimum
is the original (H+1)r. By IR2 every other Apéry minimum is at least
H(H+1)e(r/H), proving the claimed bound despite any collisions of
rounded jump indices. For completeness, the smallest separation
between distinct jumps is 1/(2*3^k): induction under IR3 halves the
old separations and inserts the central pair at precisely that
distance; the remaining interval to the next jump is larger. Thus
the sufficient resolved-grid condition above is valid.

## RL2. Exact small-gap locality

The exact compiler for Sk uses H,H+1 and the jump generators from
every layer i<=k. Each such generator is at least L_i>=L_k.
Consequently

    Sk intersect [0,L_k) = S0 intersect [0,L_k).   (RL3)

This is equality of actual positive semigroups, including their holes.
Any positive sum involving a new generator is at least L_k; sums
using only H,H+1 belong to S0. The reverse inclusion is automatic.
Fractional bounds cause no rounding ambiguity: only integer x<L_k
is asserted. No claim is made at the boundary x=L_k.

In particular, if g>0 and 3g<L_k, then g is 2/3-ready in Sk if and
only if it was already ready in S0. This statement concerns the entry
state immediately after complete IR preprocessing. Further executed
passes may introduce small generators and change that state.

For k=O(log h), L_k=H^2/h^O(1). Thus for any fixed delta<1 and fixed
A, every g<=H^(1+delta) h^A has 3g<L_k for sufficiently large h.
Shallow complete ready-layer preprocessing alone therefore supplies no
new direct 2/3-ready roots at those physical sizes. It can still help
large odd parents, long helper chains, or earlier acquisitions of
smaller generators. RL3 does not rule out such shared histories.

More generally the membership of every explicitly requested integer
parent y<L_k is unchanged. A kernel whose entire tested membership
set stays below this threshold cannot obtain its first new advantage
from Sk. This observation is about a stated set of tests; it does not
assume that every possible kernel or alternate positive proof stays
below the threshold.

## RL3. What exact finite generator tests establish

`scratch_root_oct27_ready_minimal_generators.py` independently computes
Sk's Apéry table from all multipliers 2^a3^(k-a). For every new jump
minimum g=w[r], it searches all nonzero residues s!=r for

    w[s]+w[(r-s) mod H]=g.

There is no decomposition involving a positive multiple of H because
g is Apéry-minimal. Hence failure to find such a pair proves g is an
irreducible positive element of Sk. Any positive-generator compiler
whose final retained semigroup is exactly Sk and whose start is S0
must actually adjoin each such new irreducible g. This is an algebraic
statement about retained generators. It is not a lower bound on
arbitrary sorting certificates or on ordinary-input comparison costs.

For h=12 and k=1,...,7, the new irreducible counts are exactly
2,6,14,30,62,126,254: every jump candidate is indispensable in these
cases. At h=6,k=4 the count is only15 out of30, and at h=10,k=7 it is
127 out of254. No uniform exponential lower count is inferred.

The companion check also verifies RL1, RL2, and the strict-threshold
membership equality from independently computed exact Apéry tables.
It does not execute old audit mains or infer any full-word rate.
