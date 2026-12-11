# Reordering a complete target set by true ready-donor coverage

2026-10-27. A legal compiler with a finite diagnostic, not an improved
global fee theorem. Extends the earlier PD sequential replacement by
permitting coverage of any currently feasible subset of a fixed source
word's requests. The source word is used only as an existence witness
for progress, not as the order of the new execution.

## GC1. All-size progress and output preservation

Let S0 be a genuinely held numerical semigroup and d1,...,dm a fixed
word whose every pass is genuinely 2/3-ready from S0 and its preceding
requests. Let D be its distinct requests. In a new actual state S,
remove all requests already in S. If a request remains, the first
unheld request in the original ordering is 2/3-ready: all preceding
requests are in S, so both of its original positive parent proofs
remain valid. Thus some current ready gap can always advance coverage.

Choose any current ready x covering at least one remaining request,
where coverage means d-x in S. Execute its actual complete insertion
pass. PD gives the exact new state S union (x+S), so every counted
request really becomes held and no old order is lost. Repeating reaches
a state containing every original requested order in at most |D\S0|
passes. The chosen x need not equal any request and need not share its
residue modulo a held modulus H. Every choice depends only on retained
orders, hence the resulting complete schedule is input-independent.

Each real pass is matching: W<=n/2, scans<=n, C<=W+scans, TOTAL<=3n.
This includes requests that are vacuous at a particular finite length;
they can be omitted there. The original acquisition of S0 is separate.
Only the final held-order certificate is preserved, not the numerical
array produced by the original word or its intermediate checkpoints.

With a held H and exact Apéry vector w, enumerate the smallest positive
ready x in each residue r:

    b=max(1,ceil(w[2r]/2),ceil(w[3r]/3)),
    x=r+H*max(0,ceil((b-r)/H)).

Candidates already in S cannot cover an unheld request and are removed.
Every larger ready candidate in the same residue has weaker coverage,
because its difference from x is a nonnegative H multiple. This finite
candidate list is complete for one-step coverage. After selecting x,
use the synchronous exact update w'[r]=min(w[r],x+w[r-x]).

## GC2. The optimization boundary

The diagnostic chooses either maximum current target coverage (breaking
ties by smallest x), or the smallest feasible x. Unlike sequential PD,
neither policy is required to cover the first outstanding request.
Recompute the ready candidates and remaining target set after every
actual pass. Static set-cover approximation statements do not directly
apply: future candidates and future difference certificates change with
the state. Greedy current coverage is not claimed globally optimal.

The source here is the complete ternary helper support of the proved
single-far word. Its last near-H valuation table is therefore retained,
giving its existing conductor and DEC output certificates. The source
word already proves only O(h^2) helper count, and GC1 does not improve
that asymptotic count. Selecting the shorter of the baseline and the
compiled word is legitimate offline, but adds no rate theorem.

## GC3. What the new diagnostic changed

`scratch_root_oct27_global_ready_cover.py/.json` checks 22 words for
h=4,6,8,10 and several depths. At h10,t3, unrestricted current coverage
uses50 passes versus63 in the original positively pruned word. At
h10,t5 it uses38 versus45. But at h8,t5 it uses29 versus28, and at
h10,t10 it uses32 versus31. Thus removing the current-request constraint
can expose extra sharing, while this greedy rule can also lose useful
chronology. There is no evidence here for a uniform growing-factor gain.

These diagnostics do not strengthen the already proved global
complexity bound. A next positive theorem must price the changing
coverage sets over the whole acquisition, or replace the static source
support by a cheaper output-directed state. Repeating only these small
constant improvements is not a solution of the requested problem.

A second file `scratch_root_oct27_global_ready_cover_larger.json` checks
four additional maximum-coverage words: h12,t3 uses69 versus88 pruned
passes, h12,t5 uses61 versus68, h14,t3 uses90 versus125, and h14,t5
uses87 versus96. These retain the same finite-only boundary.

`verify_root_oct27_global_ready_cover.py/.json` uses independent Dijkstra
Apéry recomputation at512 states of the original22 words and32 fresh
literal histories, including lengths exceeding H^2 for small H. It
checks1242 true parent orders over621 actual passes, recording54825
moves,700635 comparisons and652486 scans. The original H,H+1 entry
cost is separately1080133 TOTAL. All checks completed successfully.

For a baseline count guarantee, one may take the positively pruned
original ready word itself as the source D. Its held-order closure
contains the skipped original helpers too, so the output proof remains
valid and GC1 gives at most that pruned word's length. The above count
policy instead scored the full redundant helper support; that is why
its selected word can exceed the positively pruned baseline. Neither
choice yields an improved uniform asymptotic bound without another
whole-acquisition argument.
