# Continuation through 305: exact center matching and the same-order boundary

2026-10-11. Root alone; user explicitly forbids further subagents. No agent
spawn/resume occurred. No Lean source or high-school guide reads. New results
are NOT Lean-verified. Registered proof/verifier/audit bytes are frozen.

Final unrestricted all-word Shellsort optimum remains UNSOLVED. Continue to
respect the Poonen comparison lower Omega(N(log N/loglog N)^2), Pratt upper
O(N log^2 N), and registered unrestricted move lower Omega(N log N).

Important task-state discrepancy: get_goal at the beginning of this turn
returned status=paused, despite prior summary saying ACTIVE and the user's
continue instructions. No update_goal call was made: that tool cannot resume
goals and no completion/blocked claim is justified. User authorized ongoing
research and this turn continued it. Do not fabricate an ACTIVE tool status.

The user corrected an update that put the subsidiary half-hole bound in the
place of the intended second compatibility question. Acknowledged directly:
the main tasks were (1) exact maximum degree at one position via matching,
and (2) whether summing exact center maxima overestimates one common input.
Both have now been answered rigorously and registered as 304. Half-hole is
explicitly secondary. Subsequent 305 checks a concrete possible repair.

## 304: exact matching, nonadditivity, logarithmic separation

Files:
- scratch-root-exact-degree-compatibility.md
- verify_root_exact_degree_compatibility.py
- scratch-root-exact-degree-compatibility-audit.json

For prefix semigroup S, current q-chain length n and index i, left holes
A0={a<=i:aq notin S}, right holes B0={b<=n-1-i:bq notin S}. Conflict
edge a--b iff(a+b)q in S. Exact max inversion DEGREE at the original
position delta_i=|A0|+|B0|-maximumMatching. Not a single insertion's
exchange count: it includes partners on both sides. Add center->selected
left and selected right->center to the FULL physical position DAG; an
independent set implies acyclicity, topo ranks realize at least that set.
A maximum independent set therefore gives exact degree by the upper bound.
Arbitrary nonmaximal independent sets need NOT be the exact incident pattern:
extra partners may be forced. 305 explicitly respects this distinction.

B=(1/2)sum_i delta_i upper-bounds true max pass K, but need not equal K.
N5/P2/q3: delta=(1,1,0,1,1), B2,K1. Reversing both (0,3),(1,4)
creates 3->0->2->4->1->3. Separately attained by (2,0,3,1,4)
and (0,3,1,4,2). N7/P2/q1: delta=(3,3,2,2,2,3,3), B9,K6.

Use established116 expander gaps Q_m subset(m,2m), R=floor(lnm/64),
N=2mR, |S intersect[0,N)|<sqrt(m), true final gap1 K=Theta(Nm).
Each center delta_i>=max(i,N-1-i)-sqrt(m), so B=Theta(N^2) and
B/K=Theta(logN). This strengthens the old pair-inventory boundary to the
exact two-sided single-center envelope, without claiming a new expander.

Secondary half-hole corollary: actual A,B,A+B subset finite chain holes H.
If a*=max A, A and a*+B are disjoint subsets H, so degree<=|H|.
Wq<=floor[(1/2)sum_chains |C||H_C|], hence cofinite quotient genus G
gives NG/2 without symmetry assumptions. Does NOT repair same-order loss.

Audit126prefixsets,N<=7,4092exactcenters,15784compatibleprefixstates,
92095q-passinstances,8492independentstarsets,1638cyclicrejections,
11208longercenterwitnesses. All pass. Frozen after registration.

## 305: full unary-center laws + ALL standard cycle cuts still fail

Files:
- scratch-root-center-laws-cycle-relaxation.md
- verify_root_center_laws_cycle_relaxation.py
- scratch-root-center-laws-cycle-relaxation-audit.json

Candidate reverse hole edges E; U=|E|. At each center allow ANY distribution
of the EXACT incident inversion patterns actually induced by x in Fix(P).
Require singleton edge marginals z_e agree at both endpoints. Also impose
every directed simple-cycle cut sum_(E intersect C)z_e<=k_C-1 in oldDAG+E.
This precisely specified LP has a universal feasible z_e=1/2:

Two exact complete local patterns are all-left-holes-inverted/right-all-correct
and all-right-holes-inverted/left-all-correct. For the first, ALL new deciding
arcs leave the center; for the second all enter it. No return old path to a
selected hole is possible. Topo ranks realize the patterns EXACTLY. Mixing
them equally gives each incident hole marginal1/2. Every cycle needs at
least two reverse edges (one would contradict a hole), so half-point meets
all cycle cuts simultaneously. Thus U/2<=L<=U, weighted nonnegative version
also holds. This extends214.3's ordinary cycle-packing barrier to FULL actual
unary laws, rather than rediscovering that barrier.

On116family U=Theta(N^2), trueK=Theta(Nm), hence L/K=Theta(logN).
N10/P=(5,3)/q1 has U26,K12 (independent DP confirms), so feasible point13
already strictly exceeds K. Do not claim LP optimum exactly13.
Audit11260exactcenterlaws/1538Pqgraphs,483simplesmallcycles,4exactDP/
actualpasswitnesses. All pass. No claim about fixed-order multi-center laws,
rank-distribution constraints, or all strengthened relaxations.

## Registration and next direction

Main through305, ledger156, README/roadmap synced. Aggregate174-305 audit:
462paired/uniquetags,481matchinghashes,zerocontrols. Do not rerun one-shot
scratch-root-register-304.py or305.py. Both experiments have completed;
no background work started.

Next substantive interface must couple MULTIPLE centers' joint states or
common ranks/threshold ideals, while retaining actual prefix+suffix costs.
Check prior106/111/116/126-128/214 work BEFORE reinventing cycle duals or
expected nesting. Full unary laws and all ordinary cycle cuts are now ruled
out for constant approximation on a specific reachable family. This does
NOT prove bounded higher-order laws fail; their possible sufficiency remains
open. Do not call another local constant or exact feedback DP a global
complexity advance. Root continue alone.
