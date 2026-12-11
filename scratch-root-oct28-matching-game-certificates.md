# Exact finite move games: audited deterministic and randomized values

2026-10-28. Finite evidence for the unresolved deterministic move optimum.
This does not settle an asymptotic bound, and these values are not used as
an extrapolated theorem. The purpose is to distinguish rounding losses
from numerical optimization errors on the exact all-word move domain.

## Domain and transfer to all legal words

Let A_N consist of all permutations of1,...,N-1 ending in1 and satisfying
the precedence2g,3g before g whenever those parents are<N. Each pass is a
true matching, because its two orders have actually been acquired.
The earlier pointwise compilation theorem MR1--3 proves

    min_(all legal words) max_x W(w,x)=min_(w in A_N) max_x W(w,x),

and the identical equality for distributions over words: compilation
depends only on the word and never increases its moves on ANY input.
Thus exhaustive enumeration of A_N computes the unrestricted finite
move objectives, not only a heuristic subfamily. This equivalence does
NOT apply to comparisons or scans; all words in A_N scan N(N-1)/2 sites.

An initial exploratory enumeration permitted inert gaps after1. The final
certificate restricts to1 LAST exactly as in A_N. The optimal values agree,
but the final files use the correct canonical domain and explicit witnesses.

## Exact results

| N | All original inputs | Words in A_N | Deterministic move minimax | Randomized move minimax |
|---|---:|---:|---:|---:|
|4|24|2|4|3|
|5|120|3|6|4|
|6|720|12|8|23/4|
|7|5040|25|10|29/4|
|8|40320|150|13|346/39|

All fractions are exact rational certificates. The ratios are not monotone
in this range; nothing here supports a claimed asymptotic integrality gap.
In particular no stronger-than-NlogN universal deterministic move lower
follows from this table.

At N=5, a particularly short optimal randomized certificate is
half of(3,4,2,1) and half of(4,2,3,1). Its worst expected moves are4.
A dual distribution supported on(1,3,2,4,0) and(1,3,4,0,2), each with
probability1/2, charges EVERY one of the three complete parent-ready
words at least4. Every deterministic word has an input paying6.
The full records at the other sizes are in the certificate JSON.

## Verification independent of discovery

`scratch_root_oct28_matching_game_probe.py` discovers mixtures with a
numerical linear program. It constructs stage costs by counting runner
inversions and sorts whole runner slices. Its output is marked
DISCOVERY_ONLY, and is NOT itself a proof.

`verify_root_oct28_matching_game.py` imports no optimizer or probe code.
It independently enumerates all parent-precedence permutations ending1
and all original numeric permutations, then performs standard insertion
with actual successful shifts, using masked array operations only to
execute different original inputs in parallel.

The candidate fractions are parsed as exact rationals. After clearing a
common denominator, it checks, in exact integer arithmetic:

1. all primal word weights and dual input weights are nonnegative and sum1;
2. the primal expected cost is<=the certified value on EVERY original input;
3. the dual expected cost is>=the same value for EVERY word in A_N;
4. each word's literal maximum, its actual maximizing original witness,
   and the minimum of all those maxima.

At N=8 the denominator is312, with randomized value346/39. The complete
primal and dual equality is checked against40320 inputs and150 words.
No floating-point tolerance is used in the certificate inequalities.
All five games pass. The final audit stores a worst-input witness for
every deterministic word, not merely for the selected minimizer.

Commands:

    python scratch_root_oct28_matching_game_probe.py
    python verify_root_oct28_matching_game.py

Only these new scratch files are written; registered old verifiers and
their audit hashes are untouched.

## Consequence for the next research action

The exact games demonstrate conflicting whole-input cost vectors beyond
the N4 two-word example, but they do not show how to round an arbitrary
large-N mixture with a controlled loss. Separately, the already proved
`scratch-root-oct27-sparse-band-drift-obstruction.md` rules out the proposed
constant-size, all-input, one-scale drift support. Thus neither rounding
each stage independently nor extrapolating this finite table supplies
the main theorem.

The next viable obligation remains whole-history: either control the
deterministic loss of choosing a single parent-ready order using actual
rank/residue interactions, or construct a word-dependent original input
lower beyond the common atom source. The random minimaxTheta(NlogN)
result also means a SINGLE fixed input law cannot certify a larger lower
against ALL words: averaging its costs under the good word lottery would
contradict that lower. A valid stronger deterministic lower must retain
its dependence on the chosen word, rather than seek one universal law.

No final complexity conclusion is claimed here. Main goal remains active;
the strict-average construction retains its separate stated guarantee.
