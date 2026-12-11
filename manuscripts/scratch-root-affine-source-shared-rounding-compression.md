# Shared rounding compresses every large-order affine source to an integer cone

2026-10-14. Root alone. Analytic comparison of simultaneous STATIC
source inventories, not a trajectory simulation or a final complexity
bound. Uses377/378 finite counting and372 held-order payment. Common
randomized rounding and concave pair counts are classical tools; no
priority claim. New results not Lean-verified.

## Full large-gap constraints and the chosen contraction

Let d>=2, N>=d, and let E be ANY set of full-period held gaps g>=d
(g<N for an actual finite word). Consider a generic affine source

    Y_(ad+r)=ad+p_r+dL_r,
    V_r=(Y_r-r)/d=L_r+(p_r-r)/d,

where p permutes0,...,d-1 and L is integral. Assume Y_(i+g)>Y_i
for ALL i in Z and ALL g in E. These are378's exact full-period
constraints, not merely the arcs present in a short finite array.
Writing s=(r+g) mod d, held orders give

    V_r-V_s < g/d.                                     (1)

Choose any0<lambda<=1 such that, for EVERY g in E not divisible by d,

    lambda g/d <= c_g=floor((g-1)/d).                   (2)

Since all such g>=d+1 have c_g>=1 and g/d<c_g+1, lambda=1/2 ALWAYS
works. An exact useful choice is min(1,min_g d c_g/g), omitting exact
d-multiples; the empty minimum is1. This choice is at least1/2.
If all positive allowances are>=C, the simpler lambda=C/(C+1) works.
These options improve constants when the smaller large-gap constraints
are absent. Gaps<d with zero allowance do NOT satisfy this positive
contraction argument and cannot be dropped for free.

For one shared theta in[0,1), define

    F_r(theta)=floor(lambda V_r+theta),
    X_i(theta)=i+dF_(i mod d)(theta)-sum_r F_r(theta).    (3)

All raw keys are distinct and compress ranks once. Monotone rounding
satisfies F_r-F_s<=ceil(lambda(V_r-V_s)). By(1)-(2) this is<=c_g
for every nonmultiple gap. Multiples of d are automatic. Thus EVERY
theta gives an integer-cone source held at EXACTLY the same imposed
large-gap orders E. No different theta is selected per gap or residue.

## Shared leading inventory is retained

For any real a,b and uniform shared theta,

    E_theta |floor(a+theta)-floor(b+theta)|=|a-b|.       (4)

This follows from monotonicity: the signed integer difference has the
same sign as a-b, and each individual rounded value has expectation
its real argument. Consequently

    E_theta G(F(theta))=lambda sum_(r<s)|V_r-V_s|.       (5)

Let A(p,L)=sum_(r<s)|z_(r,s)| be378's affine inversion inventory,
z=L_s-L_r-1{p_s<p_r}. Since z=floor((s-r)/d+V_s-V_r),

    ||z|-|V_s-V_r||<=1,
    A(p,L)<=G(V)+C_d, C_d=binom(d,2).

There is therefore ONE theta with

    G(F(theta))>=lambda(A(p,L)-C_d).                   (6)

This is a common source, not a sum of separately maximal pairs.
At most d distinct rounding breakpoints occur in theta; on[0,1) they
give at most d+1 literal vectors. If both endpoint intervals occur,
their vectors differ by a common integer translation and represent
the same source. Thus there are at most d distinct sources. The
existence can be implemented by inspecting those vectors rather than
an input-dependent gap choice.
The theta maximizing G need not maximize the finite inversion count;
use the correct objective in the next theorem.

## Exact finite comparison: all lift heights, including truncation

For integer q>=0 define the continuous piecewise-linear function P_q
by its nonnegative integer values

    P_q(a)=sum_(k=0)^(a-1)(q-k)_+,

interpolating linearly between them. It is nondecreasing, concave,
q-Lipschitz, and vanishes at0. For a physical residue pair r<s at
N=qd,378's exact pair count is bounded ABOVE by P_q(|z|). For the
common source(3),377/378's all-length pair count is bounded BELOW by
P_q(|F_r-F_s|)-q, regardless of lift magnitude. This follows from
the two possible orientations: forward offsets begin at0, backward
offsets begin at1; their difference is at mostq. Truncation remains
in P_q, so no range or height margin is required.

The shared-rounding difference magnitude is either floor(a) or ceil(a)
with the corresponding interpolation probabilities, for
a=lambda|V_r-V_s|. Thus

    E P_q(|F_r-F_s|)=P_q(lambda|V_r-V_s|)
                   >=lambda P_q(|V_r-V_s|)
                   >=lambda P_q(|z|)-lambda q.

It follows, summing pairs of this ONE shared random vector, that

    E Inv(X(theta)|_[0,N))
           >=lambda Inv(Y|_[0,N))-(1+lambda)q C_d.      (7)

Rank compression preserves these actual finite inversions. In
particular for lambda=1/2 there exists ONE deterministic theta with

    Inv(Y|_[0,N)) <=2 Inv(X(theta)|_[0,N))+3q C_d.       (8)

This holds for ALL q, even when heights exceed q. It is not obtained
by ignoring the squared boundary in377 or assuming its margin holds.

For arbitrary N=qd+b, put m=ceil(N/d). Each residue occurs m or m-1
times.378's pair count is at most P_m(|z|). The common-source pair
count is at least P_m(|F_r-F_s|)-2m: removing a period endpoint costs
at mostm, and the orientation correction costs at mostm. The same
argument gives

    E Inv(X(theta)|_[0,N))
           >=lambda Inv(Y|_[0,N))-(2+lambda)m C_d,     (9)

and hence at lambda=1/2, ONE theta satisfies

    Inv(Y|_[0,N))<=2 Inv(X(theta)|_[0,N))+5m C_d.       (10)

Equations(7) and(9) are conservative LOWER comparisons; the source
comparison need not be sharp at small N. The exact inventory itself
is still provided by378. These are expectations over a mathematical
rounding parameter solely to find ONE adversarial source; they are
NOT expectations over ordinary uniformly random sorting inputs.

## What it implies for all static affine adversaries

For the same imposed E define J_gen as the maximum finite inversion
inventory of full-period held generic affine sources, and J_com the
corresponding maximum for common-residue integer-cone sources. Finite
rank-compressed arrays take only finitely many permutation values,
so maxima are meaningful even if the unnormalized infinite cone is
unbounded. Inclusion and(10) prove

    J_com<=J_gen<=2J_com+5ceil(N/d) C_d.                (11)

For whole periods replace the last term by3(N/d)C_d. Leading infinite
inventory similarly satisfies sup_gen A <=2 sup_com G+C_d, with
infinite suprema interpreted in the extended sense.

When E is the ENTIRE sorting support above success threshold M>=d-1,
classical preservation yields the certificate Inv/(2M-1). Thus, for
N>=d, the BEST generic static source certificate is at most

    2 [BEST common-cone static source certificate]+5N. (12)

At d|N its additive term is at most3N/2. This follows from
ceil(N/d)d<=N+d<=2N and C_d/(2M-1)<=d/2. The same threshold and all
larger connectors are retained. The constants can improve with the
larger lambda allowed by(2).

Therefore residual permutation freedom alone cannot supply a NEW
superlinear asymptotic order of such static order-free source lower
bounds. If any generic source proves W/N unbounded at this threshold,
some common integer-cone source also does, up to a constant factor
and a paid linear additive cost. This does NOT say one-center distance
sources are sufficient or G is efficiently maximized. The full
compatible non-triangle cone remains the hard optimization.

Likewise, any all-cone G upper from377's cut expansion controls generic
leading static inventory via(6), with the same bounded loss. No
actual algorithm upper follows: these are INITIAL sources satisfying
ALL large orders, not every input encountered in a sorting word.

## Boundaries that cannot be promoted to stronger claims

1. This constructs a NEW adversarial input from a static one. It does
   not simulate the original input or preserve its per-pass costs.
   Theta may be chosen once to maximize a chosen source objective;
   it cannot be reselected at each sorting checkpoint for free.
2. Generic residue maps are still required for an ACTUAL affine history,
   as378's closure counterexample shows. Rounding consecutive states
   is not a common trajectory. Finite/infinite history boundary fees
   remain subject to345/348, and the present theorem erases none.
3. Full-period held constraints are the premise. Purely finite held
   large-gap orders with missing residue arcs cannot automatically
   be extended to the infinite premise.
4. The period must satisfy M>=d-1 for the universal half contraction.
   Sources with M<d-1 or arbitrary input classes remain possible
   escapes, and small zero-allowance constraints must be kept.
   Example d3, Y period(0,2,1) is full-period gap2-sorted. With
   lambda1/2 and theta0 its rounded F=(0,0,-1), which violates the
   gap2 common cone's zero allowance. This verifies the limitation.
5. No average-time lower follows from shared-theta expectation: it is
   a distribution on designed sources, not uniform random permutations.
   The user's secondary expected TOTAL O(NlogN) direction remains open.

The practical next direction is joint Gini/cut optimization in the
common cone, or actual history budgets with retained residue traffic.
Exhaustively searching numeric residue permutations JUST for this
static source mechanism is unnecessary for its asymptotic order.

## Independent verification

The standalone verifier uses exact rational breakpoints/interval
weights, checks ALL theta vectors in bounded generic sources, verifies
same-gap integer-cone admission, shared leading inventories, exact
finite truncated pair counts and actual complete sorting histories.
It includes the small-gap limitation and checks both the conservative
half contraction and improved contraction ratios. It imports no old
kernel, constructor, laboratory or frozen verifier.

Completed independent audit:2220 generic source configurations,17195
literal shared-rounding vectors and736084 same-large-order constraints.
There are4440 exact leading-inventory expectations and39852 finite
comparison checks, including improved contraction choices;278 direct
finite inversion spot checks supplement the integer pair formulas.
Six complete histories from three original/rounded source pairs pay
278117 moves and413659 comparisons over84 passes, with48 inert large
passes and588 held-order checkpoint checks. These are different initial
inputs, not a coupled simulation. The zero-allowance small-gap example
is checked. A draft test counted endpoint-equivalent vectors separately;
the implementation bound is d+1 literal vectors, d distinct sources.
