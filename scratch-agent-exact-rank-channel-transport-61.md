# Exact rank-channel birth/death and external transport identities

These identities hold for an actual finite permutation and its complete
q-sort. They require no initial d-sortedness or retained fine certificate.
They do not establish a packing inequality, a bounded total birth budget,
or a distinct-rank running-time upper. Every site in the formulas is an
actual old, intermediate, or final site of the same finite pass.

## 1. Actual occupation and multiplicity-one net births

Let K_d(i,j)=1{i<j and d divides j-i} on sites [0,N). For a dyadic rank
node J, write L for its lower-rank child and R for its upper-rank child.
Let P_x and P'_x be the actual old and final positions of numerical rank x.
The channel occupation is

    C_J^d = sum_{x in R,y in L} K_d(P_x,P_y).

Each inverted rank pair belongs to exactly one such channel, its rank LCA.
Its net birth indicator is max(K_d(P'_x,P'_y)-K_d(P_x,P_y),0); its net
death indicator is the reverse positive difference. Thus

    C'_J-C_J = B_J-D_J.                               (1)

This is an exact signed birth/death decomposition. Every rank pair is
counted once, with its actual physical order and residue compatibility.
It is a net endpoint decomposition: it does not count every intermediate
birth/death oscillation along insertion swaps.

The routing is physical: P'_x-P_x is a multiple of q for every rank x.
No fresh profile, virtual witness location, or threshold padding is used.

## 2. Whole-pass linear and mixed endpoint terms

Let R_i=1{rank at site i belongs to R}, L_i similarly, and let Delta R,
Delta L be their actual final-minus-initial site vectors. In matrix notation,

    C_J=R^T K_d L,
    Delta C_J=(Delta R)^T K_d L + R^T K_d Delta L
               +(Delta R)^T K_d Delta L.             (2)

The first two terms telescope the two endpoint occupation changes against
the fixed initial opposite field. The mixed term is essential. Expanding
it into the actual rank routes gives one four-corner rectangle per rank
pair x in R,y in L:

    K_d(P'_x,P'_y)-K_d(P'_x,P_y)
      -K_d(P_x,P'_y)+K_d(P_x,P_y).                    (3)

Consequently the endpoint expansion has multiplicity one per rank pair
and four per its physical corners. A hybrid corner can contain the same
site; K_d(i,i)=0 handles that case. Hybrid corners are signed algebraic
terms, not assertions that the hybrid array is itself a permutation.

## 3. The exact three-rank identity for a paid inversion swap

Represent insertion as adjacent q-chain exchanges. At one actual event,
ranks a>b exchange sites u<v=u+q. They are an actual inverted q-pair.
Each initial q-chain inversion pair is exchanged exactly once in the
complete insertion pass; no initial noninversion pair is exchanged.

For any other rank z at actual site w, define

    h_x(w;t)=K_d(t,w) if x>z,
              K_d(w,t) if z>x.

Let ell(x,z) be the dyadic rank LCA. The exact channel change at this event
is

    delta C_J
      = -1{d|q} 1{ell(a,b)=J}
        +sum_{z != a,b} [
          1{ell(a,z)=J}(h_a(w;v)-h_a(w;u))
          +1{ell(b,z)=J}(h_b(w;u)-h_b(w;v)) ].       (4)

The first term is the swapped pair's own death when physically compatible
with the d-chains. All other terms are signed three-rank channels. For a
fixed (a,b;z), at most two rank channels occur, one for each changed
rank pair. Summing (4) over the actual insertion trace is exact.

Let H=ell(a,b). If J is a proper ancestor of H, a,b have the same color
inside J. For every z in its opposite child their two terms cancel, even
with arbitrary physical d-residue compatibility. A node disjoint from H
also cannot change. Therefore

    delta C_J can be nonzero only when J is contained in H.              (5)

A coarse-rank paid swap can export births into finer-rank descendant
channels. It cannot alter the unweighted occupation of its proper
ancestor channels. Only the two rank-to-root paths of a,b can occur,
and (5) removes their common proper ancestors. This bounds the number
of affected rank channels by 2 log_2 P, for padded rank-tree size P.
It does not bound their total external occupation change by a constant.

## 4. Four-rank mixed terms retain nonlocal residue support

At trace event s, put tau_s=e_(u_s+q)-e_(u_s), and

    epsilon_s^R=1{a_s in R}-1{b_s in R},
    epsilon_s^L=1{a_s in L}-1{b_s in L}.

Then Delta R=sum_s epsilon_s^R tau_s, and similarly for L. The mixed
term in (2) expands into signed pairs of actual paid swaps:

    sum_{s,t} epsilon_s^R epsilon_t^L Psi_d,q(u_t-u_s),
    Psi_d,q(D)=2F_d(D)-F_d(D-q)-F_d(D+q),
    F_d(D)=1{D>0 and d divides D}.                   (6)

Each summand is the four-corner support (3) for these two q-neighbor
transports. It can involve four numerical ranks, or fewer if the swaps
share a rank. Formula (6) preserves actual trace locations and signs.

If d|q, Psi vanishes whenever |D|>q: only a physical order-crossing
window survives. If q is a unit modulo d, residue changes give genuinely
nonlocal support. For example with d>=3, q=1 mod d and positive D>q:

    Psi=2 if D=0 mod d,
    Psi=-1 if D=q or -q mod d,
    Psi=0 otherwise,

when the two exceptional residues are distinct. At d=2 the two negative
residues coincide and their contributions add. Hence removing distant
mixed terms merely because the q-neighbor intervals do not intersect
would be incorrect in the retained-fine regime.

The swap-pair expansion can repeat a numerical endpoint pair many times.
For multiplicity-one accounting use the rank-route expansion (3), not a
claim that the trace double sum already has bounded reuse.

## 5. Weighted-span ancestor export and its exact mixed correction

Define site moment vectors R1_i=A_i R_i and L1_i=A_i L_i. The weighted
span in channel J is

    S_J=R1^T K_d L - R^T K_d L1.

Its whole-pass exact change is the fixed-initial-field linear part

    (Delta R1)^T K L + R1^T K Delta L
      -(Delta R)^T K L1 - R^T K Delta L1

plus the mixed correction

    (Delta R1)^T K Delta L - (Delta R)^T K Delta L1.   (7)

Equivalently every actual rank pair's rectangle (3) is multiplied by
its fixed span x-y. Thus (7) is an actual two-endpoint identity, not
threshold layer cake.

For a swap with H properly below J, the two colors do not change but
the first rank moment does. If a,b both belong to J's upper child,

    delta S_J=(a-b) tau^T K_d L.                     (8R)

If both belong to the lower child,

    delta S_J=-(a-b) R^T K_d tau.                    (8L)

These are the ancestor exports that cancel for unweighted counts in (5).
The opposite-child field is its ACTUAL field at that trace event.
Replacing every such field by its initial value telescopes the first
moment transfers, but leaves the mixed correction (7). No sign or small
budget for that remaining correction has been proved here.

## 6. The missing two-color mask is ordered physical support

Let M_J=R+L be the actual site mask of ranks belonging to J, and let
R_r be the number of R-colored sites in physical d-residue r. Then

    C_J=R^T K_d M_J - sum_r binom(R_r,2).             (9)

Indeed L=M_J-R, and R^T K_d R counts every ordered same-color site pair
within a physical d-chain, regardless of its rank order. There are
exactly binom(R_r,2) such pairs in each residue. Thus the rank-child
occupation is a charge correction subtracted from an ORDERED
mask-support transport, rather than a function of the child counts alone.

The complete-pass change in that support term is

    Delta(R^T K M_J)
      =(Delta R)^T K M_J + R^T K Delta M_J
         +(Delta R)^T K Delta M_J.                  (10)

For a global binary threshold the mask is identically one on the physical
array. Its ordered support term reduces to a physical position moment,
with the known physical-residue charge correction. At an internal rank
node M_J has actual holes, and its transport through the pass is essential.
These interval masks are not global threshold bits: sorting numerical
keys can place an interval mask in the middle of a chain. Applying binary
threshold-sort contraction to each internal mask separately would lose
the outside-rank colors and would not describe the actual numeric pass.
Retaining only total rank-child counts or threshold aggregates omits
R^T K M_J and cannot reconstruct it. Equations (9)-(10) locate exactly
the additional physical-support field that a temporal packing argument
would have to control.

In the far range D>q, the comb in (6) is explicitly

    2*1{D=0 mod d}-1{D=q mod d}-1{D=-q mod d}.

This is nonlocal when q is a unit modulo d, while d|q makes it vanish.
A future localization would need genuine physical mask support or a
proved compensation of the comb's zero mode by the charge terms. The
single rank-node count does not itself supply that compensation.

## What has and has not been obtained

Equations (1)-(10) provide exact finite pair occupation, net births/deaths,
three-rank event channels, four-rank mixed support, and the external
ancestor moment term. They give bounded reuse in the rank-route endpoint
formula and exact once-per-inversion multiplicity of paid q-swaps.
They do not give bounded reuse between the exported external channels
and the paid cost. The normalized-kernel large births show that this
last missing estimate cannot be supplied by a uniform all-input O(N)
birth budget for those particular kernels.
