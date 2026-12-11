# Binary Abel action is the exact endpoint-rank gauge; cubic duals transport

2026-10-15. Root alone. Continues433 toward an explicit structured
potential rather than independent stage maxima. Reuses306 marked-rank
fees,287's proved all-arity cubic, and the earlier binary area/Abel
interface. No priority claim for gauge changes or summation by parts.
Not Lean-verified. No global asymptotic improvement is claimed.

## Two real endpoint charges on one whole actual word

Fix a finite LOW set B of physical positions and a marker z not inB.
Q=(g_1,...,g_t) is ANY fixed positive gap word, repetitions/order/vacuous
passes allowed. A finite high tail beyond all relevant sites may be
chosen; it does not affect the LOW/marker trajectory. Let B_j=T_gj B_(j-1)
and z_j be306's exact marked position along these same binary thresholds.

Before one pass g, define

    alpha_g=floor(z/g)-#{u in B:u<z,u congruent z modg},
    beta_g=#{u in B:u>z,u congruent z modg}.

alpha counts that numeric rank's moves as the SMALLER endpoint; beta
counts its moves as the LARGER endpoint. The complete pass may move the
rank both ways, so these are not separately its net displacement.
Set G^-_Q=sum alpha, G^+_Q=sum beta. Summing either on ONE complete
rank revelation path equals the original numeric word's total moves.

## Exact finite gauge, including all binary background evolution

Let J_g(B) be the number of binary inversions inside the g-chains.
If c_r=#LOW in residue r modg, then

    J_g(B)=sum_(u in B) floor(u/g)-sum_r binom(c_r,2).

Adding the marker changes it by

    J_g(B+z)-J_g(B)=floor(z/g)-c_(z modg)=alpha_g-beta_g. (1)

Define the ENTIRE same-word binary action

    A_Q(B)=sum_j J_(g_j)(B_(j-1))=W_binary(Q,B).

The two adjacent threshold orbits differ in the actual marker z_j
at every prefix, hence summing(1) gives the exact WHOLE-word gauge

    G^-_Q(B,z)-G^+_Q(B,z)=A_Q(B+z)-A_Q(B).         (2)

This is not a sum over all thresholds as a move bound. It says the
DIFFERENCE between two per-rank unit charging conventions is an exact
state derivative. A_Q can be large; clipping its derivative or replacing
its two endpoints by independently large values destroys(2).

For a finite ordinary input, the rank path begins empty and ends full,
both with zero binary action, so its derivative telescopes to0 exactly.
On cofinite normalized q-count graphs, adding any full q-row LOW
prefix leaves A_Q invariant, so(2) is a genuine bounded state gauge
for fixed retained parameters. Both endpoint conventions therefore
have the SAME complete-cycle mean prices and finite complete-input
move sums. This does not equate their individual marginal fees.

## An explicit endpoint transport and Abel expression for that gauge

Put m_j=sum_(u in B_j)u. A successful binary exchange moves exactly one
LOW token left by g_j. Thus, with no inequality or moment approximation,

    J_(g_j)(B_(j-1))=(m_(j-1)-m_j)/g_j,
    A_Q(B)=sum_j (m_(j-1)-m_j)/g_j
       =m_0/g_1-m_t/g_t
          +sum_(j=1)^(t-1)(1/g_(j+1)-1/g_j)m_j.  (3)

The first expression is nonnegative; the Abel expression can have
signed interior coefficients when gap order is arbitrary. Its exact
finite meaning is unchanged. Each mass drop is also the sum over
physical cuts of actual LOW-prefix import during that pass. Thus this
gauge is precisely a same-threshold endpoint transport/Abel action,
retaining the WHOLE intermediate binary history.

It cannot be compressed to initial/final endpoints independently of
the word. For B the right half of2h positions, Q_fast=(h,1) has A=h,
while Q_slow=(1) has A=h^2, although both output the same initial LOW
prefix. This familiar half-rotation boundary remains: endpoint mass
AND its actual gap/time weights must both be retained.

## Compatibility with433 retractions and inherited deficits

For actual g acquisition followed by Q,

    A_(gQ)(B)=J_g(B)+A_Q(T_g B).                  (4)

Consequently a larger-endpoint target dual H^+ at price lambda becomes
the smaller-endpoint dual

    H^-=H^++A_Q.

Equation(2) shows their pointwise target deficits are IDENTICAL:

    lambda+grad H^- -G^-_Q
       =lambda+grad H^+ -G^+_Q.                  (5)

Under the SAME actual retraction Phi_g, its inherited deficit D is
therefore identical in both conventions. Acquisition U^-_g-U^+_g is
grad J_g, so their433 signed residual weights differ only by grad J_g.
They have the SAME signed-cycle occupation price eta. If P^+ certifies
the larger-endpoint residual, P^-=P^++J_g certifies the smaller one,
and their combined full-word potentials differ exactly by A_(gQ).
This connects the established structured larger-endpoint potentials
to433's smaller-endpoint actual path machinery without fitting a new
state potential or altering a marginal law.

## A fully explicit all-arity cubic target dual, with retained coordinates

Suppose the target entrance holds k and k+1, k>=2. For its LOW ideal,
let a_i count LOW keys in physical residue i modk. Define

    b_i=k*a_i+i, Z_i=k*b_i-sum_j b_j,
    U2=sum_(d=1)^(k-1) d(k-d) sum_i(b_i-b_(i+d))^2,
    U3=sum_(d=1)^(k-1) (k-2d) sum_i(b_i-b_(i+d))^3,
    Phi_k=-U2/(2k^4)-U3/[12k^4(k+1)]+sum_i Z_i^3/[6(k-1)k^5].

The registered287 all-parameter theorem proves the LARGER-endpoint
edge inequality G^+_1<=(k^2-1)/6+grad Phi_k. No finite enumeration is
substituted for that earlier symbolic proof. Since final ordinary
insertion binary action is

    A_(1)(B)=sum_(u in B)u-|B|(|B|-1)/2=:J_1(B),

the explicit SMALLER-endpoint dual and its EXACT unchanged deficit are

    H^-_k(B)=Phi_k(a)+J_1(B), lambda_k=(k^2-1)/6,
    D_k=lambda_k+grad H^-_k-G^-_1
       =lambda_k+grad Phi_k-G^+_1>=0.             (6)

This can be evaluated on target states expressed in a DIFFERENT old
modulus q. Reconstruct their physical B and count it modulo k; no
independent new-chain input is selected. Prepending a LOW physical
prefix of ANY integer length acts as spatial translation on the k
counts. Phi_k's registered cyclic/spatial invariance and J_1's area
invariance show H^-_k is unaffected. In particular it is a valid gauge
on the old q-normalized graph even when q is not divisible by k.

On any actual complete finite rank path the initial/final H^-_k values
coincide. This retains287's sharp all-N local inversion ceiling. Extra
retained constraints may make lambda_k nonoptimal for the stronger
image, so a433 residual eta formed with this explicit lambda CAN be
negative. Its full price lambda+eta stays exact;433's eta>=0 requires
an OPTIMAL target price and must not be invoked for this coarse cubic.

An independently measured calibration takes source S=<q,q+1>, new
gap k=q-1, and final suffix1. It keeps the old physical modulus q
while evaluating the target dual in k-counts:

| q | explicit lambda_k | signed eta | exact full move price |
|---|---|---|---|
|3|1/2|1/2|1|
|4|4/3|1/6|3/2|
|5|5/2|-1/6|7/3|
|6|4|-5/6|19/6|

These four signed-cycle certificates validate the bridge and the
nonoptimal-target boundary. They do not prove a formula for growing q
or a new global schedule bound. Exact all-parameter validity of the
TARGET cubic comes from287; the all-word endpoint-gauge conversion
comes from(1)--(5), not from extrapolating this table.

## Verification

The new standalone audit uses literal ordinary insertion with both
endpoint rank charges and an independent literal binary insertion.
It checks16114 complete binary Abel histories,51467 numeric marked
gauge identities,8942 actual permutation rank checks/250 full-path
telescopes,250 pullback/prefix invariances,100 same-endpoint/different-
time families,1256 different-modulus cubic prefix invariances,
517 explicit cubic target edge deficits and3572 inherited-deficit/
signed-residual gauge transports. Four complete signed cycle prices
are independently compared in both conventions and against the full
numeric word, and two invalid models are rejected. Frozen old verifier
drivers are not run or modified; the287 theorem is reused as a prior
proved input rather than being silently inferred from finite checks.

## Where this helps, and what it does not prove

The new bridge supplies an actual endpoint/Abel expression for the
otherwise abstract rank-gauge conversion and transports one known
all-arity structured dual into the signed-acquisition interface.
The binary action, its endpoint derivative, and inherited deficits
must remain jointly on the same actual orbit; scalarizing each rank
threshold or discarding signed differences revives the old overcount.

There is still no growing-schedule bound on the cumulative residual
eta_j, no payment for the initial unconstrained/cofinite-acquisition
prefix, no all-divisor-atom Green/Carleson packing theorem, and no
matched unrestricted asymptotic complexity. Computing a finite cycle
mean with this explicit target is a calibration, not a uniform proof.
The uniform-random-INPUT secondary problem is also OPEN; none of these
identities replaces its actual output-fiber distribution by a uniform
law on ideals or on image states. Goal remains ACTIVE.
