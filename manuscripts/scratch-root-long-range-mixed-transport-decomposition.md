# The long-range mixed transport kernel cannot be localized by residue counts alone

Root continuation, 2026-10-11. This is an exact kernel identity and a
restricted obstruction to orientation-free counterterms. It is not a
cost lower bound, not a temporal packing theorem, and not a claim that
all transport pairs occur on one retained complete-sort orbit.

Let K_d(i,j)=1{i<j,d divides j-i}. For a rank node J with right/left
children, let R,L be site indicator vectors. Its cross-child inversion
count is C_J=R^T K_d L. If a whole complete pass changes these vectors
by Delta R,Delta L, then

    C_J(new)-C_J(old)
      = Delta R^T K_d L + R^T K_d Delta L
        + Delta R^T K_d Delta L.

For two q-neighbor transport vectors tau_u=e_(u+q)-e_u and
 tau_v=e_(v+q)-e_v, put D=v-u. Their mixed coefficient is

    tau_u^T K_d tau_v = Psi_(d,q)(D)
      =2F_d(D)-F_d(D-q)-F_d(D+q),
    F_d(D)=1{D>0,d divides D}.

This four-corner identity retains both physical locations. Each actual
rank pair belongs to exactly one LCA channel; the expansion does not
license independent reuse of its corners across time.

## Exact periodic and oriented decomposition

Set B_d(D)=1{d divides D}, A_d(D)=sgn(D) B_d(D), and delta(D)=1{D=0}.
Then F_d=(B_d+A_d-delta)/2. Define

    Gamma(D)=2B_d(D)-B_d(D-q)-B_d(D+q),
    Xi(D)=2A_d(D)-A_d(D-q)-A_d(D+q),
    E(D)=2delta(D)-delta(D-q)-delta(D+q).

Exactly,

    Psi(D)=(Gamma(D)+Xi(D)-E(D))/2.

Gamma is periodic modulo d and has zero mean over that residue cycle.
It is the residue-cycle discrete Laplacian of the point mass at zero,
with displacement q. It is not a nonzero Fourier zero mode.
E is supported only at D=0,+q,-q. For |D|>q,

    Xi(D)=sgn(D) Gamma(D),
    Psi(D)=Gamma(D) if D>q, and Psi(D)=0 if D<-q.

Thus subtracting the symmetric periodic residue part Gamma/2 leaves
sgn(D) Gamma/2 at arbitrarily large separations. That leftover is
orientation-sensitive. It cannot be dismissed as a local boundary term.

Gamma is identically zero precisely when d divides q. Indeed if q is
zero modulo d the three periodic terms agree. If q is nonzero modulo d,
Gamma(0)=2. Therefore d divides q gives genuinely compact support for
Psi, whereas incompatible transport has a nonlocal periodic component.
This includes d=2 and odd q: the two shifted residues coincide, giving
2 at residue zero and -2 at residue one rather than cancellation.

## Why an orientation-free residue correction cannot localize it

Suppose a correction contributes a kernel Z(D mod d), depending only on
residue counts, and require Psi(D)-Z(D mod d)=0 for every |D|>q. Choose
any residue rho with Gamma(rho)!=0 and arbitrarily large positive and
negative D in that same residue class. Positive D requires
Z(rho)=Gamma(rho); negative D requires Z(rho)=0. This is impossible.

The same conclusion holds for an arbitrary residue-pair matrix rather
than a difference-only kernel: keep both source residues fixed and
reverse their distant physical order by adding or subtracting a large
multiple of d. The residue data are unchanged but the oriented mixed
coefficient changes. A purely residue-count bilinear counterterm cannot
localize every transport interaction when d does not divide q.

The claim concerns the mixed-kernel algebra. It does not rule out prefix
charge fields that retain physical order, a correction depending on the
actual trajectory, or cancellation after summing a specially constrained
orbit. Retained p/h sortedness may constrain realized transports; that
additional temporal work is not done here.

## The missing support in the binary charge formula

Let M_J=R+L be membership in J. Since pairs of right-child tokens have
no preferred rank endpoint, R^T K_d R=sum_r binom(R_r,2). Therefore

    C_J=R^T K_d M_J - sum_r binom(R_r,2).

For a binary threshold on the entire array M_J is the constant one
vector. The first term becomes a physical-position moment, and the
second term is the familiar residue-count square. Inside a proper rank
node, membership is a moving, nonmonotone mask. The ordered support
term R^T K_d M_J remains a joint spatial state. Three cumulative charge
rows do not reconstruct it, as the registered section-251 collision
already demonstrates.

The next quantitative problem is a bound on these oriented support
transports and on regenerated residue eligibility episodes along one
actual full prefix. This note supplies no such bound.
