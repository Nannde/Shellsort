# A repunit gap resets the column witness, but not its whole entry class

2026-10-11. Root independent continuation. This is a positive actual-state
escape from the particular affine witness in298, together with an
explicit limit on that escape. It is not a uniform fast sorting algorithm
and has not been Lean-verified.

## 1. Parameters and the new gap

Let r>=3 be odd, R>=2, gcd(R,r)=1, b=r+1, and put

    P=b^R, A=P-1, c=(r-1)/2, q=(P-1)/r.

The binomial formula gives q=R mod r, so gcd(q,r)=1. Moreover
q=1+b+...+b^(R-1) lies strictly between b^(R-1) and b^R and is not a
multiple of r. It lies outside the entire restricted alphabet of298.

Consider its universal odd-r affine witness

    X(i)=i+A(c-(i mod r)),       i in Z.                  (RR1)

This is an r-periodic affine bijection with mean displacement zero.
It is both r-sorted and P-sorted. Restrict it to0,...,N-1 for a finite
input. The new q-pass restores the infinite sequence to the identity,
with inversion density

    lambda=(r^2-1)/6.                                   (RR2)

In contrast, theorem298 charges at least R*lambda per key asymptotically
to every old-alphabet completing word on this SAME original witness.

## 2. Exact restoration and exact move density

Since A=rq, every value X(i) is congruent to its position i modulo q.
The sequence therefore permutes each individual q-chain. On a fixed
q-chain use its integer chain index z and let s be the physical residue
modulo r. Its value-index map is

    z -> z+r(c-s).

As z increases, s advances by q mod r. To count a later inverted pair,
let its later physical residue be s+d without wrap, 1<=d<r-s. A positive
chain lag ell is inverted exactly when

    ell < r*d,     q*ell=d mod r.

Because q is invertible modulo r, there is one nonzero least residue
ell_d in{1,...,r-1}; the allowed lags are ell_d,ell_d+r,...,ell_d+(d-1)r.
There are exactly d. Wrapped residue changes cannot invert. Thus a
token of residue s has exactly

    L_s=(r-1-s)(r-s)/2

later smaller tokens, and R_s=s(s+1)/2 earlier larger tokens.
Its final chain index after insertion is consequently

    z+L_s-R_s=z+r(c-s).

This is precisely its value-index. It proves exact infinite restoration
by finite inversion counts at each token, without an informal infinite
sorting limit. The mean outgoing inversion count over the r residues is
sum_s L_s/r=(r^2-1)/6, proving RR2.

All these inversions have physical span less than

    r(r-1)q=2D,       D=A(r-1)/2.                        (RR3)

Every token has at most D/q earlier larger and at most D/q later smaller
tokens. In a finite restriction these counts only decrease, so its
actual q-pass displacement is at most D physical positions.

## 3. A finite sorting word with an explicit boundary budget

If N is a multiple of r, the finite q-pass costs at most N*lambda:
the finite inversions are a subset of the periodic inversions and
the N starting positions comprise complete residue periods. For general
N the bound (N+r)*lambda suffices.

Any reference output position j in[3D,N-3D) has its infinite preimage
i within D of j. Every inversion needed to compute that token's final
position lies within2D of i, so all such positions lie in the finite
input. Thus the actual finite q-pass output y satisfies

    y_j=j for 3D<=j<N-3D,
    |y_j-j|<=2D for every j.                             (RR4)

The second assertion uses |X(i)-i|<=D and the finite displacement bound
from RR3. If N>=10D, any remaining inversion lies entirely within the
first5D or last5D positions: the middle is identity, the left boundary
has values below5D, the right boundary has values at least N-5D, and
these value ranges do not cross. Hence Inv(y)<=25D^2. If N<10D,
the trivial bound Inv(y)<N^2/2 gives Inv(y)<50D^2. Uniformly,

    W_(q,1)(X|_[0,N)) <= (N+r)*lambda+50D^2.             (RR5)

For N divisible by r, replace N+r by N. The comparison bound adds at
most2N. This is a true chronological two-pass estimate, including its
finite end effects; it is not just a claim about periodic interiors.

For example choose N=r*ceil(P^3/r). Then the boundary term divided by
N*r^2 is O(1/P), so the whole word costs O(Nr^2), uniformly in r,R.
The old alphabet on the same finite source still pays at least
(N-5rP)R*lambda. The improvement ratio grows proportionally to R.

This example can be at the critical growing arity: take odd r tending
to infinity and R=r^2+1. Then gcd(R,r)=1 and
r^2=Theta(log N/loglog N). The new word costs the desired local scale
O(Nlog N/loglog N) ON THIS SOURCE, whereas the old alphabet pays
Omega(N(log N/loglog N)^2). No all-input claim follows.

## 4. The new first pass also has a useful uniform entry bound

There is a distinct uniform statement about its first pass. Suppose any
array is r-sorted and P=rq+1-sorted, with q>=r and gcd(q,r)=1. An inversion
at physical distance ell*q is impossible when ell*q belongs to<r,P>.
Let d=ell*q mod r. For d>0 write ell=a_d+rt, with 1<=a_d<r and
q*a_d=d mod r. The least element of<r,P> in residue d is dP.
Since0<d/q<1,

    ell*q>=dP iff ell>=rd+1 iff t>=d.

The quotient has exactly sum_(d=1)^(r-1)d=r(r-1)/2 positive holes.
Counting possible inversion distances proves

    W_q <= N*r(r-1)/2.                                  (RR6)

If q=1 mod r, a stronger bound follows directly from287. The retained
distance(r+1)q=P+(q-1) belongs to<r,P>, so each q-chain is locally
r/(r+1)-sorted and

    W_q <= floor[N(r^2-1)/6].                            (RR7)

The critical choice R=r²+1 has q=1 mod r. Thus the inexpensive FIRST
pass is uniform on that entry class; the small final residual RR4 is
specific to the original affine witness.

## 5. An explicit nearby source prevents promoting this to a uniform router

Assume additionally q=1 mod r, as in the critical choice above. Consider

    Z(i)=i+(q-1)(c-(i mod r)).                            (RR8)

It is r/q-sorted. It is also P-sorted, since
P-q=(r-1)q+1 is a positive multiple of r. Therefore it belongs to the
SAME r/P-sorted entry class, but the new q-pass is exactly inert on it.
Its final gap1 has sharp asymptotic inversion density

    (q-1)(r^2-1)/(6r),                                  (RR9)

by290 with t=(q-1)/r. Finite restrictions have only the explicit affine
boundary loss from290. For large q, this is much larger than r².

Thus the new gap genuinely destroys the particular multilevel witness
RR1, but a neighboring amplitude RR8 can retain large cost. To extend
the old lower bound, one must control a richer ensemble of amplitudes
through the actual new gaps; to prove an upper bound, one must control
the residual on all entries, not merely show RR1 is gone. The final
arbitrary-word complexity question remains open.
