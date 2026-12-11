# Semantic matching scope and scan-optimal multiple-gap macros

2026-10-28. Scope clarification and executable finite compiler. The exact
prefix-image and universal matching criteria are OLD HC1--3 / section210,
not new results. MR1's same-endpoint move domination is also reused.
The all-schedule asymptotic objective remains unresolved.

## SM1. Universal matching is exactly the fundamental model

For a fixed prefix P, let S contain its additive closure and every distance
at least N. The image of P on all distinct ranked inputs is EXACTLY Fix(S):
preservation proves containment, and every common fixed point is its own
original-input preimage. This is HC1, with no unpaid-prefix inference about
the COST of reaching other preimages.

HC3 says a noninert gap g has a matching pass on every such actual output
if and only if 2g and 3g belong to S. If either parent is a hole, HC3 gives
one ordinary input fixed by the whole prefix whose g-insertion makes at
least two successful exchanges. It is therefore not a matching pass.

Consequently, in a fixed word whose EVERY pass is matching for EVERY
original input, deleting requests already in S leaves exactly a sequence
of fundamental acquisitions. Deletion does not change any subsequent
array or closure; it removes only deterministic comparisons and scans.
Conversely every fundamental acquisition word has that universal actual
matching property. Arbitrary gap order and repetition are covered.

Thus the FS scan DP is EXACT over ALL universally matching sorting words,
not merely over words whose author happened to choose an additive proof.
There is no stronger universal held-image certificate outside S in this
setting. Source-specific classes and average-cost properties are different:
their reachable images can be smaller, and are not excluded by SM1.

This does not extend HC8's sharp descending scan lower to arbitrary order.
For example (8,6,4,2,5,3,1) at N=12 is fundamental, but sorting its support
in descending order breaks readiness at5 (the representation10=4+6 loses4).
The old arbitrary-order counterexample remains applicable.

## SM2. Exact scans and constant-factor comparisons/TOTAL in this class

Write F_N for the FS minimum scan bill from the empty prefix. SM1 yields

    min_(universally matching sorting w) B(w) = F_N.       SM1

For a runner of length l in a matching pass, let w be its number of swaps
and r indicate that the first pair is swapped. Literal complete insertion
has c=l-1+w-r comparisons. Removing the first pair when present shows
w-r <= floor((l-1)/2). Hence on every input of any matching word,

    B <= C <= (3/2)B,       2B <= TOTAL <= 3B.            SM2

The TOTAL upper is FS2, including unequal runner lengths and termination
at the first site. The lower uses C>=B and W>=0. Therefore the minimax
objectives restricted to universally matching words satisfy

    F_N <= min_w max_x C(w,x) <= (3/2)F_N,
    2F_N <= min_w max_x TOTAL(w,x) <= 3F_N.               SM3

No optimal asymptotic estimate for arbitrary-order F_N follows. These are
class-restricted optimization equivalences. MR3 separately permits this
class without loss for unrestricted MOVES, but does not preserve scans
or comparisons; combining those statements must not identify their
unrestricted optima with SM3.

## SM3. Quotient state for an exact, endpoint-preserving macro

Fix an ACTUALLY executed prefix with closure S and a target gap g<N.
Restrict helper gaps to positive multiples kg. Put

    L=1+floor((N-1)/g),
    M={k>=0: kg belongs to S}, including every k>=L.

If g is already held, the optimal macro is empty. Otherwise define a
state-dependent optimal price J(M), ending when1 belongs to M, by

    J(M)=min_k [N-kg+J(M union (k+M))],                 SM4

where 1<=k<L, k notin M, and 2k,3k belong to M. The state is truncated
below L. This update is exact since all multiples ak for a>=2 already
belong to M. Its price N-kg is the true scan count, including unequal
physical runner lengths; replacing it with g times a rounded runner
price would be wrong when g does not divide N.

The quotient loses no needed information. On adding helper kg to S,
an integer tg has representation s+a kg only if s itself is divisible
by g. Hence the new quotient is exactly M+k N_0, equal to the SM4 update
for an eligible helper. Nonmultiple prefix generators are fully retained
through their sums that lie on this ray.

SM1 applied to the full prefix, followed by this quotient identity,
proves that SM4 considers EVERY universally matching multiple-gap macro.
If g was missing, a macro with the direct g-sort endpoint must acquire
g-order. Additive closure cannot generate g from new multiples >=2g and
old S, since any expression using a new generator would exceed g.
It must explicitly execute g. After that all multiple helpers are inert,
so they can be discarded. Every admissible macro is therefore a path
to the stated terminal state. Conversely each path gives a valid macro.
The finite acyclic recursion gives the EXACT minimum scan price in this
compiler class. The largest missing multiplier is always eligible, so a
completion exists. Exhausting a resource limit returns UNKNOWN, not an
optimal word.

Every helper stays inside each original g-runner, and terminal g sorts
that runner's unchanged key multiset. Thus the entire ordinary endpoint
is exactly the direct g-pass endpoint, for ranked or binary inputs.
Each successful helper exchange reduces the ORIGINAL runner inversion
count by at least one. Summing on the actual evolving macro gives

    W_macro(x) <= W_g(x) for every same entry x.          SM5

This is MR1; it is not a comparison-count dominance claim. All helpers
and scans are executed and paid. When macros replace every requested
pass of an arbitrary fixed original word, induction gives identical
arrays at EVERY original pass boundary and cumulative pointwise move
nonincrease. The closure at each such boundary is also unchanged, so
every next optimized macro uses the correct original prefix S.

This implementation optimizes each macro's scans independently. It does
not optimize the resulting actual move vector. The later endpoint rigidity
theorem ER proves that active nonmultiple helpers are impossible for an
exact conditional pass refinement; SM6 below consequently removes the
previous restriction to an assumed multiple-gap compiler class.

## SM4. A strict finite saving and its limits

At N=9 after the real prefix gap5, targeting gap1 gives:

| Matching macro | Gaps | Scans |
|---|---|---:|
| Semigroup-aware recursive 2/3 compiler | 8,4,6,2,3,1 | 30 |
| Exact SM4 optimizer | 6,3,4,2,1 | 29 |

Gap3 has6 held and9 vacuous; after6 then3, the original5-order gives
gap4 its parent8=3+5, and gap2 has4 and6 held. All parents are genuinely
available at their chronological checkpoints. The optimized word is
nonmonotone. Direct gap1 alone has scans8, so this is a saving between
matching compilers, NOT a scan saving relative to the original request.
Including prefix5 gives scans33 versus34 for the two compiled words.
Neither beats the full Pratt scan optimum30 at N=9.

At N=27,g=3, prefix15, the scaled optimized macro18,9,12,6,3 costs87.
At N=26 with the same target and prefix it costs82; at N=28 an extra
27 request appears and the optimum is93. The exact finite boundary
weights affect the selected word and remain in the recurrence.

## SM5. Reproducibility and research boundary

Implementation: scratch_root_oct28_optimal_matching_macro.py.
Independent audit: verify_root_oct28_optimal_matching_macro.py.

The audit compares the quotient bitset recursion with a separate Dijkstra
search on FULL sets of physical held distances, using repeated pair-sum
closure. Across N2..12 it checks378 states and3833 exact macro optima.
It additionally checks201670 literal macros, including unequal runners,
and177950 matching passes. Complete nonmonotone/repeated words on1200
distinct-rank histories and1536 binary histories verify11856 original
word boundaries, unchanged endpoints, exact closure, matching parents,
pointwise moves, and actual C/scans/TOTAL. A forced resource-limit case
returns UNKNOWN. The JSON records PASS.

These finite checks validate the compiler and accounting. They do not
prove a growing scan saving or any improved all-size sorting complexity.
The all-size proof above clarifies the exact universal-matching search
domain and supplies a usable finite scan optimizer. The main unresolved
task remains a whole-history upper or matching lower for the original
all-schedule objective; it is neither completed nor externally blocked.

## SM6. Global scan optimum with every original boundary prescribed

This deduction uses the completed conditional endpoint characterization in
scratch-root-endpoint-refinement-rigidity.md. It is a new scope extension
of the existing macro optimizer, not a new asymptotic sorting upper bound.

Fix an arbitrary original word w=(g_1,...,g_p), and let S_j be the additive
closure after its first j requests, with the vacuous tail included. A
refinement is a fixed concatenation Q_1...Q_p such that, for EVERY original
input and EVERY j, its output after Q_j is exactly the original output
after g_j. Empty macros are allowed. Require every actually executed helper
to be universally matching on its real preceding image.

Let f_N(S,g) be the exact minimum scan price from SM4. Then the optimum
over ALL such refinements, initially allowing arbitrary helper gaps, is

    B_checkpoint(w)=sum_(j=1)^p f_N(S_(j-1),g_j).    (SM6)

Proof of the lower: the original prefix image is exactly Fix(S_(j-1)).
Equality at the preceding boundary gives the same entire image to macro
Q_j. Thus Q_j must equal the direct g_j-pass on all of Fix(S_(j-1)), not
only on some selected representative inputs. ER forces every active helper
to be a multiple of g_j; SM1 forces its matching parents to be held. Hence
Q_j has price at least f_N(S_(j-1),g_j). Add these actual scan bills.

Proof of attainment: choose a scan-minimal SM4 macro separately for each
request. Each has the identical direct-pass endpoint and final closure
S_j. Induction supplies all original boundaries on the same input, so the
concatenation attains the sum. Helpers cannot acquire an extra usable
order beyond S_j: exact equality of the complete boundary images would
otherwise say EVERY member of Fix(S_j) holds that order, contrary to the
OLD exact-image/poset witness criterion. This also rules out hidden shared
acquisition benefits between different macros in this prescribed class.

The sum does not combine independent input maxima. Each summand is a
deterministic scan count, and the constructed word has cumulative
pointwise W_refined<=W_original at each specified boundary by OLD MR.
Scans, comparisons and TOTAL of helpers are all actually paid.

Let C_checkpoint and T_checkpoint be the minimum worst-input comparison
and TOTAL costs within this same refinement class. Matching accounting gives

    B_checkpoint <= C_checkpoint <= (3/2) B_checkpoint,
    2 B_checkpoint <= T_checkpoint <=3 B_checkpoint. (SM7)

The scan-optimal compiled word therefore approximates both actual minimax
objectives in this class within factor3/2. This is NOT a factor3/2 comparison
with the original word, nor an unrestricted algorithmic approximation to
the unknown best Shellsort schedule. The macro DP can be exponentially
large, and it does not allow changing the prescribed intermediate arrays.

At N9, preserving the boundary after original prefix5 in word(5,1) forces
minimum compiled scans33, attained by(5,6,3,4,2,1). Preserving only the final
sorting boundary, represented by original word(1), allows minimum30,
attained by(6,3,8,4,2,1). Thus a concrete fixed boundary can strictly
increase the exact scan optimum. This is a finite example, not a growing
separation or a new all-size lower.

## SM7. Implementation and independent unrestricted-helper audit

The existing module now provides solve_word(n,word,state_limit,seconds).
It returns the concatenated word, one macro per original request, all
boundary indices, and the exact scan optimum only on OPTIMAL. State/time
budgets are shared across all macros. If a macro exhausts its budget,
UNKNOWN returns the failed index and the certified completed-cost lower
bound, without a complete word or an optimal full-price claim. Repeated
and vacuous positive requests, and N1, are handled explicitly.

verify_root_checkpoint_compiler.py independently uses Dijkstra states
(original boundary index, FULL current map on all2^N binary arrays).
Its edges admit ANY gap1..N-1 whose actual runner inversion pairs are an
adjacent disjoint matching on every current binary output. It does not
restrict helpers by divisibility, additive closure, or the ER criterion.
A zero-price checkpoint transition is allowed exactly when the current
full map equals the requested original-prefix map. This exhausts reduced
semantic matching paths; a gap once executed remains held, so active paths
are finite. Identity requests can be discarded without increasing cost.

Thresholding commutes with complete passes, so equality of these full
binary maps is equivalent to equality on all ordinary inputs. Binary
matching tests are complete as well: a nonadjacent runner inversion on
ordinary keys survives some threshold, and overlapping adjacent runner
inversions imply an inverted nonadjacent pair. Such a binary output fails
the literal pair test. This is a semantic oracle distinct from the
production quotient-closure DP.

The audit checks60 original words at N2..7 (including repeats, vacuous
requests and empty words), with identical optimal prices from both methods.
It also executes59120 ordinary histories and checks165536 original
boundaries, cumulative move domination, actual compiled C/B/TOTAL, invalid
input handling, and forced UNKNOWN. All PASS. These checks establish the
finite implementation scope; SM6--7 follow from the all-N proof above.

## SM8. Price of prescribing original boundaries: all-N bounds and an extremizer

Let F_N(S) be the minimum matching scan cost of sorting the whole array
from the actually held image Fix(S). Thus F_N(S)=f_N(S,1), and F_N=F_N({0})
with all vacuous distances understood. For EVERY positive g<N,

    f_N(S,g)<=F_N(S).                               (SM8)

Here is an explicit construction proving the inequality. Take a scan-optimal
matching completion u from S. Multiply each of its requested gaps h by g,
retain the order, and omit gh>=N or gh already held. The original readiness
relations scale: if a parent2h or3h was an additive combination of old S
and earlier requests, its g multiple is an additive combination of gS and
earlier scaled requests. Since S is additive, gS is contained in S itself.
Thus every retained scaled helper has its2gh and3gh orders genuinely held.
Skipping a held helper preserves those premises. The original completion
acquires1, so the scaled sequence acquiresg; alternatively scale its final
positive representation of1. All helpers are multiples of g, hence the
actual endpoint is exactly direct g-sorting. Its final closure is S+<g>.
Every retained helper costs N-gh<=N-h scans. Summing gives SM8, including
unequal runners and vacuous scaled requests. This is a conditional bound:
S must have been acquired in the real prefix, whose costs remain paid.

Also, if S is contained in T, then F_N(T)<=F_N(S): run a completion for S
from T, omitting already held requests. All matching premises still hold,
and it remains a full sorting completion. Thus for a sorting word with p
noninert original requests, SM6 implies

    F_N <= B_checkpoint(w) <= p F_N.               (SM9)

The lower follows because the compiled word itself is a universally matching
sorter from the empty prefix. The upper uses SM8 and F_N(S_j)<=F_N. This
statement counts individual original requests, not merely an arbitrary
number of checkpoints after long blocks; no bound per complex block is
asserted. For fixed p, preserving all those individual boundaries costs
at most a constant factor in the matching scan objective.

There is a second upper independent of p. A reduced compiled matching word
never repeats a gap: after its first execution it is permanently held.
All retained requests are among1,...,N-1, so

    B_checkpoint(w)<=N(N-1)/2.                     (SM10)

This upper is attained by the original descending word d=(N-1,...,1).
Immediately before each g, all requests are larger, so g is missing from
the positive closure. ER forces any macro preserving that original pass
boundary to execute g explicitly, hence to spend at least N-g scans.
The original single g-pass is already matching because2g and3g are held
or vacuous. Therefore each macro has exact minimum N-g, yielding

    max_(fixed sorting w) B_checkpoint(w)=N(N-1)/2. (SM11)

If only the final sorted endpoint is prescribed, the minimum is F_N for
EVERY sorting w. Consequently the largest possible ratio caused solely by
prescribing all original boundaries is EXACTLY

    N(N-1)/(2F_N),                                 (SM12)

which is at least Omega(N/log²N) by the existing Pratt upper on F_N.
This is an all-size separation, not an extrapolation of the N9 example.
The extremal original word itself has quadratic scans, so SM12 does NOT
exhibit an efficient original word made asymptotically expensive by every
matching replacement. The quantitative obstacle concerns rigid boundary
preservation; it does not settle unrestricted optimal W, C or TOTAL.

The existing independent checker now also verifies3455 actual-semigroup/
target cases at N2..12 for the dilation construction, including physical
parent readiness, exact final closure and both scan inequalities. It checks
9913 literal prefix-fixed ordinary inputs for exact target endpoints and
move nonincrease. For N2..18 it checks the exact descending-boundary price
N(N-1)/2 and records the independently established final-only matching price.
All PASS. General SM8--12 follow from the scaling and extremizer proofs,
not from those finite price rows. No new unrestricted complexity bound
or optimum for F_N is claimed.
