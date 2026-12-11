# Actual cross-orders contract fixed-site rank intervals

Continuation: GS1--2 in scratch-root-oct27-shared-reserve-punctured-acquisition.md
now extends the two-cross-order move contraction to complete insertion,
using analytical median rounds that preserve all held orders and reproduce
the actual total move count. It also removes N>=2r when g>r. The original
matching-only proof boundary below is historical; IC5's one-cross escape
formula has NOT been extended to entry-only long-chain billing by that work.

2026-10-27, solo continuation of MX and the mixed-history billing problem.
Unregistered; not Lean verified. This note distinguishes the original
numeric pair of MX from the fixed physical pair used AFTER its compression.
It proves a general complete-pass statement and a matching-only move bill.
Neither the initial interval stocks nor later recharges are declared small.

## IC1. Full insertion, not merely a comparator layer

Let 0<r<g. An ordinary distinct-rank array x genuinely holds both
(g-r)-order and (g+r)-order. Let y be the actual COMPLETE g-sort.
For every pair of valid sites p,p+r, set

    I_p(x)=[min(x_p,x_(p+r)), max(x_p,x_(p+r))].

Then BOTH y_p and y_(p+r) belong to I_p(x). If an endpoint value changes,
its new value belongs to the STRICT interior of this interval.

Proof. The retained orders also imply 2g-order by positive addition.
Write a=x_p,b=x_(p+r). The immediate g-predecessor of p, if present,
is <b by (g+r)-order; its immediate g-successor is >b by (g-r)-order.
Every even-numbered g-predecessor is <a by 2g-order, and every odd
predecessor is <b by the preceding comparison plus 2g-order. The symmetric
statements hold for successors. Thus ALL predecessors in p's g-chain
are below max(a,b), and ALL successors are above min(a,b). Sorting the
entire finite chain places its value at p between these two bounds:
the predecessors plus a give enough keys <=max(a,b), and the successors
plus a give enough keys >=min(a,b). Boundary chains need no artificial
extension. Apply the same argument at p+r with a,b interchanged.

Since 0<r<g, the two sites lie in DIFFERENT g-chains. A changed value at
p cannot be the old b, nor can a changed value at p+r be the old a.
Distinctness also prevents retaining an old endpoint value at a changed
site. This proves strict interior membership.

No 3g-order or matching assumption is used in IC1. Preservation of
g-r and g+r at intermediate microstates is not assumed: the proof is
by actual entry constraints and the full chain's final order statistic.

## IC2. Repeated births at these physical sites consume the same interval

Let D_p(x)=|x_p-x_(p+r)|, and let c_p in {0,1,2} count the endpoints
whose VALUES change across the complete pass. Integer ranks and IC1 give

    D_p(x)-D_p(y) >= c_p.                         IC2a

This holds regardless of either pair's orientation. In particular an
ordered physical pair may become inverted, but the new numerical interval
is a strict subinterval if that happens. Neither death nor rebirth of its
inversion renews its initial interval stock.

For any consecutive sequence of actual passes satisfying the same two
cross-order premises for r,

    sum_passes c_p <= D_p(initial)-D_p(final)
                    <= D_p(initial)-1.           IC2b

Thus MX's compressed physical pair, initially of numeric span delta,
allows at most delta-1 further endpoint-value changes over such a run.
Those later values can be different keys. This is NOT a claim that the
original numeric pair remains present or inverted.

For MX's original residue r in a valuation-v block, g+r is always held.
Also g-r is held whenever g>=H+r. Therefore IC2b handles the portions
away from the bottom window g<H+r<2H. A bottom-window pass may replenish
the interval, and lower-valuation stages need not satisfy either premise.
Both kinds of real background are retained in IC4 below.

## IC3. In a matching pass, endpoint changes pay actual moves

Define the finite r-variation

    V_r(x)=sum_(0<=p<N-r) |x_p-x_(p+r)|.

If the actual g-pass is matching, each successful exchange changes
exactly two physical sites, each once. The sum of c_p is exactly the
degree-weighted number of changed sites in the graph with edges(p,p+r).
When N>=2r, every site has degree >=1 and <=2. Thus IC2a gives

    2 W_g(x) <= sum_p c_p <= V_r(x)-V_r(F_g x).   IC3a

On a complete Gray valuation block, take r=2^v<H. Every actual gap g
in the block, including helpers, is congruent to r modulo 2r and has
g>=H+r. Both g-r and g+r have higher valuation and are >=H, so their
orders have REALLY been acquired by the higher-valuation blocks or old
tail. All compiled passes are matching. Hence

    2 W_block <= V_r(entry)-V_r(exit).            IC3b

This is a joint block inequality on all numeric spans. Its entry stock
can be large. Summing fresh worst-case entry stocks at every block does
not supply the final desired asymptotic bound.

IC1--2 also apply to long insertion chains. IC3a has only been proved
here for matching passes: one endpoint's final change is not a count
of its intermediate changes or shifts. No broader move estimate is
claimed just because IC1 itself holds without matching.

## IC4. Whole-history recharges retained, with bounded spatial incidence

Fix ONE r and ONE ordinary complete trajectory. Classify a pass as good
only when it actually is matching and its entry holds g-r,g+r with g>r.
All other passes are bad; they can be arbitrary complete insertion.
For N>=2r, telescope the SAME V_r through every pass:

    2 sum_good W_g
       <= V_r(x_initial)-V_r(x_final)
          + sum_bad [V_r(x_after)-V_r(x_before)]. IC4a

The bad term is SIGNED and evaluated on actual arrays. It cannot be
dropped. One actual microexchange of numeric span delta at sites i,j
changes the values at these two sites by delta each. Each site belongs
to at most two r-edges, so the triangle inequality gives

    |Delta V_r| <= 4 delta.

This bound holds even when the exchanged sites are endpoints of one
r-edge; counting that edge twice only weakens the upper bound. Therefore

    2 sum_good W_g <= V_r(x_initial)-V_r(x_final)
                         + 4 sum_bad_microevents delta.  IC4b

This is ONE fixed-r, whole-history account, including all cross-stage
interference. For a general fixed graph of physical pairs of maximum
degree D, the same recharge proof gives 2D times the actual span sum;
move coverage also requires a positive minimum degree. Selecting many
independent pair certificates without this degree constraint would
overcharge the same event. Changing r or adding graph edges during the
history requires paying the actual change of the stock; no such free
change is permitted in IC4.

IC4b is not a closure by itself: a bound on unweighted bad moves does
not bound their numeric-span sum. IC4a can be substantially sharper
because favorable bad-stage changes retain their negative signs.

## IC5. When only the upper cross-order is held, the missing fee is explicit

Suppose the actual g-pass is matching, 0<r<g and only (g+r)-order is
known. Define the actual positive rank-span inventory at physical lag q by

    M_q(x)=sum_(p+q<N) (x_p-x_(p+q))_+.

For each fixed r-pair, let e_p be the sum of the distances of its two
NEW values outside its OLD closed numeric interval (an interior value
contributes zero). This is evaluated at the two actual pass checkpoints.
Let E_r=sum_p e_p. Then

    sum_p c_p <= V_r(x)-V_r(y)+2 E_r,
    E_r <= 2 M_(g-r)(x).                         IC5a

Consequently, if N>=2r,

    2 W_g <= V_r(x)-V_r(y)+2 E_r
           <= V_r(x)-V_r(y)+4 M_(g-r)(x).        IC5b

For the first inequality, take an old interval of integer width D.
Let k be the number of changed endpoints that leave it. A changed
endpoint that stays inside is strictly interior: the two sites belong
to different g-chains. Thus the new width is at most D+e_p-(c_p-k).
Every exterior endpoint contributes at least one integer unit, so
k<=e_p. Rearranging proves c_p<=D-D_new+2e_p.

For the second inequality use the ACTUAL matching swaps. At site p,
receiving a larger value from p-g cannot escape the old interval:
(g+r)-order puts that partner below x_(p+r). Receiving a smaller value
from p+g has possible exterior amount at most

    (x_(p+r)-x_(p+g))_+.

Likewise at site p+r the only possible exterior amount is at most

    (x_(p+r-g)-x_p)_+.

These are precisely existing inversions at lag g-r, when the relevant
sites exist. Each fixed lag-(g-r) edge appears in at most two such
accounts. Missing boundary sites contribute nothing. Matching ensures
the swapped partner still has its entry value when that event occurs;
no such identification is assumed for a long insertion chain.

In a valuation block and for an MX residue r of that valuation, the
upper g+r-order is genuinely held throughout. For g>=H+r the inventory
M_(g-r) is zero by the actual higher-valuation orders. Nonzero escape
therefore occurs only at requests in the bottom window H<=g<H+r<2H,
and is billed to an ACTUAL inversion inventory at lag g-r<H. This is
the missing regeneration fee, with all rank spans included. At a lower
valuation the upper premise itself can fail; IC4 retains those actual
recharges, and IC5 cannot be exported there without its premise.

E_r can be much smaller than the full M inventory. Neither may be
bounded by separately maximizing each checkpoint or treated as a
fresh O(N) source. A uniform joint bound or a schedule that controls
their replenishment remains necessary for the final goal.

## Independent finite checks and current scope

New scratch_root_oct27_cross_order_interval_contraction.py enumerates
all permutations N2..7 and all valid cross-order triples, checks 3,620
complete passes and 19,527 physical pairs. Another 60 actual 2-sorted
inputs through N192 exercise g=3,r=1; 29 have nonmatching insertion.
It independently replays 96 complete compiled Gray histories through
N512, checking 3,832 covered passes, 25,657 covered moves and 1,324,400
physical pairs, including actual held orders and the full block telescope.
It additionally checks 59,283 matching passes with only upper cross-order,
including 35,628 nonzero-escape cases, and 120 whole-history fixed-r
ledgers on arbitrary fixed words with repetitions and full final insertion.
Those ledgers retain the actual signed contribution of every bad pass.

The saved N24 example has 19 actual shifts and a site visited twice
during its g=3 pass. This witnesses the distinction between a final
endpoint change and intermediate move count; it is not asserted to
refute a stronger move inequality that has not been proved here.

These tests are separate from the all-size order-statistic and counting
proofs. The result gives a legitimate continuation after a mixed-span
compression and an explicit cross-stage recharge formula. The main
missing step remains a schedule with jointly controlled initial stocks
and signed recharges, plus paid acquisition and comparisons/scans.
The specific expensive large-B Gray prefix is still not a valid small-M
candidate. No final complexity improvement is claimed; goal ACTIVE.
