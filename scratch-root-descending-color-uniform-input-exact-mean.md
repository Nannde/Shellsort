# Fixed descending macro colors have quadratic mean on uniform INPUTS

2026-10-14. Root alone. Exact gate probabilities and actual ordinary
macroband input expectation. Not Lean-verified. This probability law
is uniform INPUT permutations, in contrast to399's random WORD law.
No claim to a new general average-case Shellsort lower is made.

## The fixed legal word and its causal rectangles

On2H positions execute the complete standard insertion gaps

    2H−1,2H−2,...,H,

equivalently macro colors d=H−1,...,0. Each chain has at most2 keys,
so the actual successful shifts are the gates L_i,R_j, i<=j, ordered
by decreasing diagonal j−i. Gates of equal diagonal are disjoint.
The initial array is one uniform permutation of0,...,2H−1, sampled
before this fixed word. It evolves without resets or side sorting.

For a target gate(i,j), put a=i+1 and b=H−j. Every causal ancestor
lies among left coordinates0,...,i and right coordinates j,...,H−1.
Indeed a prior gate sharing a left slot has a larger right coordinate,
while a prior gate sharing a right slot has a smaller left coordinate.
Iterating either relation stays inside this a-by-b rectangle. Its
other gates all precede the target, because v−u>j−i for(u,v)!=(i,j)
with u<=i,v>=j. Thus the values presented at the target are exactly
those of the complete a-by-b wavefront process on the initial keys
in this rectangle, with the target as its LAST gate. External gates
cannot influence those values; this is an actual causal restriction.

## The last gate of a complete rectangle

Let n=a+b and rank the rectangle's initial n keys locally0,...,n−1.
Immediately before its last gate, all other cross pairs are ordered.
An ordered cross pair stays ordered as its left value can only decrease
and its right value only increase. If the last gate exchanges A>B,
its left endpoint exceeds every other left key and its right endpoint
is below every other right key. The all-other-cross relations force
every other left key below B and every other right key above A. Thus
necessarily B and A have local ranks a−1 and a respectively.
Consequently numerical last-gate success is EXACTLY success in the
binary threshold with the a smallest initial keys LOW.

At this threshold the number of HIGH left sources equals the number
of LOW right sinks, because there are a LOW keys in total and a left
slots. Binary successful gates select a greedy matching on the complete
eligible source/sink graph. Under decreasing diagonal order its first
eligible gate always joins the smallest-index remaining source and
largest-index remaining sink: that pair has uniquely greatest j−i.
After removing its endpoints the same statement repeats.

Hence the last rectangle corner succeeds iff its INITIAL left key
was HIGH and its INITIAL right key LOW. If both are eligible, they
are the largest-index source and smallest-index sink, so they pair
last; if either was ineligible, binary success there is impossible.
This statement concerns threshold membership, not the original
locations of the two boundary numeric ranks.

Uniform input ranks restrict to a uniform relative permutation on
these n fixed positions. The left corner is HIGH with probability b/n;
conditional on that, the right corner is LOW with probability a/(n−1).
Therefore the target's exact ordinary insertion success probability is

    Pr_INPUT{gate(i,j) succeeds}
       = ab/[(a+b)(a+b−1)],   a=i+1, b=H−j.

No independence between gates or their success indicators is required.

## Sum of the same-input gate fees

For diagonal d there are H−d gates, and their a+b equals H+1−d.
Writing n=H+1−d and summing a=1,...,n−1,

    sum_a a(n−a)/[n(n−1)] = (n+1)/6.

Every successful ordinary shift is counted at its actual gate, so
linearity over this ONE input law yields

    E_INPUT W_(2H−1,...,H) = sum_(n=2)^(H+1) (n+1)/6
                          = H(H+5)/12 = Theta(H²).

The band also makes exactly H(H+1)/2 key comparisons for every input.
It need not finish sorting, but any appended standard sorting suffix
has nonnegative additional cost. Thus any full gap word BEGINNING
with this exact descending top macroband has uniform-INPUT expected
successful shifts, comparisons and total time Omega(N²), N=2H.
This is a statement about the actual initial uniform input. It does
not apply to the same band after an arbitrary preprocessing prefix,
whose output distribution need not remain uniform.

If all gaps>N/2 are processed in this order beginning from uniform
input, this explicitly rules out that family for the secondary target.
It excludes no arbitrary other gap orders, supports, or schedules.
Quadratic full-support comparisons were already known; the new local
content is the exact INPUT-average successful-shift cost and each
gate's conditional causal proof. The proof uses standard threshold
matching/relative-rank symmetry and claims no prior-art priority.

## The two randomizations are sharply different

399's fixed input D_H has random-WORD expectation H, despite a
quadratic deterministic ordering. Here a FIXED descending word has
uniform-INPUT mean H(H+5)/12. These are different rows and columns
of the cost table; one statement cannot be transferred to the other.
Neither supplies a deterministic order with linear worst-case cost,
nor an average-time impossibility for all Shellsort schedules.

## Independent verification

The verifier checks the numerical last-corner criterion against direct
complete rectangular min/max processes on every small permutation.
It separately executes literal complete standard insertion passes on
all bounded uniform macro inputs and records every gate probability.
Every fixed position's causal rectangle is replayed independently.
Exact rational sums and larger deterministic histories test the
identities beyond complete enumeration; they do not substitute for
the all-size causal/threshold proof.

The main matching worst-case bounds and secondary existence of some
uniform-INPUT expected TOTAL O(NlogN) gap family remain OPEN/ACTIVE.

Completed independent audit:12806 complete rectangular numeric
permutations and15 exact rectangle probabilities;41066 complete
uniform macro input permutations,20 gate probabilities and407594
causal-rectangle checks;12720 larger numeric causal checks and699
exact rational summations. All final checks passed. Larger samples
are only checks; the all-size expectation follows from the causal
and binary last-corner proof.
