# Rounded-third anchors: genuine sparse acquisition and its exact depth limit

2026-10-18. New explicit arithmetic family and a proved limitation. This
does not achieve a global improvement. It identifies which rich-profile
interaction cannot be replaced by simple repeated division by three.

Let q=2^J and R=q+1. At each local d=2^j, after the real scaled child,
define A_(d,0)=R and, for t>=1,

    A_(d,t)=(R+n_(d,t)d)/3^t,
    0<=n_(d,t)<3^t,
    R+n_(d,t)d congruent0 mod3^t.                         (RT1)

This is the least integer >=R/3^t in its required residue modulo d.
It is odd because its numerator is odd. It obeys

    R/3^t <= A_(d,t) < R/3^t+d.

Execute the t=1,...,k anchors, skipping semigroup-held ones. The child
has already executed its same k anchors. Since A_(d,t) and A_(d/2,t)
have the same residue modulo d/2 and the same lower threshold R/3^t,

    A_(d,t)>=A_(d/2,t),
    A_(d,t)-A_(d/2,t) is a nonnegative multiple of d/2.

Therefore the actual child supplies 2A_(d,t). Also

    3A_(d,t)=A_(d,t-1)+ell d,       ell>=0,

because both sides have the same residue modulo d and 3A_(d,t) is
above the threshold R/3^(t-1), while A_(d,t-1) was its least permitted
representative. Thus every genuinely new pass has true 2g,3g parents
and is paid by at most N/2 successful shifts. The complete prefix has
at most Jk passes and is fixed independently of its actual input.

However, this sparse family cannot obtain the needed conductor exponent
when k=O(J/log J). At physical stride s=q/d its new gap is

    g=s A_(d,t)=(sR+n_(d,t)q)/3^t.

Consequently 3^k g belongs to the INITIAL semigroup S_0=<q,R>, for
every t<=k and every node. The initial q,R have this property too.
All nonnegative sums retain it, so

    S_final subset S_0/3^k={n>=0:3^k n in S_0}.           (RT2)

For this quotient, consider the residue r modulo q for which
3^k r congruent(q-1)R modulo q; it exists uniquely since 3 is coprime
to q. Any quotient member n in that residue has

    3^k n=a q+b R,       a,b>=0,
    b congruent q-1 modq,

and hence n>=(q-1)R/3^k. Its Apéry representative is at least that
large. Since enlarging a semigroup can only lower conductor, RT2 gives

    c_final >= (q-1)R/3^k-q+1.                           (RT3)

There is a matching scale upper bound up to a harmless additive term.
The physical anchors at t=k have residues 2^v R 3^(-k) modulo q,
v=0,...,J-1. Their binary subset sums cover all residues. Each such
sum has size below

    (q-1)R/3^k + q J.

Therefore

    c_final <= (q-1)R/3^k+qJ-q+1.                        (RT4)

For k=O(J/log J), RT3 is q^(2-o(1)), so this exact anchor family does
not enter the exponent a<sqrt(2) required by the paid bootstrap.
The favorable rounding geometry is insufficient: all generators share
one shallow denominator certificate. Genuine mixed-ray acquisitions
in the more flexible sparse candidate can leave this restricted
quotient, and cannot be silently replaced by these simpler anchors.

The positive target remains an actual deep residue digit box, with all
its small-parent orders paid, or a shared numerical fee proof for the
already closed constant-conductor many-pass windows.
