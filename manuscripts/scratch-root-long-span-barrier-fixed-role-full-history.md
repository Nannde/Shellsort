# A paid long-span barrier fixes roles in every full-support dyadic band

2026-10-14. Root alone. Actual ALL-input random-WORD expectation
bound, not deterministic worst-case matching and not average TOTAL
NlogN. New result not Lean-verified. Reuses194's fixed-role harmonic
lemma; the new step is the exact complete-chain/band reduction under
the genuinely completed larger support. No prior-art novelty claim.

## The entry condition is obtained by actual preceding passes

Execute ALL gaps1,...,N-1 in descending dyadic bands, arbitrary order
within each band. At entry to a band[m,min(2m-1,N-1)], EVERY gap>=2m
has actually been completed. Classical order preservation keeps all
of them held. Thus every ordinary inversion has physical span<2m.
For the top incomplete band this is vacuous but still true since
N<=2m. No paid prefix is discarded; its actual work stays in the
whole word, and induction applies band by band.

This span barrier is preserved even during each successful inverted
exchange. Any newly created inversion after exchanging positions u<v
comes from an original inverted pair of strictly larger physical span:
an incoming inversion at u inherits the old pair ending at v, and
an outgoing inversion at v inherits the old pair starting at u.
The other orientations lose inversions rather than create them.
Therefore maximum physical inversion span cannot increase under ANY
successful inverted exchange. It is not necessary to assume previous
individual gap orders hold at unfinished insertion microsteps.

## A complete insertion pass in this band is exactly a matching

Fix g in[m,2m). At a band checkpoint, no pair of chain elements whose
chain-index distance>=2 is inverted, since its physical span>=2g>=2m.
Hence all entry g-chain inversions are between adjacent chain positions.
Two adjacent inversions cannot share a chain vertex (they would create
an inversion two steps apart). Swapping an inverted adjacent pair
creates no new chain inversion: every external neighbor is compared
to an endpoint formerly two or more steps away. Thus standard gapped
insertion makes exactly ONE swap for EACH entry physical pair
(i,i+g) that is inverted, with these successful pairs disjoint.

The complete pass is therefore EXACTLY the simultaneous min/max
operation on that matching. It may make additional failed comparisons,
which remain paid; this reduction identifies successful shifts only.
The matching can be determined by the actual array at pass entry.
There is no approximation based on a guessed short chain length.

## All future successful band edges are in one fixed bipartite graph

At the entry to the WHOLE band, let G_x contain every inverted
physical pair (i,j) with m<=j-i<2m that is a supported gap in this
band. Its orientation is always smaller physical position->larger.
No vertex has BOTH an incoming and an outgoing inverted edge: a
two-edge directed path would have total span>=2m and imply a forbidden
long inversion. Thus G_x is bipartite with fixed source and sink roles;
unused vertices are isolated. For each gap color, its edges form a
matching since a vertex has at most one outgoing OR one incoming edge
of that physical length.

No previously ordered BAND edge can become inverted during a band
success. If vertex u decreases by a success with v>=u+m, an earlier
possible band neighbor l<=u-m has l->v span>=2m, so its current value
is below the new value at u. All outgoing edges from u only improve.
The symmetric case v increasing cannot acquire an outgoing inverse,
because v's later neighbor k has u->k span>=2m. Incoming edges to v
only improve. The span barrier remains valid at all microsteps.

Consequently every later success lies in the SAME initial G_x;
source values only decrease, sink values only increase. Omitted
initially ordered edges stay ordered and have zero moves. The actual
complete band is EXACTLY a once-per-color fixed-role proper-colored
bipartite compare-exchange process on G_x. This closes194's role-change
obligation specifically for the full-support completed-long-span
entry condition, not for arbitrary sparse-prefix states or arbitrary
long insertion chains.

## Conditional harmonic budget applies to the SAME whole input

Uniformly permute the gaps inside each band, independently of earlier
bands and the input. Conditional on its actual band-entry array,
194's already proved global-round harmonic lemma gives

    E W_band <=min(sum_(i in sources) H_deg(i),
                  sum_(j in sinks) H_deg(j))
             <=floor(N/2) H_m,                         (1)

where H_m=sum_(a=1)^m1/a. A vertex has at most m initial inverted
neighbors in either direction, and the two role sets are disjoint.
No independence of vertex success counts is asserted. Conditional
next-color selection is uniform; future-first-success partner values
are NOT assumed uniform. Roles are fixed by the proved barrier.

Let K=floor(log2(N-1)), so bands have m=2^k,k=0,...,K. Conditional
expectation and the actual paid prefix yield, for EVERY ordinary
initial permutation x,

    E_WORD W_Q(x)<=floor(N/2) sum_(k=0)^K H_(2^k)
       <=floor(N/2)[(K+1)+(ln2)K(K+1)/2]
       =O(N log^2 N).                                 (2)

The input never changes between bands except by actual insertion
passes. There is no sum of unrelated stage worst-source inputs.
This independently recovers a Pratt-order MOVE bound for this random
full-support order law, but is not a better deterministic worst-case
bound than classical Pratt, nor a solution of unrestricted move optimum.

For ANY fixed input distribution, including uniform permutations,
averaging(2) over inputs and choosing one word gives a deterministic
full-support word whose EXPECTED moves under that distribution are
O(Nlog²N). This does not exchange max_input and E_WORD. A single
input-uniform deterministic worst-case word is NOT obtained.

## The comparison and exponential-risk boundaries remain substantive

The full support scans N(N-1)/2 on every input, so(2) supplies no
O(Nlog²N) comparison or TOTAL-time bound for this architecture. The
user's secondary average TOTAL NlogN question therefore is not answered.
Repeated passes, if present, add comparison scans but are move-inert
once their gap order holds; the random word considered here uses
each gap once.

386's same fixed atom has an unconditioned random law exponential
moment lower of quadratic order at fixed lambda. That remains
consistent with(2), which is an expectation, and prevents naively
upgrading(2) via a small fixed-lambda risk budget to a simultaneously
good word for all N! inputs. A useful all-input word selection proof
needs a different law, sharper structural support, a proved direct
deterministic budget, or a new joint risk estimate.

Minimum-first then ascending-rest orders remain quadratic on193/195's
internally descending macrohalves. Entry long-span barrier alone does
NOT force linear work in a band:194 gives harmonic expectation under
uniform colors, while bad deterministic color orders can cost Theta(N²).
The accurate next missing ingredient is ORDER control of the fixed
initial bipartite inversion graph, and its compatibility across bands.

## Consequence for all-input actual state structure

At every band, an arbitrary ordinary entry array is now reducible to
a fixed-role colored graph with no new inverse band edges. Graphs
arising from rank arrays and long-span constraints have additional
compatibility; they cannot be independently maximized across bands.
193 bit-reversal macro bounds and198 sorted-half reflections may give
sharper controls on some such graphs, but cannot be promoted without
a proved embedding and paid actual history. No new deterministic
upper or O(NlogN) expectation is asserted here.

This interface returns the research from source-only capacity to real
all-input time evolution. Final matching worst moves/comparisons and
secondary uniform-input average TOTAL NlogN remain open, goal active.

## Independent verification scope

The verifier exhausts bounded long-span entry permutations and checks
literal complete chain insertion against the predicted initial band
matching, fixed roles, edge-set monotonicity and the microstep span
barrier. For bounded full words it enumerates ALL band permutations
on fixed inputs and checks harmonic expectations. Larger histories
verify whole actual arrays with no reset. It imports no old harmonic
verifier or kernel; general expectation proof explicitly reuses194.

Completed independent audit:6571 ALL bounded long-span entry inputs,
33124 full band-order histories and6571 exact harmonic expectation
checks. On ALL5912 input permutations through N=7,63656 complete
full-word histories check the whole-input expectation.477129 literal
matching-pass identities and420593 successful microsteps verify the
span barrier and no new band edges. Sixty-four larger ordinary-input
histories pay5073 moves and58360 comparisons over2421 passes; those
samples verify structure and actual fees, not an expectation bound
by themselves. All-size expectations follow from the reduction and
the already proved194 global-round harmonic lemma.
