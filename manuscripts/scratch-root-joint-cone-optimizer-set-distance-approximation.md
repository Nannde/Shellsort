# Joint finite source optimization and a constant-factor set-distance family

2026-10-14. Root working alone. Analytic shared-source capacity bounds
and exact bounded optimizer, not Lean-verified. Classical directed
distance potentials, median inequalities and exact integer optimization
are explicitly used; no priority claim. Full main/secondary goals open.

## The optimizer actually maximizes ONE feasible finite input

Fix N,d and imposed positive full-period gaps E. Common sources have
integer heights F, with F_r-F_(r+g)<=floor((g-1)/d). All constraints
are simultaneous. By380 normalize minF=0 and bound
Hcap=(d-1)ceil(N/d). If the residue constraint graph is strongly
connected, its directed diameter D gives the additional valid bound
rangeF<=D. The smaller of these bounds can be used. Disconnected
graphs retain380's proved finite cap, rather than an arbitrary guess.

For r<s let Delta=F_r-F_s and n_r=floor(N/d)+1{r<N mod d}. The exact
finite inversion objective can be written purely with threshold tests:

    I(F)=sum_(r<s) [sum_(k=0)^(n_s-1) (n_s-k) 1{Delta>=k+1}
                   +sum_(k=1)^(n_r-1) (n_r-k) 1{Delta<=-k}].       (1)

This is378's truncated finite pair formula expanded into its actual
period offsets. There is no unknown product of decision variables,
no infinite density substituted for finite cost, and no separate
maximization of each pair. The Z3 optimizer encodes the bounded integer
constraints and(1), then reconstructs one common F. It reports an exact
optimum ONLY if the solver returns sat AND matching exact integer
objective lower/upper bounds. Timeout/unknown or unmatched bounds are
not an optimum. All stated arithmetic is integer-exact; runtime can
still be exponential and no efficient large-d optimizer is claimed.
Thresholds above the proved height cap are identically false and are
omitted. Thus a small-diameter cone can be optimized at enormous N
without creating one term per physical array position; integer weight
sizes still grow with log N and solver complexity remains explicit.

## Analytic one-center failure by an unbounded factor

Take E={d+1,d+2,...,2d-1}. Every nonzero residue shift has allowance1,
with N>=2d when these are gaps of an actual finite sorting word.
so feasible common sources are exactly rangeF<=1, up to translation.
Normalized heights are binary. At N=qd, a vector with a ones has at
most q a(d-a) inversions: each cross-height pair supplies at mostq.
Putting the a ones FIRST in physical residue order achieves allq
partners, with no boundary loss. Thus the exact finite optimum is

    J*=q floor(d^2/4).                                  (2)

Every distance-to-a-single-center source has exactly one zero and
d-1 ones. Its best center puts that zero last and givesq(d-1).
Its best Gini is also onlyd-1, whereas optimal Gini is floor(d²/4).
Therefore the best single-center source can miss a factor
floor(d²/4)/(d-1)=Theta(d), even after optimizing its finite boundary
position. This rules out any uniform constant-factor claim for the
single-center diagnostic. It does not by itself improve a universal
move lower; at M=d-1 the optimum inventory payment here is only O(N).

The optimizer's bounded reports include connected sparse constraints,
the dense family(2), and a disconnected graph. Some sparse cases have
an optimal single-center source, but that finite observation supplies
no general single-center theorem.

## A set-distance source family DOES approximate joint Gini capacity

Assume now the residue graph is strongly connected, with directed
distance dist(u,v) from the actual edge costs c>=0. For any nonempty
set A of residues define two feasible integer potentials

    P_A(r)=min_(a in A) dist(r,a),
    Q_A(r)=-min_(a in A) dist(a,r).                       (3)

Triangle inequality proves F_r-F_s<=c for every directed edge r->s
for BOTH orientations. The minus sign for Q is essential in a
directed graph; distance FROM a set without that minus sign need
not be feasible. Each potential has height<=D, the directed diameter.

Let F be ANY feasible integer vector, choose an integer median mu,
and put A={r:F_r<=mu}, B={r:F_r>=mu}; both have size>=d/2.
All pair differences satisfy F_r-F_s<=dist(r,s). Therefore

    P_A(r)>=(F_r-mu)_+,
    -Q_B(r)>=(mu-F_r)_+.

P_A vanishes on A, Q_B vanishes on B. Counting only pairs from those
zero sets to their complements gives

    G(P_A)>=(d/2) sum_r(F_r-mu)_+,
    G(Q_B)>=(d/2) sum_r(mu-F_r)_+.

On the other hand G(F)<=d sum_r |F_r-mu|. Hence ONE of the TWO
simultaneously feasible set-distance sources satisfies

    max(G(P_A),G(Q_B))>=G(F)/4.                          (4)

The whole family of at most2(2^d-1) sources consequently approximates
the complete compatible Gini optimum within factor4. The set may
depend on an unknown optimal vector in the existence proof; a search
over subsets is still exponential. This replaces a potential d!
ordering search or large label-grid enumeration by a structured
exponential source family for constant-factor LEADING inventory.
It does not assert that one center, one cut size or independent cuts
are enough. Each selected distance-to-set is ONE entire feasible vector.

## Finite inventory: an explicit long-array condition

Let N=qd and q>=D+1. All feasible vectors have height<=D.377 gives

    Inv(F)=qG(F)-B(F),
    0<=B(F)<=((D+1)/2)G(F),
    (q/2)G(F)<=Inv(F)<=qG(F).                           (5)

For the middle inequality, each pair correction Delta(Delta-1)/2
is at most(D+1)|Delta|/2. Thus the same set-distance family contains
a source with exact finite inversion inventory at least J*/8, where
J* is the full common-cone finite optimum. All imposed large orders
are preserved and372 gives the SAME threshold payment Inv/(2M-1).
No different per-scale inputs have been added together.

This factor8 finite statement requires the explicit whole-period and
q>=D+1 assumptions. For shorter arrays or incomplete periods, use
the exact joint optimizer(1), or378's real truncated counts; no
unproved leading-inventory approximation is claimed there. Sources
with disconnected components need separate finite-cap optimization.

Combining379's generic-source comparison with(5), in its applicable
large-gap regime, bounds generic STATIC certificates by a constant
times the best set-distance certificate plus a paid linear term.
Actual history residue traffic and finite/infinite boundary transfer
are still different obligations; none are removed by these capacity
comparisons.

## Why this changes the next action, and what remains unresolved

The9period one-center diagnosis after376 cannot be treated as a
near-optimal non-triangle search: family(2) gives an unbounded gap.
There is now a rigorous stronger test, optimization over full feasible
F or a constant-factor structured set-distance family with paid
conditions. For rich phase-diverse supports, random subsets or selected
cuts may be useful lower diagnostics, but only complete subset search
or an analytic argument inherits(4). Sampling a few sets does not.

Even an exact maximum of this static source class does not upper-bound
the algorithm's actual whole-word cost on arbitrary inputs. The main
task still needs either a universal common-input lower or an all-input
history budget with finite boundaries and all divisor/rank traffic.
This work makes a real source search complete on bounded cases and
locates its approximation loss; it is not a final matching solution.

The user's secondary uniform-input average TOTAL O(NlogN) direction
also remains open. These maxima select exceptional inputs, and no
uniform-input masses or expected costs are computed. The solver's
choice of a source or set is not a random sorting algorithm.

## Independent verification scope

The separate verifier uses literal finite arrays and exhaustive feasible
height enumeration at small periods, not the optimizer's objective
implementation. It checks saved exact solver reports where tractable,
the all-d binary-family theorem, both directed distance orientations,
median bounds, full subset families, finite factor8 conditions, and
actual whole histories. It imports no old kernel/verifier/laboratory.
The optimizer is a new separately hashed artifact; unknown/time-limited
reports remain explicitly outside exact evidence.

Completed independent audit:9 connected cones with8300 ALL feasible
normalized vectors exhausted,8300 median checks,3678 directed
set-distance vectors and16600 literal finite inversion counts.
An additional19741 exact finite cases cover the disconnected d8 cone,
whose optimum is180 at N32. All10 exact solver reports are independently
confirmed (exhaustion or the all-d binary theorem); one unknown d12
report is excluded. The diameter1 case N=10^12,d8 has exact optimum
2*10^12, checked by the binary theorem without building a giant array.
Three literal whole histories pay2688 moves and14007 comparisons over
74 passes, with56 inert large passes and1606 held-order checks.
