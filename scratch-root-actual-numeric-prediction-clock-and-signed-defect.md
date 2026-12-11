# Actual numeric prediction clock: signed component defect and a connected linear family

2026-10-16. Root alone, continuing450. No Lean verification. Finite
conditional isometry and graph component bookkeeping are classical;
no priority claim. Uses392/449's actual shared-WORD interpretation,
450's complete-model calibration, and390's literal ordered-rank block
lift. This is an exact general fixed-role interface plus explicit
all-size calibration, NOT a general energy upper or an optimal Shellsort
asymptotic theorem. WORD randomness remains distinct from INPUT.

## One input, all numeric ranks, and the actual remaining word

Let G be ANY finite bipartite fixed-role graph whose colors are physical
matchings. Its numeric input has distinct keys. Execute each color once
in a uniformly random GLOBAL permutation; a successful edge replaces
its endpoints by min on the left and max on the right. All numeric
swaps, including exchanges within a binary LOW or HIGH class, count.

Index a matrix by numeric ranks a and physical edges e. At a successful
edge exchanging high h and low l, add +1 to D_(h,e) and -1 to D_(l,e).
This is exactly the joint adjacent-threshold matching-difference matrix
from449; the lower threshold swaps for l<a<=h and the upper for l<=a<h,
so their difference survives only at the two actual endpoint ranks.
Each physical edge executes at most once, hence ||D||^2=2W wordwise.
No independent rank protocols or maxima are added.

Let U(x) be the expected FUTURE matrix on the TRUE current numeric state,
under its actual remaining uniform word, and S(x)=||U(x)||^2. Every left
value decreases and every right value increases. An initially/currently
ordered edge stays ordered. A processed color is consequently inert
forever. Reintroducing already processed or otherwise inert colors into
a fresh uniform permutation on all colors changes no trajectory. Thus
U is a legitimate current-state function, not a resampling of active
threshold paths. The next GLOBAL active color is uniform among all
currently active colors, executing its ENTIRE numeric matching batch.

For the actual full-word filtration, let W_t be already paid moves and
Z_t=E[D|F_t]. The already executed matrix is supported on processed
edges; the future mean is zero on those edges. Orthogonality of these
physical-coordinate supports gives the exact state identity

    ||Z_t||^2 = 2W_t + S(x_t).                              (1)

Taking the conditional squared-increment identity for the martingale,
with fee_t the REAL numeric batch fee, gives

    E[||Z_(t+1)-Z_t||^2 | F_t]
       = E[2 fee_t + S(x_(t+1))-S(x_t) | F_t].              (2)

Neither missing internal inversions nor repeated internal colors are
excluded. There is no claim that the integrand on the right is
nonnegative for each chosen color; its conditional average is. The
whole-word consequence remains449's exact cost identity

    E total innovation = 2 E W - S(x_0).                   (3)

It supplies no new cost upper unless S and the actual cumulative
innovation receive an independent budget. The oracle below can compute
them exponentially; exact computation is not such a budget.

## What survives of a component-completion clock

Let c(x) count CURRENT nontrivial connected components of the AVAILABLE
numeric inversion graph, and define the signed defect

    delta(x) = S(x) - 2 c(x).                              (4)

The current inverse graph only loses edges. During one batch, an old
component may leave k>=0 nontrivial child components. If k=0 it retired
and must have paid at least one swap inside itself. A swap always lies
in one old inverse component; distinct retiring components cannot
share that swap. Writing r for retirements and
s=sum_(old components with k>=1)(k-1) for split-created components,

    c_next-c = s-r,
    fee+c_next-c = fee-r+s >= 0.                           (5)

This nonnegative clock includes extra successes in retiring batches
AND component splits. It is not simply450's number of nonterminal
successes. Summed to the terminal empty inverse graph it equals W-c_0,
so it does not by itself upper-bound W. Substitution into(2) gives

    conditional innovation density
      = 2 E[fee+c_next-c | F_t]
          + E[delta_next-delta | F_t].                     (6)

450's certified local-cover plus internally unique-active-color class
has delta=0 at EVERY reachable state and no nontrivial splitting;
its exact completion clock is recovered. In the general class delta
has BOTH signs. It cannot be assumed to be a nonnegative reserve, a
zero correction, or a uniformly bounded amount per active component.

## A negative defect in literal FULL standard Shellsort geometry

Take H=3, ordinary input

    (0,4,3 | 5,2,1), full gaps (3,4,5) uniformly ordered.

The active edges are L1-R1 and L2-R2 of gap3, and L1-R2 of gap4.
Gap5 and every other gate are genuinely ordered. The inverse graph is
one three-edge path. If gap3 precedes gap4, both gap3 edges succeed
and the process is finished, W=2. If gap4 precedes gap3, only its
one edge succeeds, W=1. The two possible final joint numeric matrices
have disjoint physical-edge supports, with squared norms4 and2.
Each order has probability1/2, so

    E W=3/2, S=3/2, total innovation=3/2,
    c=1, delta=-1/2.                                     (7)

All six FULL word costs in lexicographic gap order are2,2,1,1,2,1.
The actual key comparisons are6 for EVERY word. This is an ordinary
numeric FULLmacro example, not an abstract recoloring and not a binary
fee substituted for numeric moves.

For a separate premise calibration, on abstract COMPLETE K4,4 with
colors c(i,j)=(i+j) mod4 and input (3,7,1,6 |4,0,5,2), exact24-word
numeric enumeration gives S=7/4,c=1,EW=23/6,innovation=71/12. Thus even
local inversion cover does not force delta>=0 when internal colors
repeat. These cyclic colors are NOT claimed realizable by actual
integer diagonal gaps; the literal example(7) supplies that geometry
without claiming local cover there.

## ALL-H connected FULLmacro input has S=(3H+1)/2

For H>=1, take the rank-standardization of

    L_i=2i+3, R_j=2j,   0<=i,j<H,                        (8)

and execute the FULL standard macro gaps H,...,2H-1 on N=2H.
The only initial active offsets are0 and1: L_i>R_i and L_i>R_(i+1),
while j>=i+2 gives L_i<R_j. All other macro edges stay ordered forever.
The initial available inverse graph is a single path, so c_0=1.

For H>=2 there are only two effective orders, equiprobable under the
ONE full word. If offset0 comes first, all H diagonal edges swap.
Afterward L_i=2i and R_j=2j+3, so offset1 is inert and W_A=H.

If offset1 comes first, its H-1 edges swap. Before offset0, for
0<=i<H-1 the left value is2i+2; the last left is2H+1. For1<=j<H
the right value is2j+1; the first right is0. Therefore EVERY offset0
edge succeeds: at internal i the comparison is2i+2>2i+1, with the
two boundary comparisons2>0 and2H+1>2H-1. Thus W_B=2H-1. At this
intermediate state the current inverse graph is H disjoint diagonal
edges: one component has really split into H components.

Let D_A,D_B be the actual final rank-by-edge matrices. Their squared
norms are2H and4H-2. The only common successful physical edges are
the diagonal ones. At each internal diagonal edge the two histories
exchange four different keys, hence their matrix inner product is0.
At the first edge they share the negative endpoint rank R0; at the
last they share the positive endpoint rank L_(H-1). Consequently
<D_A,D_B>=2, also at H=2. Averaging the SAME whole-input matrices,

    EW=(3H-1)/2,
    S=||(D_A+D_B)/2||^2=(3H+1)/2,
    total innovation=2EW-S=3(H-1)/2,
    delta=S-2c=3(H-1)/2.                                (9)

At H=1 the sole pass gives W=1,S=2,innovation=delta=0, so(9) still
holds. All these identities are ALL-H, from literal two-order numeric
trajectories and endpoint overlap, not finite extrapolation.

The first effective color already determines the whole matrix D;
subsequent effective operations have no uncertainty. Thus ALL the
innovation3(H-1)/2 is concentrated at that first effective reveal.
When offset1 is first, the later H diagonal swaps are real numeric
fees but give zero additional prediction innovation: their future
is already determined. This is why neither batch size nor component
retirement alone measures the innovation density.

Because c_0=1 for ALL H, no universal bound S<=Kc, or
|delta|<=Kc with a fixed constant K, can hold on general FULLmacro
inputs. This does NOT refute a linear-in-H static bound or mean-move
upper. In fact this source's EW is itself linear. FULLband comparisons
remain exactly H(H+1)/2; it is not a low-comparison complete sorting
schedule or a uniform-INPUT average-time result.

## Shared-WORD block lift makes the signed corrections extensive

390's genuine ordered-rank block construction applies to the whole
matrix, not only costs. For a base macro h input z, put k rank-ordered
copies in the two physical halves of width H=kh. Cross-block later
right positions have larger ranks and are ordered; earlier right
blocks are outside the macro position gate. Every base copy executes
the SAME restricted global offset word, with no independence.

The copies occupy disjoint numeric-rank and physical-edge coordinates,
so their mean matrix squared norms and innovation traces ADD, even
though their random orders are perfectly correlated. Using(7),

    c=k, S=3k/2, EW=3k/2, innovation=3k/2,
    delta=-k/2=-H/6,   H=3k.                             (10)

Using the H=3 member of(8) instead gives c=k,S=5k,EW=4k,
innovation=3k,delta=3k=H. Thus neither sign can be omitted as a
uniform o(H) correction to the exact2c clock. The connected family(9)
separately establishes the stronger failure of a constant-per-component
positive defect bound. These are method/interface boundaries, not
superlinear actual-cost lower bounds.

## Safe numeric oracle and independent verification

`scratch_root_actual_numeric_prediction_clock.py` has no writes.
`actual_numeric_prediction_clock(values,P,edges,...)` keeps the whole
numeric state and expected JOINT rank-edge future matrix. The next
GLOBAL active color runs all its background and endpoint exchanges.
The exact recursion returns EW,S,total innovation,first innovation,
current c,delta and the two signed terms in(6). It verifies2EW=S+V
and the conditional clock algebra at each reached state. Proper-color
matching and distinct physical-edge premises are validated. Explicit
state/time/coordinate limits return UNKNOWN without fee/energy values.
This remains exponential and is not an efficient asymptotic algorithm.

The independent driver constructs whole numeric histories directly,
averages their literal signed matrices, and separately groups every
full-word prefix. It checks(1),(2),(5),(6) against that filtration,
including real inert exposures and all numeric swaps. It also runs
ordinary insertion Shellsort and the fixed-role gates on the SAME
FULL word, paying every comparison, and tests390 lifts at every pass.

Final checks:850 independent joint numeric roots/5816 literal full
color histories;1017 actual prefix prediction norm decompositions;
959 pathwise component clocks/635 conditional signed-defect identities;
58 independent complete-prefix isometries;6 literal negative FULL
words;40 connected-family scales/39 split-and-overlap checks,12 joint
DP calibrations and160 ordinary FULL histories;24 exact shared-WORD
matrix lifts/96 FULL histories/1872 complete-pass lift checkpoints;
2 UNKNOWN-without-answer and2 invalid-model rejections. All passed.
No old frozen driver/audit was mutated or rerun.

The original comparison baseline remains Poonen's audited worst-case
Omega(N(log N/loglog N)^2), Pratt upper O(N log^2N), with the matching
gap open. Move-only matching is independently open. This section does
not settle all schedules, deterministic ALL-input word selection,
all-divisor atoms, rank-residue congestion, paid prefix acquisition,
whole-tail regeneration, all-N stitching or comparison transfer.
The secondary uniform-original-INPUT expected TOTAL O(NlogN) question
remains separate and open. Goal ACTIVE; new results not Lean-verified.

The next useful estimate must budget the actual SAME-input spatial
distribution of the future mean matrix and its innovation, permitting
component splitting and signed defect, rather than treating the
complete-edge completion count as a general invariant. Geometry444
and397's real missing-edge exports/batch rebates remain available;
this section does not turn their local formulas into a cumulative
bound by naming the remaining cost differently.
