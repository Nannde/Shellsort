# Finite middle sites preserve the constant critical bank

2026-10-19 root positive continuation. This closes the static signed
rank-excess capacity missing in the earlier conservative threshold
note. It does NOT yet pay actual wholeword production or improve the
final worst-case asymptotic bound. No registration or Lean claim.

Use the INTEGER-length critical kernel K, negative set complement of F,
fractional split weights q_h(u), and Q_h from
scratch-joint-history-oct19-critical-frame-capacity.md. Thus for fixed
L and all sufficiently large h,

    K(h)<=-(eta/2)A(h) if h outside F,
    Q_h=sum_u q_h(u)>=c h tau(smoothpart(h)),
    0<=q_h(u)<=3h/(log h)^(2L+3),
    q_h(u)=0 unless h/3<=u<=2h/3 and u,h-u outside F,
    sum_(s in F)1/s<infinity.                        (FM1)

Fix an integer r>=0. A ternary input has labels HIGH, LOW, and at most
r MIDDLE sites. Let D_h^HL count physical distance-h HIGH-to-LOW pairs.
The theorem is a constant upper independent of ambient length:

    sum_h K(h)D_h^HL<=C_r.                          (FM2)

The middle sites retain their original positions. The proof never
deletes or reindexes positions in a physical kernel.

## Pair-dependent fractional splits avoid every middle site

For an actual HIGH-to-LOW endpoint pair (i,i+h), discard from q_h(u)
all split positions u for which site i+u is MIDDLE. At most r terms
are removed. Let Q_(i,h) be the surviving total. By FM1, uniformly in i,

    Q_(i,h)>=Q_h-3r*h/(log h)^(2L+3)>=Q_h/2         (FM3)

for all h above a fixed r-dependent threshold. Every surviving split
site is HIGH or LOW. Thus at least one of the pairs (i,i+u) and
(i+u,i+h) is itself HIGH-to-LOW. Distribute the parent coefficient
p(h)=max(K(h),0) along this true inequality using weights
p(h)q_h(u)/Q_(i,h), rather than adding a fictitious middle defect.

For a fixed negative physical pair (j,j+t), a given h has at most TWO
possible parent endpoint pairs: the one in which it is the left split
edge and the one in which it is the right split edge. Each contribution
is at most 2p(h)q_h(t)/Q_h, by symmetry q_h(h-t)=q_h(t). Therefore its
TOTAL received coefficient is at most

    4 sum_h p(h)q_h(t)/Q_h=o(A(t)).                 (FM4)

The final little-o is the SAME reciprocal-divisor-count argument CF8-
CF10 in the cited integer critical proof; pair-dependent normalization
only introduced the fixed factor2. Balance restricts h to [3t/2,3t].

Choose the constant starting scale so that FM4 is at most eta*A(t)/4.
All summands of processed positive parents are then above that scale.
After absorption into the actual negative coefficients, a true residual
upper remains:

    V_HL<=sum_(h<J_r) p(h)D_h^HL
                   -(eta/4)sum_(h outside F)A(h)D_h^HL. (FM5)

This is an aggregate inequality on the same ternary input. It does not
assign fresh worst inputs to individual parents or receivers.

## A separate count cover survives finite middle sites

For each sufficiently large f in F, choose r+1 split pairs

    u_c+v_c=f, c=1,...,r+1,

with all u_c,v_c DISTINCT, outside F, and globally fresh across every f
and c. The elementary sparse fresh-pair argument succeeds because
#(F intersect[1,t])=polylog(t) and r is fixed. For example choose a
uniform density threshold t/[8(r+1)+8], and enlarge the finite lower
cutoff to cover the endpoint constants in the greedy construction.

For any actual HIGH-to-LOW pair (i,i+f), the r+1 different intermediate
sites i+u_c cannot all be MIDDLE. Choose a nonmiddle one, and then
choose one of its two HIGH-to-LOW child edges. A fixed chosen child
edge determines its parent uniquely: its physical lag was assigned to
only ONE f/c, and its orientation as left or right child was fixed by
that assignment. Distinct lag values for BOTH children were required
for precisely this reason. Thus this is a genuine injection from all
large F-lag HIGH-to-LOW pairs into hole-lag HIGH-to-LOW pairs. Hence

    sum_(f in F,f>=J0_r)D_f^HL<=Z,
    Z=sum_(h outside F)D_h^HL.                      (FM6)

## Quadratic reserve versus the finite short-edge price

Ignore the MIDDLE labels only to define the ordered subsequence of HIGH
and LOW labels, WITHOUT changing physical coordinates of any edge.
Let s be its number of adjacent HIGH-to-LOW transitions. Each such
transition determines a fixed physical cut between its two sites.
Every HIGH-to-LOW edge crosses one of these cuts, and a cut is crossed
by at most h edges of fixed physical distance h. Therefore

    D_h^HL<=h*s.

Also the s HIGH endpoints of these transitions and their s LOW endpoints
give at least s(s+1)/2 distinct HIGH-to-LOW pairs in physical order.
With FM6 the total HIGH-to-LOW inversion count I_HL satisfies

    s(s+1)/2<=I_HL<=C0_r*s+2Z.                     (FM7)

The short positive term in FM5 is at most B_r*s. Since A(h)>=1,

    V_HL<=B_r*s-(eta/4)Z
          <=[B_r+eta*C0_r/8]s-eta*s(s+1)/16
          <=C_r.                                  (FM8)

This proves FM2. The argument is uniform over all placements, labels,
unbalanced populations, and ambient lengths, for the FIXED r. The
constant can grow with r; no growing-r bound is asserted.

## All fixed global-rank-excess hinges now have linear signed banks

For an ordinary rank permutation x and integer r>=0,

    (x_i-x_j-r)_+
      =sum_(tau=0)^(N-r-2)
           1_(x_i>tau+r)1_(x_j<=tau).              (FM9)

Each threshold has exactly r MIDDLE keys, with original global ranks
tau+1,...,tau+r. FM2 therefore gives

    Xi_r(x):=sum_(i<j)K(j-i)(x_i-x_j-r)_+
                  <=C_r*(N-r-1)_+<=C_r N.          (FM10)

This includes the actual global rank excess r=1. It is a DIRECT
same-input proof, not the invalid subtraction of separate upper bounds
for signed span and signed inversion count. It supersedes the weak
conservative estimate in scratch-root-oct19-signed-excess-capacity.md.

Each exact physical-lag hinge is monotone under COMPLETE passes, but
K has both signs. Hence Xi_r may increase as negative lag inventories
are depleted. The common linear initial bank alone does not remove
this production. Foreign-generation inequalities with nonnegative
coefficients cannot simply be multiplied by negative K. The next
required theorem remains a paid signed wholehistory estimate or an
all-N construction with a controlled normalized production bill.
The research and main goal remain ACTIVE beyond this static result.

Fresh pure scratch_root_oct19_finite_middle_split.py checked the new
original-coordinate injection independently:400 ternary inputs, r0
through r4, 70906 large-positive parent edges injected into distinct
globally fresh hole edges;272 nonmiddle local split calibrations. Exit0.
These are local mechanism checks, not a finite validation of the very
large analytic threshold or of unproved wholehistory foreign payments.
