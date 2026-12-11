# One monotone Hall-cut path for all actual numeric thresholds

2026-10-19, root ongoing constructive research. These all-size structural
facts connect the live smooth-clique capacity to a common mincut path.
They are not a bound on the complete ordinary service, and do not by
themselves improve the final Shellsort asymptotic order.

Use the fixed Ferrers host (i,j), i<=j, with source keys L_i and sink
keys R_j. At a fixed numeric cut v mark a source high if L_i>=v and
a sink low if R_j<v. The binary inverse host consists exactly of
all available pairs of such endpoints. For j=-1,...,q-1 define

    c_j(v)=#{i<=j:L_i>=v}+#{i>j:R_i<v}.

Empty prefixes and suffixes have their literal meaning. In the
smooth-clique notation the interior c_j equals n_j(v)-1.

## HC1. Exact maximum matching and minimum physical cut

Let nu(v) be the maximum matching size in the current binary host.
Then

    nu(v)=min_(-1<=j<q) c_j(v).                         HC1

Indeed the high-source prefix and low-sink suffix form a vertex
cover for every j. Conversely take any minimum vertex cover. If
every high source is covered, j=q-1 supplies an equally cheap
physical cover. Otherwise let i be the first uncovered high source.
Every low sink at or after i must be covered; all high sources before
i are covered by its definition. Choosing j=i-1 yields a physical
cover contained in this cover. Thus some minimum cover has the
displayed form. Equality with maximum matching follows by the usual
augmenting-path proof of the bipartite cover/matching equality.

This is the matching rank of ONE actual threshold graph. No source
and sink profiles are independently optimized.

At any fixed numeric threshold all nonisolated vertices of this
binary Ferrers graph belong to ONE connected component. Indeed high
sources have nested suffix neighborhoods. The earliest nonisolated
high source is adjacent to every nonisolated low sink; each remaining
high source shares at least one of those sinks. Thus separately
disconnected binary components cannot dilute nu(v) in this full host.
Ordinary inversion components can still be multiple, but at a fixed
cut at most one of them has a crossing edge. This property fails for
an arbitrary sparse subhost and must not be assumed there.

## HC2. All numeric thresholds admit the same monotone cut path

Let J(v) be the RIGHTMOST minimizer of c_j(v). Then J(v) is
nondecreasing in v. Sweep v upward through the distinct actual keys.
Crossing a source key L_p removes one from c_j exactly on the suffix
j>=p. Crossing a sink key R_l adds one exactly on the prefix j<l.
The latter operation is a uniform addition minus a suffix subtraction.
Each update therefore lowers a suffix relative to its complement.
Under such an update the rightmost minimizer cannot move left: no
point to the left gains relative to the old rightmost minimizer,
while if the latter lies to the left of the updated suffix every
new improved minimizer lies to its right. This proves HC2 at each
key crossing and hence for every cut.

There are also exact position tests for matching-rank jumps. At a
source atom L_p, nu drops by one exactly when the old rightmost
minimizer J is at least p: an old minimum in the lowered suffix
immediately gives the new minimum nu-1. At a sink atom R_l, nu rises
by one exactly when J<l: every old minimum must then be in the
raised prefix. These tests do not bound the degree of the endpoint.

Important correction: a matching-essential source can have arbitrary
degree compared with nu, as K_(1,m) shows (nu=1, source degree m).
The mirrored statement holds for sinks. An earlier live suggestion
that essential deletion implies degree<=nu was erroneous and is
withdrawn; the mincut geometry and all statements here do not use it.

All thresholds therefore fit one staircase in numeric-rank times
physical-position space. Separately choosing arbitrary minimum
covers would hide this shared path and is unnecessary.

## HC3. Exact rank contraction under an entire actual matching

Let one actual physical color have F_v successes crossing the
threshold v. Every such success (p,l), p<=l, lowers c_j by

    1_(p<=j)+1_(l>j)=1+1_(p<=j<l).

The identity also holds at j=-1 and j=q-1. If C_j(v) is the number
of these crossing arches containing the physical cut j, then

    c'_j(v)=c_j(v)-F_v-C_j(v),   0<=C_j(v)<=F_v.

Taking minima on the SAME entry and actual output gives

    F_v <= nu_entry(v)-nu_output(v) <= 2F_v.             HC3

Thus the current binary matching rank is a genuine nonincreasing
stock, and every true binary correction consumes at least one unit.
Summing over all numeric cuts yields a rankspan-weighted transport
budget. That sum can still be quadratic; HC3 alone does not pay
ordinary unit moves at the desired linear bank scale.

## HC4. Live constructive interface and its remaining obligations

For a source key A with d_A lower suffix sinks, d_A>0 implies nu(A)>0.
Likewise a sink B with higher prefix sources has positive matching
rank just above B. A possible shared competition functional may use
these actual Hall capacities instead of a global median population.
The common monotone cut path and HC3 provide exact dynamic geometry;
they do not prove a linear initial logarithmic fee or positive
whole-color drift of such a functional. Both must be proved before
it can support a complete schedule.

Fresh independent literal checks covered 6,400 numeric cuts and
59,400 actual matching outputs, confirming HC2 and both bounds in
HC3. The proof above supplies the all-size result. No registered
verifier or frozen mathematical note was edited.
