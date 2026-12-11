# Exact finite inversion inventory for non-triangle integer-cone sources

2026-10-14. Root working alone. Analytic finite source/payment bridge;
not Lean-verified. Uses332's classical difference-constraint cone,
affine inversion length, and372's classical held-order preservation.
No matching universal bound, no novelty claim for those ingredients.

## Full integer cone, with no triangle assumption

Take period d>=2 and ANY integer vector F=(F_0,...,F_(d-1)), and put

    S_F=sum_r F_r, v_r=dF_r-S_F,
    X_i=i+v_(i mod d), 0<=i<N.                         (1)

The keys are distinct: X_i modulo d equals i-S_F modulo d, and
indices with the same residue have strictly increasing keys. Compress
ranks once to make an ordinary finite input x. All comparisons,
inversions and standard insertion histories are preserved.

Choose ANY physical success threshold M>=1 and let E be the ENTIRE
support's gaps>M, irrespective of order. As in332, simultaneous
infinite g-sortedness is exactly

    F_r-F_(r+g mod d)<=c_g=floor((g-1)/d),
    every r and EVERY g in E.                          (2)

Using these full-period constraints is sufficient for every finite
arc; it is not claimed necessary when g is so near N that some
residue arcs are absent. The construction retains all larger gaps,
including ones occurring after an active small pass.

Define the single-source Gini inventory and height

    G(F)=sum_(r<s) |F_r-F_s|,
    H=max_r F_r-min_r F_r.

This is ONE simultaneous vector, not a sum of separately attainable
pair ceilings. Translation of all F values changes neither X nor G.
If F sorted as f_(0)<=...<=f_(d-1), then

    G(F)=sum_r (2r-d+1) f_(r).                          (3)

Thus it can be computed in O(d log d) without enumerating residue
pairs, even when F was built by a large directed shortest-path search.

## Exact finite boundary formula for whole periods

Suppose N=qd with integer q>=H. For r<s write Delta=F_r-F_s.
If Delta>0, a high-residue root at period a has partners at residue s
in periods a+k, k=0,...,Delta-1. The number of finite inversion pairs
is sum_k(q-k)=qDelta-Delta(Delta-1)/2. If Delta<0, the higher root is
at residue s, with partners at residue r in periods a+k, k=1,...,-Delta;
the count is q(-Delta)-(-Delta)(-Delta+1)/2. At Delta0 there are none.
The q>=H condition pays ALL partner truncation endpoints exactly.

Consequently the literal finite inversion count is

    Inv(x)=q G(F)-B(F),
    B(F)=1/2 [ d sum_r F_r^2-(sum_r F_r)^2
                      -sum_r(d-1-2r)F_r ].             (4)

For each r<s its correction is Delta(Delta-1)/2, so B is a
nonnegative integer. The squared term is sum_(r<s)(F_r-F_s)^2,
and the signed term is sum_(r<s)(F_r-F_s). These are actual finite
boundary costs, not an infinite periodic density substituted for a
finite input. The formula is valid at q=H, including H=0.

Both G and B are computed in O(d log d) arithmetic operations (integer
bit costs separate). Residue ordering matters in B, even though it
does not affect G. For example F=(0,2) and F=(2,0) have the same G=2,
but B=3 and B=1 respectively. Their finite inversions differ by2 at
the same N; boundary ordering must not be erased.

For arbitrary N=qd+b,0<=b<d, a safe single-source bound is

    (q-H)_+ G(F) <= Inv(x) <=ceil(N/d) G(F).            (5)

For the lower, roots in periods a=0,...,q-H-1 have all their delta
partners inside the q complete periods. The upper gives each larger
residue root at most its full infinite-period partners. Both include
the last incomplete period and make no assumption on q>=H.

## True whole-word payment for ANY order and repetition

If F meets(2), ALL E orders hold initially on x and are preserved at
every completed pass. Actual larger passes have zero moves, and ALL
successful shifts have gap<=M. The full legal word sorts x, so

    W_Q(x)>=Inv(x)/(2M-1).                             (6)

Insert(4) for an exact whole-period finite lower, or(5) otherwise.
All early/active prefix costs are paid, and repetitions do not evade
it. Actual comparisons are>=W and independently>=sum_(passes)(N-g);
these two lower bounds may be compared by MAX, but they have NOT
been proved additive. The finite source formula gives inversion
inventory, not the exact full-word move cost.

For worstW<=NU, EVERY legal cone source at q>=H must satisfy

    qG(F)-B(F)<=NU(2M-1).                              (7)

At M=d-1 and q much larger than H, this necessary condition restricts
G(F)/d^2 to O(U). A mere bound on the maximum individual difference
or cone diameter is not enough to decide this shared inventory.

## Exact layer cuts expose simultaneous compatibility

After an integer translation assume minF=0. For a=1,...,H let
A_a={r:F_r>=a}. Then

    G(F)=sum_(a=1)^H |A_a|(d-|A_a|).                   (8)

The cuts form ONE nested chain. A generator constraint
F_r-F_(r+s)<=c means that if r belongs to A_a, then r+s belongs to
A_(a-c) whenever a>c. This is the exact cross-level compatibility
that independent maxima of cut sizes or pair distances would lose.
Summing different maximizers of the cuts in(8) is invalid unless the
nested chain and these shifted inclusions are constructed together.

There is also a useful source-class upper gate. Take any subset of
constraints (s_l,c_l) with nonnegative weights alpha_l, and suppose
EVERY residue cut A satisfies the directed expansion condition

    sum_l alpha_l |{r in A:r+s_l not in A}|
           >=kappa |A|(d-|A|)/d, kappa>0.              (9)

Coarea along the SAME levels gives
sum_l alpha_l sum_r(F_r-F_(r+s_l))_+ >=kappa G(F)/d.
The constraints bound the left side by d sum_l alpha_l c_l. Hence

    G(F)<=d^2 sum_l alpha_l c_l/kappa                 (10)

for EVERY source in the cone. This is an upper on initial inventory
within THIS source class. It is not an upper on arbitrary sorting
history, successful traffic, or all inputs. Static source expansion
may be useful for eliminating witnesses, but it cannot be charged as
an unproved dynamic potential.

## What directed shortest-path sources do and do not optimize

As in332, graph edges r->r+s_g of cost c_g give exact pair ceilings;
if strongly connected, F_r=dist(r,0) is one valid simultaneous source.
Cayley translation invariance implies every other single-center
distance vector is merely a cyclic shift. Thus all centers have the
SAME G(F) and height, though their finite boundary term B can differ.
Changing the center cannot improve the leading shared inventory.

No assertion is made that distance-to-one-center maximizes G over
all cone vectors. Multi-center distances, other feasible lifts and
other residue maps can be stronger. If the graph has disconnected
components, relative constants are unbounded in the infinite cone;
do not silently use an arbitrary cap to claim a complete search.

The source maximum admits a classical transport formulation when the
graph is strongly connected. Fix F_0=0 and let sigma be any ordering
of the d vertices. Assign w_(sigma(r))=2r-d+1. Rearrangement gives
G(F)=max_sigma sum_v w_v F_v. For fixed sigma, maximizing this linear
functional under the difference constraints is the dual of minimum
nonnegative directed edge flow with divergence w and cost sum c_e f_e.
The equality is standard finite linear-program duality; incidence
integrality gives an integer maximizing F for integer data. Therefore
max_cone G equals the MAX over all sigma of these min-flow values.
This is an exact compatibility formulation, not an efficient optimizer:
it still has d! possible orderings. Dropping that maximum or using
independently optimal pair flows would change the problem.

## Bounded non-triangle diagnosis after376

An UNREGISTERED standalone laboratory reads one saved376 support DATA,
at N=256^6, and constructs ONE distance-to-zero source at each of nine
selected periods. It imports no old constructor or verifier. It uses
(4)/(5) to compute real finite source lower bounds, with all larger
support constraints checked exactly. The saved support was checked
only at selected periods in376 and is not called an independently
all-period certified realization of its existence theorem.

At d=65536, height15 but G/d^2 about1.0544, source movement lower
about0.5272N. At d=131072, height2002 and G/d^2 about125.8685, giving
about62.9349N. This exposes the dependence on the true support and
period; neither number is a universal optimum or all-N exponent.
The second source has a much smaller relevant height than376's
excluded T=16777216, so it does not contradict376's amplitude claim.
Different periods still supply different initial inputs; only MAX
their lower bounds, never SUM. Leading inventory now has an exact
measurement even for non-triangle sources.

## Scope for the main and secondary goals

The main task still requires a universal matching lower or an all-input
constructive budget across rich supports. This bridge avoids searching
only characters and gives an exact finite accounting for a broad cone,
but it does not optimize all lifts or cover every possible input.
For the secondary uniform-input average O(NlogN) question, these
sources are exceptional inputs. The Gini lower is not an expectation
lower; distributional mass or a true expectation argument is needed.

The independent verifier checks exact finite inversion formula/bounds,
rank compression and actual sortedness, nested-cut compatibility and
coarea, directed distance sources and translation invariance, and
full insertion histories with permanently inert large passes. Its
finite checks supplement the unbounded analytic identities.

Completed independent run:4080 exact whole-period inventory identities,
12736 arbitrary-length bounds,1360 nested-cut checks and7052 coarea
checks. On134 feasible small cone sources,198 ordered linear objectives
match independent integer transport optimization;20 center shifts have
identical leading Gini inventory. Three genuine full finite histories
paid5191155 moves and5579579 comparisons over36 passes, with15 inert
large passes and144 held-order checkpoint checks. These finite tests
supplement the analytic formulas/standard transport duality; they do
not optimize the astronomical support or prove arbitrary-input costs.
