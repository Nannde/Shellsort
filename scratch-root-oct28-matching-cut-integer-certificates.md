# Full-cut fractional gap and independently certified integer search

2026-10-28. Executed continuation of FC's exact support-cut formulation.
The new all-size interface is reused from FC; this note gives a finite
relaxation counterexample, a bounded constructor, and exact finite lower
certificates. No asymptotic improvement or unrestricted Shellsort optimum
is asserted. The original main goal remains active.

Continuation update: IC5 below now supplies independently certified exact
values F_48=474 and F_64=724. The earlier limited searches in IC3 are
historical outcomes, not the current finite frontier.

## IC1. Even ALL fundamental-gap cuts have a fractional gap

At N20, let z_g be nonnegative real support weights rather than integers.
Use EVERY cut FG(S) from EVERY proper numerical semigroup containing the
tail[20,infinity), not merely a small selected list of cuts. The exact
fractional optimum for prices20-g is

    LP_20=951/8=118.875,

whereas the exact integer universally matching scan optimum is

    F_20=121.                                         IC1

Thus the relaxation ratio is968/951 and its additive gap17/8. This is
a finite strict gap, not an asymptotic integrality-gap estimate.

One feasible primal, in gap order1,...,19, is

    (1,1,1,1,3/8,1,1/4,5/8,3/8,1/4,0,3/4,
     1/4,1/8,1/8,3/8,0,5/8,0).

The saved certificate also gives19 nonzero rational dual cut weights.
Every gap's summed dual load is at most its actual scan price20-g;
their total weight is951/8. Primal feasibility and dual feasibility with
equal objectives prove the fractional optimum EXACTLY. The initial
numerical solver was only used to discover rational witnesses.

The independent checker enumerates ALL2^19 candidate bit masks containing0
and checks additive closure. Exactly2616 semigroups remain,2615 proper.
It checks primal feasibility on all2615 cuts and dual loads with exact
fractions. No optimization package is imported. A separate exact recursive
acquisition search in the same checker proves F20=121 over2616 states.
No claim is based on a floating-point optimizer status.

This rules out a finite exact-optimality proof that simply assumes the
complete cut relaxation is integral. It does NOT rule out its use for
an asymptotic order lower, nor more sophisticated integer or chronological
arguments. It is a different relaxation from LC's fixed linear credits
on individual holes; their variables and constraints must not be merged.

## IC2. Exact shrinking of failure cuts

Given a failed candidate support A, FC saturation returns a proper
semigroup S and a violated global cut F=FG(S), disjoint from A. F may
contain unnecessary alternatives. For each g in F, test the smaller
forbidden set F\{g} by allowing EVERY other gap. If its saturation still
fails at T, then FG(T) is a new nonempty cut contained in F\{g}.
Replace the cut by FG(T) and continue.

Every replacement is globally valid by FC's first-exit argument, remains
violated by the original candidate A, and is strictly stronger as a
hitting requirement. The procedure terminates by strict decrease in
cardinality. When all removals have been tested the cut is inclusion
minimal: if removing a member once allowed sorting, subsequently removing
more forbidden members cannot make it impossible again.

This reduction is exact and uses only actual semigroup saturation. It
does not optimize the price of a resulting word or grant an unexecuted
parent order. It can be inserted into any support-cut search without
altering the mathematical feasible set.

## IC3. Bounded candidate discovery and separate exact certification

scratch_root_oct28_matching_cut_search.py uses a numerical integer solver
only as a candidate generator. It rounds candidate support bits, checks
every accumulated cut, and runs the exact fixed-prefix saturation. A
successful candidate is recorded as VERIFIED_UPPER_ONLY. The program
does not promote solver status to an exact global lower certificate.
Each size has a20-second/max250-round experiment limit; exhaustion is
recorded without an optimality claim.

The first experiment without cut shrinking reached no successful support
within250 rounds at N20/32/48/64. After IC2, N20 succeeded with22 cuts,
and N32 with93 cuts. N48 and64 still returned no candidate within their
20-second limits. The already known Pratt words remain valid upper bounds;
these failed searches do not show that improvement is impossible.

verify_root_oct28_integer_cut_search.py imports NO optimization package.
It validates every saved cut from its closed semigroup, checks each
successful word by independent full positive-sum closure, and then proves
there is no hitting support with cost at most upper-1 by exact integer
branch-and-bound. Singleton cuts force choices. A nonnegative integer
dual packing of the remaining cuts supplies safe node lower bounds.
Branch cases use the first selected member of a violated cut and exclude
earlier members, so they are disjoint and exhaustive. Explicit time/node
limits return UNKNOWN rather than a lower bound.

Completed exact results:

| N | certified minimum scans | saved cuts | exact branch nodes |
|---:|---:|---:|---:|
|20|121|22|5|
|32|254|93|21|

The N32 optimum had previously been UNKNOWN under the200000-state full
DP limit in FS. The new certificate closes that FINITE size without
enumerating its full chronological state graph. A verified attaining
word is

    16,18,24,8,12,4,6,2,27,9,3,1.

It has real held double/triple parents before every request and exact
scan bill254. Its support equals the usual Pratt support at this size,
though the returned chronological order is nonmonotone. No improvement
over the Pratt bound was found.

## IC4. Reproduction and remaining objective

Exact fractional/integer comparison:

    python verify_root_oct28_matching_cut_fractional.py

Bounded discovery (may have machine-dependent run time):

    python scratch_root_oct28_matching_cut_search.py 20 32 48 64 --seconds 20

Exact lower verification on the saved cut file:

    python verify_root_oct28_integer_cut_search.py

Certificate files:
scratch-root-oct28-matching-cut-fractional-certificate.json,
verify_root_oct28_matching_cut_fractional.json,
scratch_root_oct28_matching_cut_search.json,
verify_root_oct28_integer_cut_search.json.

The finite results validate the joint-support approach and expose its
integer barrier; they do not answer the requested all-size complexity.
The next genuinely global requirement is a uniform family of low-cost
INTEGER supports or a uniform dual/integer lower matching an all-input
upper. Nothing in IC1--3 supplies that missing estimate. All moves,
comparisons and scans in any eventual construction still need the same
whole-history proof and cannot be replaced by these finite scan optima.

## IC5. Lifted cuts and exact strict-improvement search close N48 and N64

The continuation reuses earlier cuts at larger sizes: a separator S at M
becomes S union[M,infinity) at N>=M, so it is still a proper closed
semigroup and has exactly the same fundamental-gap cut. Its scan prices
change to N-g; the validity of the support constraint does not change.
This lift is elementary and does not assert that optimal supports or
prices scale between sizes.

At N48, starting from the saved N32 cuts and adding failed-candidate cuts
produced a successful word after45 numerical rounds. Its137 closed-state
cuts are independently checked, and the existing integer-only checker
exhausts all hitting sets of price at most473 in288 branch nodes. Hence

    F_48=474,
    attaining word=(24,27,32,16,8,36,12,4,18,6,2,9,3,1).  (IC2)

At N64, an initial35-second run accumulated222 cuts but a numerical time
limit returned a feasible selected support of price1275. Its actual
saturation used only a subset, costing984 scans. That is WORSE than
Pratt's724 and is preserved only as a rejected candidate. It is not an
improvement or an optimum. The best-known upper remains724 throughout.

Combining valid lifted N48 cuts with the N64 cuts, a further45-second
strict-improvement numerical search reached504 cuts without a successful
support below724. The independent integer checker reported
LOWER_CERTIFICATE_INSUFFICIENT; timeout and lack of a numerical candidate
were not promoted to infeasibility.

The continuation then replaced numerical candidate generation with exact
integer first-feasible search under budget723. It uses exhaustive disjoint
branching, forced singleton choices and a nonnegative integer dual packing
bound, as in the existing verifier. Any support returned is tested by
the true saturation oracle; a failure adds its shrunk valid cut. After10
additional cuts, exhaustive cover search terminates with no hitting support
under budget723. A SEPARATE replay using the existing exact checker validates
all514 cut states and proves the same exclusion in1436 branch nodes. Thus

    F_64=724,
    attaining word=(54,48,36,32,27,24,18,16,12,9,8,6,4,3,2,1). (IC3)

Both attaining supports equal the corresponding Pratt supports. These
proofs allow ALL universally matching words, including arbitrary rough
helpers, nonmonotone orders, additive parents and repeated requests (the
latter are universally inert after first use). They are not exact optima
for unrestricted ordinary comparison or successful-move cost, and they
do not imply Pratt scan optimality for every N. In particular no growing
asymptotic gain or new lower order is inferred from these two sizes.

Implementation and saved records:

* scratch_root_matching_cut_continuation.py: bounded candidate search with
  saved-cut lifting, strict-improvement budget and an --exact continuation
  option. A worse candidate never replaces the Pratt incumbent.
* scratch_root_matching_cut_continuation.json: N48 certificate and initial
  N64 cut state, retaining the984-scan rejected word explicitly.
* scratch_root_matching_cut_n64_continuation.json:504-cut numerical stop.
* scratch_root_matching_cut_n64_exact.json:514-cut final exact search state.
* verify_root_matching_cut_continuation.py/json: independent combined audit;
  imports the OLD integer-only checker, not the candidate generator or an
  optimization package. It also executes156 ordinary histories/2356 actual
  passes, checking parent readiness, disjoint matching moves, sorting,
  exact scans and TOTAL<=3B. All PASS.

To verify the finite optima without rerunning numerical discovery:

    python verify_root_matching_cut_continuation.py

To reproduce the exact N64 continuation from the earlier saved504 cuts:

    python scratch_root_matching_cut_continuation.py 64 --exact --seed scratch_root_matching_cut_n64_continuation.json --output scratch_root_matching_cut_n64_exact.json --seconds 45

Wall times are machine-dependent; resource exhaustion reports a limit,
never an optimum. The exact certificate checker is the authority for
IC2--3. These results provide no evidence of a new rough support pattern
to generalize. Automatically increasing finite sizes without a structural
hypothesis would not address the remaining all-size objective.
