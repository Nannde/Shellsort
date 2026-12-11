# Optimize the actual whole-word merger cost, with immutable-prefix witnesses

**Proof-frontier correction:** the listed finite optima through N385 were
already covered by the registered Oct11 theorem through N1539. These new
computations are independent rechecks, not new optimum values. The m256
UNKNOWN below is only this solver's resource outcome; its optimum1215 is
already proved. See `scratch-root-oct28-fold-authoritative-frontier.md`.

2026-10-28. Exact finite optimization for the TWO-SORTED input class.
This uses the established actual fold theorem and new irrevocable-cost
pruning; it does not assert an asymptotic merger formula or an unrestricted
Shellsort optimum. Budget exhaustion remains UNKNOWN.

## MO1. The objective is actual successful moves

For a fixed reduced decreasing odd word w ending1 and m=floor(N/2), the
established exact original-input theorem gives

    V_m(w)=max_(1<=j<=m) [S_w(j)+(m-j)A_w(j)],
    S_w(j)=sum_(e=1)^j A_w(e).                         (MO1)

Each term is attained by the SAME actual two-sorted rank-word template
B^j(AB)^(m-j)A^j, with a final A for odd N. All ranks and passes refer
to one real original input. FormulaMO1 counts every successful insertion
shift, not comparisons, scans, net displacement or maximum action alone.

Every merger word may be reduced to a decreasing odd subset ending1:
even passes are inert, and after an odd q-pass all larger odd gaps are
held by the retained2 andq orders. Gaps>=2m+1 are inert on all relevant
edge trajectories. Thus enumerating odd gaps3,...,2m-1 covers EVERY legal
merger word for moves, including originally nonmonotone/repeated words.
This reduction is restricted to actual two-sorted inputs.

## MO2. An irrevocable lower bound for each extension branch

Build the word backward from suffix u=(1), prepending successively larger
odd gaps. If the next gap is p=2r+1, all starts0,...,r are fixed by p and
by every possible still-larger outer gap. For ANY completion of this
branch, the actual costs therefore satisfy

    V_m(completed word)
       >= max_(1<=j<=r) [S_u(j)+(m-j)A_u(j)].           (MO2)

This is a maximum of genuine original-input costs, not a sum of different
input maxima. If an already known complete word has worst cost B and the
right side>=B, this entire branch cannot produce a strictly better word.
For fixed u, increasing p only enlarges the j-range, so once MO2 rejects
a p it rejects EVERY larger p at that node.

After forming v=(p,u), every possible next larger odd gap is at leastp+2,
and fixes all starts0,...,r+1. The stronger post-transition bound is

    V_m(completed word)
       >= max_(1<=j<=min(m,r+1)) [S_v(j)+(m-j)A_v(j)]. (MO3)

The added boundary point matters. It carries the actual1+A_u(r) action,
and its contribution cannot be repaired by ANY outer continuation. MO3
gives a second safe rejection before recursion.

The current suffix by itself is also a legitimate complete merger word;
evaluate MO1 to update the best known upper. Finite witnesses may seed
that upper (powers3, odd powers2 plus/minus1), but their optimality is
NEVER assumed. The search either exhausts all branches not excluded by
MO2/3, giving an exact minimum, or stops at its resource budget and returns
UNKNOWN with only the valid incumbent upper.

Canonical memoization uses the largest gap and its central action profile
from CP1. Equal keys have equal entire action functions and equal extension
domains. An incumbent bound only decreases during search: a branch pruned
earlier at a larger upper remains prunable at a later smaller upper.
Thus memoization does not invalidate the optimality proof.

## MO3. Completed exact finite values and explicit optimal words

The same minimum applies to lengths2m and2m+1 by MO1:

|m|Actual lengths|Exact minimum worst moves|One optimal complete word|
|---:|---|---:|---|
|4|8,9|7|7,3,1|
|8|16,17|18|15,7,3,1|
|12|24,25|30|15,7,3,1|
|16|32,33|42|27,9,3,1|
|24|48,49|71|27,9,3,1|
|32|64,65|103|27,9,3,1|
|48|96,97|167|81,27,9,3,1|
|64|128,129|231|81,27,9,3,1|
|96|192,193|388|81,27,9,3,1|
|128|256,257|548|243,81,27,9,3,1|
|192|384,385|868|243,81,27,9,3,1|

Some displayed words contain a gap inert at their stated size; deleting it
does not change moves. They are not claimed comparison-minimal. Several
entries agree with old heuristic findings; the new claim for these sizes
is exhaustive optimality over ALL reduced merger words, not rediscovery
of a cheap candidate. The optimum word need not be unique.

At m=256 (length512/513), the20-second search limit produced UNKNOWN,
with valid upper1215 from(243,81,27,9,3,1). No matching lower or optimum
is claimed for that run. A previously weak unseeded m192 interrupted
search was superseded by a COMPLETED run after adding explicit valid
initial upper words; this is not a restart of a live process.

These values do not prove pure ternary globally optimal, a formula for all
m, or an Omega(NlogN) move lower. The all-size merger bound still retains
the previously proved first-active branching gap. A completed finite
optimizer is evidence to guide the analytic work, not permission to
extrapolate the table.

## MO4. Independent verification

`scratch_root_oct28_fold_move_optimizer.py` implements MO1--3 and honest
time/node budgets. `verify_root_oct28_fold_move_optimizer.py` uses an
independent absolute-remainder action evaluator and enumerates EVERY
odd-gap subset for all m<=16:65535 words total. Their exact minima match
the pruned search. It further executes4706 ordinary two-sorted inputs
exhaustively through length14 and1168 literal ordinary attainer histories
at the larger exact sizes, for BOTH even and odd lengths. The actual
insertion moves match MO1 and the returned optimum values. All checks pass.

The larger optimality proofs are completed search with the analytic
pruning lemma, not enumeration of all ordinary inputs. The witnesses
and exact fold theorem justify using MO1 for all those inputs. The
verifier does not claim to independently enumerate every large word subset.

## MO5. The proposed scalar invariant was not promoted to a theorem

This turn also considered2r-z<=(3^H-1)/2, where H and z are a profile's
prefix maximum and last maximum. It passes finite actual-word checks but
is UNPROVED. Even nonnegative unit-slope abstract curves satisfying that
inequality at every original prefix, with geometrically separated unit-
action locations and their required local reflection identities, need
not preserve it after a new reflected segment. Thus those scalar/local
conditions alone do not form an induction class. No hypothetical curve
has been passed off as a realizable Shellsort action counterexample.

The useful change is to optimize the true original-input objective MO1
directly while searching for stronger realizable-profile constraints.
Main deterministic Shellsort asymptotics remain active and unresolved.
