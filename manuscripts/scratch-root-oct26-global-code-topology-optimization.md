# Joint position/price optimization of a chronological code

2026-10-26, solo continuation. Unregistered, not Lean verified.
This changes the constructive search from one-step greedy acquisition
to joint whole-code optimization. No new asymptotic bound is claimed.

## The fixed combinatorial topology is a rational linear program

For every action i use variables x_i and h_i=x_i-alpha_i, plus terminal
coverheight C. A nonredundant action has0<x_i<1 and0<=h_i<x_i.
Fix its earlier positive parent subsets P_(i,k), k2/3. Fix integers

    n_(i,k)=floor(k*x_i-sum_(j in P_(i,k))x_j).

The parent conditions are the LINEAR inequalities

    0<=k*x_i-sum_P x_j-n_(i,k)<=1,
    k*h_i-sum_P h_j<=n_(i,k).                       TO1

At the upper endpoint of the first inequality the charged residual is1
whereas its actual fractional part is0; it is still a valid sufficient
certificate. Thus closed linear constraints are safe at that boundary.

Select a cyclic list U_0,...,U_(b-1) of terminal covering subsets.
Include the empty subset at coordinate0. Fix their winding integers
w_U=floor(sum_U x_i), centers s_U=sum_U x_i-w_U in[0,1], and their
cyclic order. Require nonnegative consecutive gaps, including wrap.
For consecutive U,V and wrapflag e in{0,1}, impose

    sum_(i in V)x_i-sum_(i in U)h_i+w_U-w_V+e<=C.    TO2

This is exactly alpha_U+s_V-s_U+e<=C: the arc starting at U reaches
the next selected center. Therefore the arcs cover the full circle.
Minimizing C subject to TO1--2 and0<=h_i<=x_i<=1 is a rational LP.
It simultaneously moves early and late points and their prices.
It does not freeze early greedy choices while optimizing only a suffix.

For a genuine lower-envelope cover extracted from the exact min-plus
profile, every consecutive arc obeys TO2 at the input C. The tool
checks that fact before solving; it does not assume an arbitrary cover
list has this stronger consecutive-arc property.

For fixed t and bounded parent cardinalities, all choices of parent
subsets, winding integers and a cyclic cover list are finite. Parent
windings lie in[-k,k-1] when the k-parent has at mostk terms. Cover
windings lie in[0,t-1]. This supplies a finite union-of-rational-LPs
formulation for finding codes within that class, if one enumerates
ALL such topologies. The current implementation DOES NOT perform that
enumeration, so neither failed searches nor a single LP prove a
global minimum. No practical polynomial search bound follows.

The closure endpoints do not invalidate the finite search formulation.
An action with price>=x is already implied by the initial clockwise
residual and can be omitted, replacing its parent/cover occurrences by
that nonnegative residual; fractional reduction cannot increase cost.
An action of zero price must have integer circle coordinate: induct on
the chronology, since its parents must also have zero price and both
2x and3x must then be integers. Such actions can be deleted. The
remaining nontrivial actions have positive prices and positions in(0,1).
For each finite topology, rational linear feasibility has a terminating
exact algorithm; feasible real points can be replaced by rational points
in that rational polyhedron. Therefore no arbitrary denominator cutoff
is required even at the code-search stage. This statement is about an
in-principle finite decision procedure at FIXEDt and rational targetC,
not a growing-parameter pass theorem or an implemented global optimizer.

## Exact primal certificate, not floating-point theorem

scratch_root_oct26_code_topology_lp.py uses SciPy HiGHS to suggest a
vertex, chooses linearly independent active rows, solves those rows
over exact rationals using SymPy, and checks EVERY original inequality
and bound over exact fractions. If reconstruction is not justified,
the result is UNKNOWN. No dual optimality certificate is asserted.

The candidate positions then receive fresh exact chronological parent
prices from the supplied earlier subsets; zero circle points are
deleted and indices repaired. A new exact clockwise-arc envelope gives
the certified final C. The independent CC checker verifies the parent
and full-cover certificate. These checks establish a feasible rational
code even without trusting the numerical LP objective.

Independent approximation of individual numerical coordinates was
tested first and was unsuitable: near a zero parent residual it can
produce a fractional residual near1, worsening the output. That
candidate was valid but much worse (C17154647/570345984); it is not
used. Exact vertex reconstruction removed this numerical boundary issue.

## Whole-code policy updates and completed finite results

After a joint optimization, recompute the ACTUAL tight min-plus prices
for the whole resulting sequence of positions. This can expose new
parent/cover subsets. Generate their certificates, then optimize the
new topology again. Each accepted result is exactly checked and its
certified C does not increase. Equality is only a heuristic stopping
point; it does not establish local or global optimality across other
topologies.

The saved40-action source had C23/3456. Joint optimization gave
13789/2092032; a further topology/price update gave2455/373248.
All40actions remain, and both parent-cardinality bounds (2and3) remain
true. The final cover has1213subsets. These are finite positive primal
improvements only. The asymptotic short-code family remains OPEN.

Files: scratch-root-oct26-topology-40-lp-lab.json,
scratch-root-oct26-topology-policy-40-lab.json, and
scratch-root-oct26-topology-lp-scale-lab.json. The latter records single
topology solves at1,2,3,4,6,12,20,30actions; no exact optimality claim.
All proof and validation here concern this construction route, not the
full optimum over standard Shellsort words or uniform INPUT complexity.

The final40action certificate was also compiled onq31,128,512,8192,
and final Apéry vectors were independently recomputed by Dijkstra.
Actual conductors13,314,3486,474514 respectively agreed. Ordinary
input replay forq31/128 checked every real2g/3g parent and matching
fee, using25/39actualpasses with9706/185978moves and80495/2085008
comparisons. These are prefix costs on explicit ordinary held-entry
sources, not all-input maxima or complete sorting costs. Saved
scratch-root-oct26-topology-policy-40-integer-audit.json.

## The height coordinates are determined by the parent topology

There is a useful exact separation inside any FEASIBLE fixed chart.
For its specified parents and windings define, chronologically,

    H_i=min_(k=2,3) [sum_(j in P_(i,k))H_j+n_(i,k)]/k.   TO3

For every feasible(x,h,C), induction gives h_i<=H_i. Also H_i<=x_i:
earlier H_j<=x_j and the lower residual inequality n<=kx_i-sum_Px_j
make each parent upper bound at most x_i. Feasibility gives H_i>=h_i>=0.
Consequently replacing ALLh_i byH_i preserves every constraint and can
only improve TO2. Thus an optimum in that chart can always use these
fixed H_i, and the LP needs only the x_i andC variables. No circular
optimization of the heights is required. This statement depends on
feasibility and fixed windings, not on arbitrary formal parent graphs.

This explains why changing early numeric positions alone often did
little: within one chart the available height values are already fixed
by exact chronological division and addition. A new asymptotic family
needs improved parent/winding structures, not unbounded numerical
precision in the same LP chart. This observation is not a lower bound
for all charts or all schedules.

## Exact order and parent-position mutation experiment

New scratch_root_oct26_code_order_search.py replays each candidate's
ENTIRE tight rational history with common-denominator integers.
Deleting any one request or transposing any two in the40source gave
no improvement among820listed alternatives. This proves only the
listed local search result; no global optimality is inferred.

The expanded list also replaces requesti by (x_j+c)/k from an earlier
requestj, k2/3,0<=c<k. Among4304total explicitly tested candidates,
the best replaced the last request by1355/1536 and attainedC1169/186624.
This is an already used coordinate, so the gain came from refreshing
an earlier point AFTER its parents had improved, not from adding a new
coordinate. All prices and the finalcover were recomputed on that
same chronology. Subsequent joint optimization reachedC173/27648.
It still has40actions and parent cardinalities<=2/3; finalcover957subsets.

Artifacts: scratch-root-oct26-order-mutation-40-lab.json,
scratch-root-oct26-parent-position-mutation-40-lab.json,
scratch-root-oct26-mutated-topology-policy-40-lab.json. The finite
improvement suggests studying refresh dependencies as well as new-point
generation. It does not prove a uniform refresh schedule with o(k²)
actions. Ordinary gap repetitions remain inert; repeated CIRCLE points
here compile to potentially DIFFERENT integer gap representatives as
the retained state changes. These must not be conflated.

In the final code the refreshed coordinate is request34's1355/1536.
Request33 at587/768 has price1/1536, request34's earlier price is
7/4608, and request40 has the same coordinate as34 but price5/6912.
Its2-parent is request33; its3-parent is the positive sum of33and34.
Thus the refreshed price is exactly
max((1/1536)/2,((1/1536)+(7/4608))/3)=5/6912,
a factor10/21 of the old price. This calculation uses the updated
chronological prices, not an independent optimum at the final pass.

Independent DR compilation onq8192 gave40passes and conductor471133;
fresh8192-entry Dijkstra agreed. TO3's height recurrence was checked
against3different40action certificates (120heights), with all existing
heights already at the fixed-chart maximum. Saved
scratch-root-oct26-mutated-code-height-audit.json. No uniform refresh
count theorem or global sorting improvement follows from this example.

## Fixed-dictionary calibration before extrapolating refresh

scratch_root_oct26_fixed_dictionary_refresh.py extracted the39distinct
coordinates of the final40word and performed four actual sequential
tight sweeps, with all previous state retained. Completed cumulative
action counts39,78,117,156 have respective exact heights
1727/248832,9989/3981312,897274279/743008370688,
197043057323/361102068154368. Finalprofile13125pieces. This is
positive finite continued refinement, but no uniform improved action
count is proved by it. Source40's special finalrepeat was removed by
dictionary deduplication, so the first sweep is a39word, not the old40.
Results: scratch-root-oct26-fixed-dictionary-refresh-lab.json.

A finite rational dictionary of denominatorD can never yield cover
height below1/D by these actions: all subset centers remain on the
D-grid, prices are nonnegative, and d(s)>= {D*s}/D. Thus refining
prices on a fixed dictionary is not by itself a construction at all
precision levels. This lower statement concerns that fixed support,
not all schedules and not a stopping result.

There is a checkable stronger support-specific diagnostic. If a
positive integerb has {b*x}<1/2 for EVERY dictionary pointx, then
f(s)={b*s}/b is a lower invariant for the entire refresh history.
Initially f(s)<= {s}. Also f is subadditive, f(2x)=2f(x), so
the tight newprice is at leastf(x); min-plus addition of the new
point therefore preserves d>=f. Consequently the full support has
height at least1/b at every finite stage. For this dictionary,
D746496 andb470016 passes the criterion. Exhaustive integer scanning
over1..D found470016as the first qualifyingb, with the only other
qualifying values497664,718848,746496. The proof only needs the
explicitb, not minimality. This rules out unlimited precision on that
ONE dictionary; it does not exclude designing new supports as k grows.

The next constructive task must change the coordinate dictionary as
well as refresh its prices. Neither these finite sweeps nor the lower
invariant supplies the desired growing short-code family.

## 2026-10-27 full suffix and coarse-grid calibration

The current40action code was compiled onq32,128,512,2048,8192.
After its actual acquired semigroup, execute all missing2,3-smooth
gaps below the actual conductor, descending. Each suffix pass has
true2g/3g parents and the final semigroup is N_0. The respective
prefix/suffix counts are29+7,39+24,39+44,40+70,40+106.

For any fixedq this is a complete Fix(q,q+1) macro with at most
pN/2 moves on lengthN. Reusing it in the genuine q,q+1 coarse grid
gives the valid matching-pass certificate whose N(lnN)^2 leading
move coefficient is p/[4 lnq ln(q+1)]. For the above choices these
are approximately0.743,0.668,0.533,0.473,0.450. The analogous Pratt
matching certificate has coefficient1/(4 ln2 ln3), approximately0.328.
Therefore these PARTICULAR full-word certificates do not improve even
that baseline constant. This is NOT a lower bound on the candidate's
actual worst moves; a joint-history fee may be smaller. Comparisons
and scans have not been removed by this calculation.

Decision: stop polishing this one40action instance as if a local C
gain were a whole-Shellsort improvement. The useful remaining work is
a growing short-code construction or a genuinely shared actual move
bound across the executed word. The DR/TO interfaces remain available;
their existence does not resolve that main obligation.
