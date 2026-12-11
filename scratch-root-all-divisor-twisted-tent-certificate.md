# All target divisor classes retain the real cross-class old constraints

2026-10-14. Root continues after section354, alone. This removes the
coprime target restriction for the same source family while keeping all
old gaps, including those crossing target divisor classes. It is a
necessary source certificate, not a small actual-cost upper or the final
matching all-word theorem. No Lean verification or priority claim.

## A single global bijection, not unrelated class inputs

Choose an actual target q in ANY positive fixed word Q. Choose a period
d with k=gcd(q,d), D=d/k>=2, and Q0=q/k. Let

    t=-Q0^(-1) mod D, F(u)=min(a u,b(D-u)), f_u=F(tu mod D),
    S=sum_(u<D) f_u, v_(c+ku)=k(D f_u-S), 0<=c<k, 0<=u<D.

Here a,b>=1 are integers and aD>Q0. Initialize X_i=i+v_(i mod d).
Within each residue c mod k, X is a scaled copy of the SAME bijection
i->i+D f_(i mod D)-S. It retains that class and maps all integers
bijectively. The original source is global and has period d, conserved
mean zero and displacement bound Vbar=k aD^2. Later old passes can mix
these classes, so their constraints cannot be dropped or imposed only on
the within-class gaps. The source has to admit the complete old word.

## Exact cross-class gap admission

For any old gap g write g=k z+e, 0<=e<k. A physical residue c advances
its local coordinate u by z if c+e<k, and by z+1 if c+e>=k. If e=0
only the first shift exists; if e>0 both shifts occur. Define

    T_g={t z mod D} if e=0,
    T_g={t z mod D,t(z+1) mod D} if e>0.

The exact minimum physical adjacent g-chain difference over the entire
period is

    min_i (X_(i+g)-X_i)=g-d max_(s in T_g) min(b s,a(D-s)).

This follows from section354's exact tent drop on each of the real source
classes that occurs. Each such class contains all D local residues, so
the extrema are truly attained; no independent mixture of sources is used.
Therefore ALL original keys are g-sorted iff

    floor((g-1)/d)>=min(bs,a(D-s)) for EVERY s in T_g.

In particular a gap not divisible by k contributes TWO directed tests.
It is not an inert connector merely because the target has k chains.
For fixed a,d,q the largest permitted b is the minimum floor(c_g/s) over
all old g and s in T_g with s>0 and c_g<a(D-s); empty minimum means
unbounded. This is an exact full-prefix cap for this synchronized tent
family, not an optimization over every possible input or paid fiber.

## Actual target pairs and finite whole-word lower

Assume all older gaps satisfy these tests and N>=8k aD^2. On this single
finite restriction every old pass is actually inert, whatever its order,
repetition or class-crossing pattern. Its scan comparisons remain paid.
Put L=floor(bD/(a+b)). A target step stays in the same c mod k class
and changes twisted color by -1. For u in0,...,L and h in1,...,u,
the later target partner has color u-h; both are on the ascending side,
with numerical inversion span

    k(aD-Q0)h>0, at most Vbar.

There are k L(L+1)/2 such distinct pairs per global period d. Numeric
roots in[2Vbar,N-Vbar) provide at least N/(2d) copies of each global
numeric residue: N>=8k aD² also implies N>=8d, and the same floor
inequality as section354 holds. Smaller partners stay in the protected
core. The genuine finite target and entire word satisfy

    W_q>=N L(L+1)/(4D), W_Q>=W_q, C_Q>=W_Q.

If b>=a, the uniform floor-corrected lower is ND/32, and ND/16 when
D is even. Thus an O(NP) worst-move bound requires every admitted test
with D>32CP to be destroyed by at least one real earlier gap, provided
N>=8k aD². All gcd atoms k are now included; the relevant price is the
quotient period D rather than the global period d.

If D=1, this synchronized construction is constant and gives no target
inversions; this atom is explicitly zero, not silently counted as a
positive lower. Unsynchronized divisor-class sources, non-tent lifts and
active paid prefixes remain additional geometries to be controlled.
Taking a maximum across source certificates is valid; summing different
atoms or targets requires another common-source proof.

This is a universal arbitrary-fixed-word source interface with honest
cross-class old admission. It does not pay actual prefix fibers when they
are active, prove the balanced candidate's upper, or settle unrestricted
worst-case Shellsort complexity.
