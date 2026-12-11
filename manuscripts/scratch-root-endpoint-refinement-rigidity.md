# Exact conditional pass refinements cannot use active nonmultiple helpers

This closes the conditional nonmultiple question left in NE. It is an
all-size characterization of EXACT original-pass endpoint preservation,
not a new optimal Shellsort asymptotic bound. The proof uses the elementary
adjacent-rank indistinguishability principle and OLD exact prefix images.
No claim of historical novelty is made for those ingredients.

## ER1. Statement with all quantifiers

Fix N, an actually executed fixed prefix P with held semigroup S, a target
gap g<N, and another fixed finite word Q of complete-insertion passes.
Order and repetitions are unrestricted; vacuous gaps may be removed.
At each request of Q, delete it if it is already in the current additive
closure. Such a pass is an identity on the entire actual prefix image;
its removal changes no subsequent state and saves scans/comparisons.
Call the remaining word Q_red.

Then the following conditions are equivalent:

    Q(x)=T_g(x) for EVERY x in Fix(S);                (ER1)

    every gap in Q_red is a positive multiple of g,
    and g is held at the end of P followed by Q.     (ER2)

If g is already in S, this says Q_red is empty. Otherwise Q_red explicitly
contains g, and that request is its last active pass. Thus the OLD
multiple-gap refinement class is not only sufficient: modulo genuinely
inert requests, it is EXACTLY the class of fixed conditional refinements
preserving the direct target endpoint for every reachable input.

## ER2. Adjacent-rank witnesses survive the full real prefix

Suppose a request h is not in the closure R of P and all Q requests
preceding it. The position poset for R has i<j whenever j-i in R.
Sites0 andh are incomparable, since h is a hole. Let

    D={i:0<=i<h and h-i in R}

be the strict predecessors of h. It is a downset and does not contain0.
List D in increasing physical order, then0,h, then every remaining site
in increasing physical order. This is a linear extension: every predecessor
of h is in D; no predecessor of a D-site lies outside D; site0 has none;
all remaining old constraints increase physical index.

Assign distinct ranks in that order to obtain x. Let y exchange ONLY the
two consecutive numeric ranks at sites0,h. They are incomparable, so y
is also a linear extension of R. Hence

    x,y in Fix(R) subset Fix(S).                     (ER3)

Every pass of the real prefix P and of the earlier portion of Q fixes
both x and y. Their actual scans/comparisons are still paid. No arbitrary
intermediate input is substituted after a costly prefix.

The complete h-pass maps x and y to the SAME output. They differ only by
exchanging two keys in a single h-runner, so every h-runner has the same
key multiset in the two arrays; complete sorting of each runner gives
identical arrays. Every later fixed pass then has identical input and
output on the two histories. Consequently

    Q(x)=Q(y).                                      (ER4)

If h is not divisible by g, sites0 andh lie in different g-runners.
Their exchanged distinct keys give different g-runner key multisets.
A complete g-pass preserves those multisets, so

    T_g(x) != T_g(y).                               (ER5)

ER4/5 contradict ER1. Therefore EVERY active h in Q is divisible by g.
This argument applies to any active request, not just the first
nonmultiple one, and permits arbitrary later nonmultiple requests:
once the two arrays coalesce they cannot be distinguished again.

## ER3. Necessity of finishing, and sufficiency

If the final closure lacks g, its position poset has incomparable sites0,g.
The same linear-extension construction produces an ordinary input fixed
by P and every Q request but not fixed by g. This contradicts ER1. Hence
g must be held at the end. When g was initially missing and all active
helpers are its positive multiples, acquiring it requires an explicit
g request: a new multiple>=2g cannot contribute to a nonnegative
representation of g. Any later multiple is then held and inert.

Conversely, remove all held requests. The remaining multiples of g
preserve the key multiset of each g-runner. A real g-pass sorts each of
them and later multiples are inert. The endpoint is precisely T_g(x)
for every x in Fix(S), proving ER1. Moreover OLD MR gives

    W_Qred(x)<=W_g(x) for every such x.             (ER6)

All actual active helpers are charged; this statement says nothing about
comparison or scan nonincrease. Inserting arbitrarily many inert requests
still increases those costs despite preserving endpoints.

## ER4. The spectral local-payment obstruction now covers ALL exact matching refinements

XR2--5 constructs a true spectral prefix P and targetg with uniformly
O(N) direct-pass comparisons/TOTAL on Fix(P), while any universally
matching, endpoint-preserving multiples-only replacement has
Omega(N loglog m) scans. ER1--3 remove the alphabet restriction: an arbitrary
exact endpoint-preserving replacement can have only multiples of g after
deleting universally inert requests. Deleting those requests preserves
its matching property and only reduces its scans.

Therefore EVERY universally matching replacement preserving this target
endpoint on the full actual image has the same superlinear scan lower,
even if it was originally permitted arbitrary helper gaps, order and
repetitions. No universal constant can bound its scans by

    N-g + max_(x in Fix(P)) W_g(x).                  (ER7)

The original prefix costs remain paid. This still does not prove an
unbounded WHOLE-word ratio: the O(log m)-pass spectral prefix can cover
the local separation. TS6's terminal97-factor result remains valid.

For a global positive route, the surviving choices are to keep the
nonmatching pass, to charge its exact matching refinement against a
shared whole-history budget, or to change original pass endpoints and
prove the resulting later costs. An active nonmultiple helper cannot
provide an exact-endpoint escape on the entire fixed prefix image.
This is a route restriction, not the final unrestricted asymptotic answer.

## ER5. Independent actual-array verification

`verify_root_endpoint_refinement_rigidity.py` enumerates378 finite semigroups
at N2..12. It builds2093 pairs of adjacent-rank ordinary inputs, executes
13364 prefix passes, and checks prefix fixedness, actual paid W/C/B,
h-output coalescence and15476 target distinctions with different residue
multisets. It separately compares the iff criterion with full ordinary
input maps for2230 conditional words of length<=3 at N3..5. All PASS.

The saved N6 example has realprefix3,targetg2,helperh5,

    x=(1,3,0,4,5,2), y=(2,3,0,4,5,1),
    T_5(x)=T_5(y)=x,
    T_2(x)=(0,2,1,3,5,4), T_2(y)=(0,1,2,3,5,4).

Each original prefix pays(W,C,B)=(0,3,3). The h-passes pay(0,1,1) and
(1,1,1), respectively, then their complete states coincide. These
literal histories calibrate the universal argument; the all-N theorem
does not follow from the finite word search. Main goal remains ACTIVE.

## ER6. Whole-block endpoints: an exact local test after dropping internal boundaries

Now fix a whole target block T=T_(g_p)...T_(g_1) on the actual entry
domain D=Fix(S), and let U be the closure of S and all target requests.
Internal original pass boundaries are NOT prescribed. Every complete word
F on D is a retraction onto its own fixed-point image: preservation gives
image(F)=Fix(R), where R is its cumulative closure, and every such output
is fixed by F. In particular F squared equals F on D. The same holds for T,
whose image is Fix(U). These are OLD held-image facts, not assumptions that
two words with the same closure have the same map.

A candidate Q equals T on D if and only if BOTH conditions hold:

1. Its final closure is U.
2. At every actual candidate checkpoint with closure R, its next gap h
   satisfies the TARGET ABSORPTION identity

       T(T_h y)=T(y) for EVERY y in Fix(R).          (ER8)

Necessity: for any prefix F of Q, write Q=K composed with F. If Q=T, then
T composed with F=K composed with F squared=K composed with F=T. For a
prefix extended by h the same identity holds. Comparing these identities
and using image(F)=Fix(R) gives ER8. Equality of final closures follows
from equality of the complete images and the poset witnesses for missing
distances. This is a statement about the entire domain, not just one source.

Sufficiency: start with F=id on D. Applying ER8 at successive checkpoints
gives T composed with F=T throughout. At the end, Q(x) is in Fix(U), where
T is the identity, so T(Q(x))=Q(x). But absorption says T(Q(x))=T(x), hence
Q(x)=T(x) for every x. No future correction or cancellation is assumed.

This is equivalently a fiber condition: every pair coalesced by a candidate
prefix must have the same target output. The retraction property makes the
test LOCAL on Fix(R), without retaining the entire earlier prefix map.
The algebra of factorization/retractions is elementary; no external novelty
claim is made for it.

## ER7. Exact semigroup search for an entire block

At state R, allow a nonheld h only if2h and3h are held or vacuous (OLD HC's
exact universal-matching condition), and ER8 holds. Give this edge the real
scan price N-h, and update to the full closure R+<h>. Start at S and end
at U. Every edge strictly increases the finite closure, so this graph is
acyclic. A feasible path exists by MR's ordinary per-request refinement.

ER6 proves that the shortest-path price is EXACTLY the minimum scans over
ALL universally matching Q with the same whole-block endpoint T. Any
two valid paths reaching R have identical possible future costs and tests:
ER8 depends on R and T, not their different prefix transformations. Keeping
only the least scan price at R loses no optimal continuation. This is the
additional compression compared with the full-map oracle in SM7.

Only h in U need be considered. If a safe path first requested h outside
U, a fixed point of U with a reversed incomparable pair0,h would be left
unchanged by the earlier requests but changed by h. Ordinary inversion
descent prevents the target, which fixes that input, from being restored.
Thus excluding such h is necessary, not a heuristic.

To evaluate ER8 finitely, it suffices to check ALL binary arrays fixed by R.
Thresholding commutes with every complete pass and with T. Equality at all
thresholds implies equality of ordinary output arrays. Conversely any
binary fixed-point input can be lifted to distinct ranks, ordering equal-bit
positions increasingly; its threshold projection recovers the binary test.
Hence the binary criterion is exact for distinct ordinary keys as well.

scratch_root_endpoint_block_optimizer.py implements this search, taking
an actual entry closure S and target word. It returns OPTIMAL with a full
fixed word only after reaching U. The target binary table is exponential
in N, not an efficient all-size selector. Binary-table, time and state
limits return UNKNOWN with no candidate word or optimal scan claim.
The empty closure is the default; nontrivial S is a conditional interface
whose real acquisition costs must be retained when composing full words.

## ER8. Exact endpoint equality does not preserve the original moves bound

The new optimizer minimizes scans. Unlike a per-request multiple-gap
refinement, it may increase successful moves on the same original input.
Using the OLD N9 witness from the paid-reordering note, take

    x=(2,4,6,0,7,8,1,3,5),
    original block=(5,6,3,4,2,1),
    scan-optimal replacement=(8,6,4,3,2,1).

Both blocks sort every input and have identical final outputs. On this x,
their literal(W,C,B) values are(7,37,33) and(11,35,30), respectively.
TOTAL is77 versus76. The smaller scan count has not implied move domination.
These actual histories are checked in the new audit; the original source
is reused rather than called a new source construction.

For this matching endpoint class the usual B<=C<=3B/2 and2B<=TOTAL<=3B
still give a3/2 approximation to the class's optimal worst C and TOTAL
by its scan-minimal member. They do not compare to an arbitrary nonmatching
original block. No pointwise W guarantee is attached to solve_block.

## ER9. Independent full-map audit

verify_root_endpoint_block_optimizer.py compares the closure-state solver
against a separate Dijkstra search retaining the COMPLETE current map on
all binary entry arrays. That oracle permits every positive gap belowN,
checks matching by literal runner inversion pairs, and stops only at exact
target-map equality; it does NOT use absorption tests, closure state merging,
or the target alphabet restriction.

All108 prefix/target cases at N2..7 agree in exact minimum scan price.
The audit then executes106416 ordinary original histories, actually applies
each stated prefix, and verifies endpoint equality, matching, physical
scans and C/TOTAL bounds. It separately checks the N9 move-nondominance
witness and all three forced UNKNOWN branches. All PASS.

This yields an exact finite tool that permits altered internal boundaries,
not a new deterministic asymptotic upper. The next construction obligation
is a family of low-price paths through these absorption-compatible states
with a uniform paid-prefix argument, or a different actual-history upper.
Neither is provided by exact finite optimization alone. Main goal ACTIVE.

## ER10. Allowed supports: monotone feasibility and an exact failed cut

Fix the same actual entry S and target map T with final closure U. For
EVERY closed R with S contained in R properly contained in U, define

    A_T(R)={h in U\R: 2h,3h held in R,
                     T(T_h y)=T(y) for every y in Fix(R)}.    (ER9)

Vacuous distances>=N count as held. Unlike the earlier fundamental cuts,
this set retains the requested target MAP as well as its final closure.
It uses OLD fundamental readiness and the absorption criterion ER8.

If R is contained in R' and h in A_T(R) remains outside R', then h is in
A_T(R'): its two parents stay held and Fix(R') is a subset of Fix(R).
Thus eligibility persists as the actual closure grows. This elementary
monotone saturation principle is the same one used by OLD FC; its
application here includes the target-dependent absorption constraint.

These cuts are nonempty. Starting from ANY such R, the original target
word maps Fix(R) onto Fix(U), since it preserves all R orders. Compile
its requests using MR to a matching word with the same endpoint on Fix(R).
Its first active helper is in A_T(R), by ER6 and the matching criterion.
This argument does not require R to be reachable from S by earlier safe
steps; R is an arbitrary separator, not a free actual acquisition.

Given an allowed support A, start at S and repeatedly execute any member
of A intersect A_T(R), updating the full closure. Stop at U or when no
eligible allowed gap remains. Every real step is matching and preserves
the target absorption identity; the choices are independent of the input.
Since each step acquires a missing gap, at most N-1 steps execute.

The terminal closure R_A is UNIQUE, independent of the legal choice order.
For any terminal state Z, induct through another allowed safe path. If
its current closure lies in Z, its next request either already lies in Z
or, by monotone eligibility, would be an eligible allowed request at Z,
contradicting terminality. Thus every reachable closure lies in Z; comparing
two terminal paths proves equality. The argument does not say arbitrary
numeric reordering of the same requests is legal or preserves endpoints.

If R_A differs from U, A_T(R_A) is nonempty and disjoint from A. It is a
certificate that NO universally matching exact endpoint word using only A
exists. Verification checks the stored closure, target, all eligible gaps
and disjointness; it may still require exponentially many binary tests.
An unfinished search or resource-limit event is not such a certificate.

## ER11. Exact integer support optimization for the endpoint class

The following conditions are equivalent:

    (a) an exact universally matching replacement of T uses only A;
    (b) A intersects A_T(R) for EVERY closed S<=R<U;
    (c) the actual saturation above reaches U.       (ER10)

For necessity, take the first helper of a successful word outside an
arbitrary separator R. Its earlier actual closure lies in R. Eligibility
at that earlier state transfers to R by monotonicity, so it belongs to
A_T(R). Such a first exit exists because final closure U is not contained
in the proper R. Sufficiency is the failed-terminal-cut argument above.

With z_h binary, the exact minimum scan price is therefore

    min sum_(h in U\S)(N-h) z_h,
    subject to sum_(h in A_T(R)) z_h>=1 for ALL closed S<=R<U. (ER11)

Every reduced feasible word uses each helper once and provides a feasible
support of the same price. Conversely every feasible integer support
compiles to a real exact-endpoint word using a subset of it and costing
no more. Positive scan prices give equality of optima, and an optimal
support has no unused items. The greedy feasibility procedure need NOT
minimize the price for a nonoptimal allowed set. No integrality of a
fractional relaxation or efficient all-size optimizer is asserted.

For complete sorting T, every helper satisfies absorption, U is the full
semigroup, and ER11 reduces to the OLD fundamental-cut formulation. Thus
this extension does not by itself improve the known asymptotic bounds for
F_N. Its extra content is exact feasibility/certification for a prescribed
NON-sorting block map, while internal original boundaries may change.

For example at N6 with empty entry, targets(2,3) and(3,2) both have final
closure{0,2,3,4,5}. Their initial cuts are nevertheless{4} and{3}, respectively.
Allowed support{2,3,5} fails: the first target stops immediately with cut{4};
the second executes3, then stops at closure{0,3} with cut{4}. Support{2,3,4}
works for both, with legal words(4,2,3) and(3,4,2). Each costs9 scans.
Final closure alone therefore cannot replace the target map in ER9.

## ER12. Support compiler and independent verification

The existing endpoint optimizer now also provides compile_block_support.
It returns FEASIBLE with the actual word and scan bill, or INFEASIBLE with
the terminal closure, partial word and complete missing cut. Binary-table
or time limits return UNKNOWN with no cut certificate. Smallest-first and
largest-first are selectable legal order policies; neither is called optimal.
Shared target-table construction is reused by the minimum-price solver.

The existing independent audit now checks ALL756 supports for36 target/
entry cases at N2..7, including two different target orders with identical
final closures. For every support it compares smallest-first and largest-first
terminal closures and an independent unrestricted-helper FULL-map search.
It checks all626 failed cuts using literal matching and absorption tests
over every binary state in the returned image;130 supports are feasible.
Minimizing selected support prices agrees with the endpoint shortest-path
optimum in all36 cases. The earlier106416 actual ordinary histories and
move-nondominance check also pass after the refactor. All-size statements
are ER9--11, not an extrapolation of these counts. Main objective ACTIVE.
