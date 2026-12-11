# A polynomial density-grid selector approximates the full finite common cone

2026-10-14. Root alone. Analytic logarithmic approximation for STATIC
source inventory on the ACTUAL cyclic residue constraint graph. New
result not Lean-verified. Classical Cayley ball counting, Bernoulli
inequalities and conditional expectations are used without priority
claim. No all-input Shellsort time upper follows.

## Precise scope and algorithm

Fix d>=2,N>=2d and ANY imposed positive full-period gaps E. Its common
integer cone has edges r->r+s_g of cost c_g=floor((g-1)/d)>=0.
This is a translation-invariant directed Cayley graph on Z/dZ. Zero
costs and disconnected components are allowed. Let J* be the EXACT
finite inversion maximum over ALL feasible common sources at length N,
including arbitrarily large heights (380 makes its finite cap complete).

Put q=floor(N/d)>=2, m=ceil(N/d),
t=1+ceil(log2 d). Try the t rational inclusion densities

    p_j=1/(2*2^j), j=0,...,ceil(log2 d).                (1)

For each density calculate the EXACT finite Bernoulli TO-set inventory
expectation with383's compressed joint distance tails. Take the largest
expectation and apply383's conditional-expectation deterministic choice
ONCE at that density. It returns one feasible truncated set-distance
source F and an ordinary rank-compressed input satisfying

    J*/(192t)<=Inv(F)<=J*.                             (2)

The graph distances, expectation calculations, density trials and d
branch choices all take polynomially many arithmetic operations in d;
weights/bit costs depend on log N and the gap data. No exponential
subset or height-grid enumeration is used by this selector. The naive
implementation is still expensive at large periods and does not claim
near-linear practical runtime.

Equation(2) is about the COMPLETE common-cone finite SOURCE optimum.
It is not a claim about arbitrary current states, a chosen word's actual
total cost, or an efficient Shellsort increment construction. It also
does not extend automatically to arbitrary non-Cayley directed graphs.

## The half-cover radius and a common density across many levels

Let B(h)={v:dist(0,v)<h}, with unreachable vertices absent. Let L be
the number of integer h=1,...,q for which b_h=|B(h)|<=d/2.
The b_h are nondecreasing, so these h are precisely1,...,L. This
quantity is computable without iterating q: take the (floor(d/2)+1)th
smallest distance from0 (infinity allowed), then cap its value at q.

At any such h choose B=2^j so that B/2<b_h<=B, with B=1 when b_h=1.
Use p=1/(2B), a=1-p. All balls centered at different residues are
translates. For r<s let k_rs=|B_s(h) minus B_r(h)|. It is at most b_h.
Bernoulli's inequality gives a^b_h>=1/2, and

    1-a^k_rs >= k_rs p a^(k_rs-1)>=k_rs/(4B).

The exact shared-source level formula383 consequently gives

    E |1{H_r>=h}-1{H_s>=h}|
       =2a^b_h(1-a^k_rs)>=k_rs/(4B).                  (3)

Count translations, keeping the SAME set law for every pair:

    sum_(r<s) k_rs = d b_h(d-b_h)/2.                   (4)

Indeed every vertex belongs to exactly b_h translated balls; the
ordered count of membership disagreement is d b_h(d-b_h). Since
all balls have equal size, the two directions of disagreement agree,
giving(4). Thus the level's expected Gini contribution is at least

    d b_h(d-b_h)/(8B)>=d^2/32.                         (5)

Partition the L levels by the at most t dyadic ball-size classes.
ONE class contains at least L/t levels. At its ONE density, all those
levels' contributions are simultaneously present in383's expectation;
all other level contributions are nonnegative. Therefore

    max_(j<t) E G(F_(A,q))>=d^2 L/(32t).               (6)

This is not an illegitimate sum of costs from different densities or
initial inputs. Pigeonhole selects ONE density; its full random vector
is shared over all levels and pairs. The algorithm maximizes the
actual finite expectation across densities, not independently chosen
level contributions.

## Finite endpoint cost and the full capacity comparison

Every candidate's height<=q.382's true finite pair counts give on
the first qd positions

    Inv_(qd)(F)>=(q-1)G(F)/2>=qG(F)/4.

The full N-array contains these inversion pairs. Combining(6) with
deterministic selection gives

    Inv_N(selected)>=q d^2 L/(128t).                  (7)

Now bound the FULL source capacity from the same ball parameter:

If L=0, the zero-cost reachable set has more than d/2 residues. In a
finite group the zero-cost reachable submonoid is a subgroup; any
proper subgroup has size<=d/2. Hence it is the entire group, all cone
heights are equal, and J*=0. Equation(2) is vacuous and valid.

If0<L<q, the ball B(L+1) has more than half the residues and all its
points have path cost<=L. Any two sets of size>d/2 intersect after
translation, so B(L+1)+B(L+1)=Z/dZ. Concatenating directed paths gives
directed diameter D<=2L, even though individual edges need not be
symmetric. Every feasible F has height<=D. Using377/378's safe bound
Inv_N(F)<=mG(F) and G(F)<=binom(d,2)D gives

    J*<=m d^2 L<=3q d^2 L/2.                          (8)

If L=q, connectivity/diameter need not be finite. The physical bound
J*<=N(N-1)/2<=m^2d^2/2<=9q^2d^2/8 suffices. Together with(7),
the loss is at most144t in this case; (8) has loss at most192t.
This proves(2) uniformly for all cones, including zero-cost and
disconnected examples and arbitrarily high original sources.

For N divisible by d the same proof improves192t to128t. Constants
are conservative; the actual algorithm always returns its EXACT
inventory and may do much better than the lower bound.

## Relation to the complete STATIC affine source mechanism

When E is the ENTIRE support's gaps above success threshold M, the
selected source initially holds ALL of them.372 gives its actual
whole-word movement certificate Inv/(2M-1), any order/repetitions.
The same factor192t compares the BEST common-cone certificate with
this polynomial selected certificate at the SAME d,N,M.

If additionally M>=d-1,379's generic numeric-residue source compression
gives

    best generic affine STATIC certificate
       <=384t [selected certificate]+5N.              (9)

Thus this mechanism's superlinear strength can be tested up to a
logarithmic loss by a polynomial source procedure, without factorial
residue-permutation search or exponential subset search. Equation(9)
still allows a logarithmic uncertainty when distinguishing NlogN from
larger polylogarithmic bounds. It does not eliminate M<d-1, period
choice optimization, non-static sources or actual history budgets.

This resolves a specific gap left in383: finite independent density
trials DO have a guarantee for the cyclic translation-invariant cone,
proved here by common ball size and the half-cover relation.383 was
correct not to claim a guarantee for arbitrary directed graphs or a
single fixed density. Its fixed-density degeneration is repaired here
by the density grid, rather than ignored.

## Research boundary and next use

The theorem supplies a complete approximation test for one static
source mechanism. A small selected inventory, via(2), upper-bounds
that source class's CAPACITY by192t times it; this is NOT an algorithm
cost upper. Arrays not initially sorted at the full large support can
have expensive active prefixes and later traffic beyond this mechanism.

For the full main objective, next apply the test to real phase-diverse
supports over suitable periods/thresholds, or prove actual history
fees through a global budget. For the user's secondary uniform-input
average TOTAL NlogN question, Bernoulli SOURCE expectations are not
uniform-input costs; exceptional-input capacity has no automatic
distributional mass. The secondary direction remains open.

## Independent verification scope

The verifier independently enumerates all seed sets for exact density
expectations and all feasible finite heights on bounded cones, rather
than taking the algorithm's source optimum on trust. It checks ball
translation counts, dyadic grouping, half-cover diameter, zero-cost
collapse, physical finite bounds, deterministic selection, all imposed
orders and real whole-word histories. Huge N uses exact finite source
identities without materializing giant arrays. No old optimizer or
laboratory is imported; the new383 algorithm is explicitly reused.

Completed independent audit:72 complete finite-cone cases,5715 ALL
normalized feasible height vectors independently enumerated,5616 full
seed-set probability checks,1485 translated-ball pair counts and126
dyadic level bounds. Thirty-three half-cover diameter cases and nine
zero-cost collapse cases are checked. Two huge-N dense-cone examples
have closed exact capacities with no giant finite arrays materialized.
Three actual whole histories pay401 moves and2020 comparisons over40
passes, with22 inert large passes and366 held-order checks. References
use literal inverse pairs and independent full finite-cap enumeration;
they do not assume the selector's ratio or optimize independent pairs.
