# Actual gap sorts retract rank graphs and transport paid suffix slack

2026-10-15. Root alone. Continues430--432 toward a SAME-input acquisition
plus residual bound. Uses306's actual marked-rank fees and classical
cycle/potential duality, not a new global complexity theorem. No priority
claim for graph retractions, cocycles, or potential composition. Not
Lean-verified. The unrestricted matching goal remains OPEN.

## Keep one physical modulus while the retained image changes

Let S=<A> be a fixed cofinite retained semigroup, with a retained modulus
q inS. The implementation starts with q=minA; the theorem may keep this
OLD modulus even when a new gap g<q becomes retained. Let V_S(q) be
normalized q-chain low-count ideals, with edges from a to norm(a+e_r).
Let S'=<S,g>. Its graph in the SAME modulus is the INDUCED subgraph
V_(S')(q) subset V_S(q): just add the exact g-order inequalities.

For a state a, write B(a)={r+qk:k<a_r}, and let T_g be the actual
complete binary gap sort. Since q-order is preserved, T_g B(a)=B(b)
for a q-count vector b. Set

    ell_g(a)=min b,
    phi_g(a)=b-ell_g(a)*1.                        (1)

Adding c to every input count prepends cq LOW keys and translates the
same actual tail process. Consequently T_g B(a+c*1)=T_g B(a)+cq in
the translated-tail sense, with its cq LOW prefix restored; the output
counts are b+c*1. This is exact finite binary sorting, not a periodic
approximation or output-distribution assertion.

For an input edge e=(a,r) with actual marked rank at z=r+q*a_r, its
postpass site is

    z'=z mod g+g*#{u in B(a):u congruent z mod g}.

This is exactly the next slot of color s=z' modq in the output q-count
ideal. Thus e maps to the genuine edge

    Phi_g(e)=(phi_g(a),s,phi_g(next a)).           (2)

Its endpoints follow by applying the same T_g to the two adjacent rank
threshold sets; the normalized common offset is not discarded from the
marker equation. phi_g is a graph homomorphism. It is a RETRACTION:
states and edges already in V_(S')(q) are fixed, because their binary
ideals are already g-sorted. Surjectivity and the fixed section therefore
hold for edges as well as vertices. A new gap below q does not require
an invalid change of old-chain coordinates.

An actual N-key input rank path is carried to the rank path of its
ACTUAL numeric g-sorted output, with the SAME rank labels. Initial0
and final e^(N modq) are fixed. This is not a selection of a cheaper
independent output or a reset to a uniform law on the new image.

## Exact paid cost composition on every edge and every finite input

Let U_g(e)>=0 be the smaller-endpoint move fee of the actual g-pass,
as in306. For ANY fixed suffix Q, let G_(S',Q) be its whole-word edge
fee on the stronger retained graph. Tracking the same marked rank
through g and then Q gives the EXACT identity

    G_(S,gQ)(e)=U_g(e)+G_(S',Q)(Phi_g(e)).        (3)

No maximum or expectation occurs in(3). Summing on any genuine initial
rank path proves the complete same-input acquisition-plus-residual
identity. Subsequent gap retractions compose in ACTUAL word order:
phi_(h after g)=phi_h after phi_g, with common LOW-prefix offsets
accumulated, and edge costs add after the corresponding pullbacks.
The resulting maps may differ if gap order is reversed even when the
eventual retained semigroup is the same.

The geometry/homomorphism identities also hold on the infinite ideal
graph before gcd1 constraints are acquired. Finiteness and the cycle-
price guarantees below require the cofinite hypothesis. No finite
uniform price is asserted for an infinite graph merely by this map.

## Acquisition is paid against the SAME output path's dual slack

Take any feasible suffix price lambda and real target state function H
satisfying EVERY target edge inequality

    G_Q(f)<=lambda+H(head f)-H(tail f).

Define the NONNEGATIVE target deficit

    D_Q(f)=lambda+H(head f)-H(tail f)-G_Q(f)>=0,

and the SIGNED source credit weight

    R_g,Q(e)=U_g(e)-D_Q(Phi_g(e)).                (4)

Then(3) gives, on every actual edge,

    G_gQ(e)=lambda+H(phi_g(head e))-H(phi_g(tail e))+R_g,Q(e). (5)

Unlike an independently maximized acquisition price, R charges the
acquisition after deducting the deficit of the output edge ACTUALLY
visited by that rank. Individual R values may be negative and must not
be clipped, independently maximized, or replaced by a static reservoir.
The deficit is not an unproved lower bound on future savings; it is
the EXACT remainder of a verified suffix dual inequality.

Let eta be the maximum cycle mean of the signed weights R on the
source graph. Gauge differences cancel on every mapped closed walk,
so the exact complete-suffix cycle price is

    rho_(S,gQ)=lambda+eta.                        (6)

This holds for any feasible lambda,H, not only an optimal target dual.
Changing H adds a source coboundary to R and cannot change eta. Changing
lambda by c subtracts c from each R and eta, leaving lambda+eta fixed.

If P is a source dual with R<=eta+P(head)-P(tail), the combined function

    K(a)=H(phi_g(a))+P(a)

certifies EVERY full edge at price lambda+eta. This supplies a checkable
sufficient common-history potential, not just a necessary cycle test.
The new safe algorithm returns the separate and combined rational
certificates, a tight signed cycle and all signed edge weights.

## Bounds, finite lengths and comparison accounting

If lambda=rho_(S',Q) is the optimal target price, retraction supplies
a fixed copy of every target critical cycle in the source, with U=0
and zero total D. Thus eta>=0. Also R<=U pointwise, so

    0<=eta<=rho_(S,g),
    rho_(S',Q)<=rho_(S,gQ)
                <=rho_(S',Q)+rho_(S,g).          (7)

The lower bound here compares the complete gQ with Q on a STRICTER
entrance, not gQ with Q on the original entrance. It does NOT contradict
an acquisition that reduces original-entry complete cost.

For EVERY actual finite input path gamma of length N, without discarding
its boundary,

 W_gQ(x)=lambda*N+H(phi_g(end gamma))-H(phi_g(start gamma))
                                +sum_(e in gamma)R_g,Q(e). (8)

Together with430's terminal phase or largest-key padding,

    M_W(gQ,N)<=(lambda+eta)*q*ceil(N/q),
    M_C(gQ,N)<=M_W(gQ,N)+(|Q|+1)N.               (9)

Exact finite comparisons still require the capped absolute-prefix
coordinate430 or the actual per-pass record terms. They are not included
in the translation-invariant move cocycle(3). For fixed S,g,Q their
comparison leading coefficient is lambda+eta+|Q|+1. Relative to Q on
the stronger entrance, the increment is eta+1, not eta; the mandatory
new-pass comparison price is retained. For growing parameters the
finite-N formula/bound must be used, with paid prefix acquisition.

## A certified cancellation, and a same-image order distinction

For S=<4,5>, new g=6, Q=(3,1), the source graph has56 states and the
same-modulus target has36. Independent exact certificates give

    rho_(S,6)=1/2,
    lambda=rho_(<4,5,6>,(3,1))=6/5,
    eta=1/20,
    rho_(S,(6,3,1))=5/4.                         (10)

The independent stage ceiling1/2+6/5=17/10 is valid but loose. The
signed residual has scaled edges from-8 to5 when the target dual has
denominator5. An attaining source4-cycle has acquisition fee1, actual
suffix fee4 and inherited deficit4/5, leaving signed residual fee1/5,
or mean1/20. It is ONE admissible closed rank path, not a mixture of
two separately maximizing trajectories. Most of the coarse acquisition
ceiling cannot be simultaneously combined with a tight suffix path.

An even sharper calibration has g=11,Q=(3,1): acquisition price is
positive, yet the optimal inherited residual eta is0 and the complete
move price remains3/2, equal to the suffix price on the stronger entrance. This does not
make its scan/comparison cost zero.

The words(6,3,1) and(3,6,1) produce the SAME final retained image but
have certified complete move prices5/4 and3/2 on the original4/5 entry.
Their prefix maps/cost pullbacks preserve actual order; replacing them
by just the final semigroup would erase this distinction. A min retained
gap change is handled in old modulus: adding3 to4/5 yields16 target
states in modulus4, not a free relabeling of independent3-chains.

## A whole-word chain rule without independently attained stage prices

For a fixed word(g_1,...,g_t), let S_j=<S,g_1,...,g_j> and let rho_j
be the whole remaining suffix's cycle price on S_j. Keep one old q
through all induced graphs. In particular rho_t=0. At each step the
preceding retraction and an optimal target suffix dual give

    rho_(j-1)=rho_j+eta_j,
    0<=eta_j<=rho_(S_(j-1),g_j),
    rho_0=sum_(j=1)^t eta_j.                     (11)

Each eta_j is a signed acquisition-minus-INHERITED-deficit occupation
price, measured on its actual source graph. It is not the isolated
maximum cost of g_j. A redundant already retained gap has eta_j=0,
while its comparison scan remains. Choosing the residual source dual
backward, H_(j-1)=H_j after phi_(g_j)+P_j, supplies a jointly valid
complete-word potential at the coefficient in(11). This is an exact
finite conditional chain rule and sufficient proof interface; computing
the eta_j using complete suffix oracles is not itself a uniform bound.

For fixed parameters the comparison leading coefficient is therefore
t+sum_j eta_j, with the exact finite record boundary still as in430.
To improve the final asymptotic result one must bound this accumulation
and the deterministic pass overhead on a growing family, rather than
replace eta_j by isolated acquisition prices and lose the same-path
deficits. No such growing-family estimate is proved here.

## Verification and scope of remaining global obligation

The independent new audit remeasures767 target and1544 source whole-word
edge costs by literal numeric insertion,3088 translated marker checks,
14 full-price/credit bounds,14 signed-cycle combined dual attainments,
14 feasible target gauge/price changes,131640 actual rank-path image
checks and15671 complete finite signed telescopes,621 two-pass map/
common-offset compositions and4 explicit UNKNOWN resource limits.
Five complete backward whole-word chain rules are also checked,
including a redundant first gap and a repeated terminal1.
Cases include gaps below the old modulus, gap1, redundant/repeated
gaps, empty suffix and already sorted q=1. Frozen prior drivers are
not run or modified. The14 complete prices are calibrated examples,
not an extrapolation to all growing gap families.

The finite retraction/credit theorem connects acquisition to output
traffic on the same path and gives a concrete potential-composition
interface. It does not yet bound eta uniformly along a growing gap
schedule. Defining eta by a full finite cycle oracle is not an asymptotic
solution; useful progress toward the main goal requires structural
control of these signed occupations over scales/all divisor atoms,
including the initial prefix before cofinite constraints are available.
Moving from scalar rank-graph duals to the existing endpoint Green/
transport and Abel--Carleson fields must preserve(5)/(8), rather than
sum independently attained maxima or discard negative signed credits.

The conditional optimal coefficients431 and scale obstruction432 stay
in force. The uniform-random-INPUT secondary question is not a uniform
measure on graph paths or on the target image, and is not solved here.
Main and secondary remain ACTIVE/OPEN; no final matching claim.
