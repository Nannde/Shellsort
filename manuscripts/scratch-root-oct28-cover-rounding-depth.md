# A growing CG-round requirement for the unbounded support-cover formulation

Subsequent extension: scratch-root-oct28-boxed-cover-rounding.md proves
capped doubling by a separate upper-face argument, and therefore closes
the boxed case left open in RD5 below. RD's original scope statements
describe what THIS argument alone proves, not the later combined frontier.

2026-10-28. A formulation-specific consequence of the harmonic fractional
cover and the CLASSICAL Poonen lower. This does not prove a new Shellsort
complexity lower, does not rule out stronger integer formulations, and
does not claim a lower for the bounded0/1 formulation.

## RD1. Precisely the formulation being analyzed

Let d=N-1, let H_N be the finite hypergraph of all fundamental-gap cuts
FG(S) in FC, and define the UNBOUNDED covering polyhedron

    P_N={x in R^d: x>=0, sum_(g in E)x_g>=1 for all E in H_N}.

There are NO constraints x_g<=1. Integer vectors may have entries larger
than1, but clipping an INTEGER vector to1 preserves every covering
constraint and reduces every positive scan objective. Thus its integer
optimum is still exactly the universally matching scan optimum I_N.

For an upward-closed polyhedron P in the nonnegative orthant, its CG
closure adjoins every inequality c*x>=ceil(beta) for integer c and a
valid finite lower bound c*x>=beta on P. This is the standard
Chvatal--Gomory rounding operation in covering orientation, not a newly
defined hierarchy. Original source for the classical process:
V. Chvatal, *Edmonds polytopes and a hierarchy of combinatorial problems*,
Discrete Mathematics4(1973),305--337,
https://www.sciencedirect.com/science/article/pii/0012365X73901672 .

Since P is upward closed, a finite valid lower-bound normal cannot have
a negative coordinate. Hence only c>=0 matter, and the CG closure is
again upward closed. Write P^(0)=P_N and P^(r+1)=CG(P^(r)). All integer
feasible vectors remain in every round.

## RD2. The zero-or-at-least-one property

For ANY nonnegative integer vector c, let U={g:c_g>0}. Exactly one of
the following elementary cases occurs:

* Some original covering edge E is contained in U. Every x in P_N then
  has c*x>=sum_(g in E)x_g>=1, since positive integer c_g>=1.
* No covering edge is contained in U. The binary vector v with v_g=0
  on U and v_g=1 elsewhere hits every edge, is integer feasible, and
  has c*v=0.

Consequently, in EVERY closure round, if

    beta_r(c)=inf_(x in P^(r)) c*x,

then either beta_r(c)=0 (the same integer witness survives), or
beta_r(c)>=1 (the original contained edge already proves it). This
property is specific to a0/1-cover matrix with all right sides1 at
round0; it is not asserted for arbitrary blocking polyhedra.

## RD3. A twofold dilation survives one more round

For x in P^(r), upward closure gives2x in P^(r). For every integer
nonnegative c, if beta_r(c)=0 the next rounded inequality is trivial.
Otherwise beta_r(c)>=1, and

    c*(2x)>=2 beta_r(c)>=ceil(beta_r(c)).              RD1

Thus2x satisfies EVERY next-round CG cut, not merely sampled cuts:

    2P^(r) subset P^(r+1),
    2^r P_N subset P^(r).                             RD2

The proof also covers weaker valid bounds than the infimum, since their
rounded right-hand sides are no larger. No enumeration of rounds is
needed. This simple covering argument is not claimed as a new general
integer-programming theorem; the new application here is to the exact
support formulation and its already established asymptotic gap.

AB's explicit feasible x_g=min(1,24/g) has scan price at most24N H_(N-1).
Therefore the scan minimum after r complete rounds obeys

    min_(x in P^(r)) sum_g(N-g)x_g
          <=2^r*24N H_(N-1).                         RD3

For every FIXED r, this is O_r(NlogN). The scaled point is a fractional
certificate, not a schedule. Coordinates above1 are allowed HERE and
must not be silently clipped while claiming membership in P^(r).

## RD4. Round lower from a known integer objective

OLD PoonenTheorem4 plus the literal matching comparison boundC<=3B/2
imply I_N>=cN(logN/loglogN)^2. Hence any round r that has closed even
this one scan-objective gap must satisfy

    2^r*24N H_(N-1)>=I_N,
    r>=log_2(logN)-2log_2(loglogN)-O(1)
      =Omega(loglogN).                               RD4

In particular the CG rank needed to reach the full integer hull of this
UNBOUNDED formulation is at least this large. The same argument applies
to the fixed-capacity-K cut hypergraph from BK, with a constant depending
on fixed K; the low-price harmonic point remains feasible and the old
comparison lower still transfers through C<=(K+1)B.

This is an objective-gap consequence of CLASSICAL complexity premises,
not a new bound on I_N itself. It does not identify the actual CG rank,
give an efficient optimization method, or estimate successful moves.

## RD5. Essential scope restrictions

Adding x_g<=1 leaves the integer optimum and the INITIAL fractional
optimum unchanged, but may change every subsequent CG closure. It destroys
the upward-closed argument and permits finite lower-bound normals with
negative coordinates. RD2 does not apply to that boxed formulation.
No claim that fixed rounds in the boxed formulation fail is made.

Likewise this does not restrict branch-and-bound (the finite IC certificate
uses it), extended-variable formulations, disjunctive cuts, or direct
actual-history proofs. It specifically prevents treating a fixed number
of ordinary rounding rounds of the UNBOUNDED cut cover as a solution to
the main lower-bound problem.

The earlier RM4 N4 example already disproves a common fixed word that
pointwise dominates the minimum of two candidate words. That avenue was
checked at the start of this turn and REUSED as a known obstruction,
not rediscovered or promoted to a growing asymptotic move lower.

## RD6. Diagnostic verification

verify_root_oct28_cover_rounding_depth.py imports no optimizer. Starting
from the2615 proper N20 cuts and the earlier exact951/8 primal, it forms
4000 rational valid aggregated-and-rounded cuts over five levels, checks
the dilated points exactly, and tests the zero-cost integer-witness
criterion. It also includes a triangle-cover cut that genuinely removes
its original half-vector. The saved JSON reports PASS.

The finite cut sample is NOT a test of all CG inequalities. That universal
assertion follows from RD2's integer-normal proof. The distinction is
explicit, and no finite check of Poonen's asymptotic theorem is claimed.

The main goal remains ACTIVE/OPEN. This narrows a possible integer-cut
repair but does not replace the missing constructive upper or matching
all-schedule successful-move/comparison/scanning bounds.
