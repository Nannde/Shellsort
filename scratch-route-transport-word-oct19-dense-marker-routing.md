# Dense full-band priority and actual marker routing

2026-10-19. Ongoing independent whole-word construction. This note does
not assert an ordinary worst-case asymptotic upper bound. Its objective
is a fixed all-gap word with low moves; scans may be quadratic.

## DM1. One complete candidate distribution

For a fixed N, execute dyadic bands q in descending order, starting at
the largest power of two not exceeding N-1. A band first executes the
complete q-pass, then all complete (q+a)-passes with 1<=a<q and q+a<N.
Order the offsets by ONE linear extension of the metric binary-search
tree on (0,q): choose its middle integer as the root, then recursively
choose middle integers in its left and right open subintervals. All
ancestors precede descendants. Different bands may choose different
extensions, independently at the construction stage. Once selected,
the entire word is fixed and independent of its actual input.

A uniform extension can be sampled recursively by putting the root
first and uniformly interleaving independently uniform left and right
extensions. The next side is chosen in proportion to its remaining
length. This describes a probability law on fixed words, not adaptive
execution. Merely giving each available root equal probability is a
different law and is not used here.

Every integer gap occurs exactly once. Before any pass g, all gaps
>=2g have already occurred. Thus 2g and 3g are held and the actual
successes of this complete pass form a matching. One ascending sweep
of the adjacent g-runner comparisons realizes the full pass. The word
ends in gap1 and sorts every input. These facts hold for any choices
of the metric-tree linear extensions.

The old median DFS choice has a quadratic ordinary source. The old
BFS choice with offsets ASC within each depth also has that source:
all odd offsets are leaves, and the parity construction makes every
even offset inert while the odd leaves reproduce a long ASC bank.
Consequently ancestor priority alone is insufficient. The design
freedom examined here is the interleaving of sibling subtrees.

## DM2. Exact discrepancy-particle identity

Fix ANY comparator realization of a sorting gap word. Let one unique
key be denoted M; collapse all keys below it to LOW=0, the marker to
1, and all keys above it to HIGH=2. The collapse commutes with every
ascending compare-exchange. In particular it preserves the marker's
actual physical route and whether each marker exchange was with a
LOW or a HIGH. For the parent-ready word DM1 the fixed comparator
realization in DM1 suffices, with no adaptive comparison issue.

Replace M by LOW in one copy of this ternary input and by HIGH in a
second copy. Initially the two resulting binary vectors differ only
at the marker's site. After EVERY comparator they still differ at
exactly one site. That site is exactly the ternary marker's site.
Indeed two sorted pairs with equal other input and ordered different
marker input have the same common output and one differing output.
This gives an exact coupled binary description of the actual marker.

If the marker is the left endpoint of a comparison and the other
endpoint is LOW, the discrepancy moves right and the ordinary marker
makes one success as the higher key. If the marker is the right
endpoint and the other is HIGH, it moves left and makes one success
as the lower key. All other comparator contacts leave its site fixed.
Thus ordinary moves count actual particle jumps, not binary inversion
area or a sum over independently selected thresholds.

For a fixed word w define A_w(x,a) as the number of rightward successes
of original key a on ordinary input x. Then exactly

    W_w(x) = sum_original_keys a A_w(x,a).

Hence a uniform bound A_w(x,a)<=C log N for all inputs and keys would
prove W_w(x)<=CN log N. It is enough to bound all binary masks with a
single marker, because every ordinary input collapses to one of those
masks for each of its keys. This is a sufficient construction target,
not a necessary consequence of a small total-move upper bound.

There is no inference from a linear binary total-move bound to a bound
on these discrepancy paths: the two binary runs can have substantially
different individual success locations. Their area difference is a
marker displacement, while the present quantity is temporal variation
of its actual route.

## DM3. Current exploratory evidence and obligation

A fresh hill-climb on three uniform metric-extension words per size,
with 15,000 mask mutations per size, found marker-right counts
8,9,13,13 at N=32,64,128,256. These are only lower witnesses found by
a search, not maxima or upper bounds. At N=128 a 23-jump route had 13
right jumps and 20 direction changes; even at the top scale a marker
can use several branches. Therefore no one-jump-per-tree-depth premise
is being assumed.

The unresolved whole-word obligation is to control the same particle
through all bands, with its LOW/HIGH environment inherited from the
same original mask. Summing a fresh per-band or per-threshold maximum
would lose the intended gain. A useful proof must charge repeated
turns to an actual branching/rank witness, or show that one fixed
interleaving simultaneously limits every feasible mask trajectory.

## DM4. Exact prefix cost difference and fixed-role matching reduction

In DM2 fix the same comparator schedule in the two binary copies. Let
C_LOW(t), C_HIGH(t) be their success counts through a comparator cut.
A gate not involving the discrepancy has equal outcomes in the copies.
At a marker-LOW right jump, only the HIGH copy succeeds. At a
marker-HIGH left jump, only the LOW copy succeeds. Therefore

    C_HIGH(t)-C_LOW(t)=R(t)-L(t),
    TV_t[C_HIGH(t)-C_LOW(t)]=R(total)+L(total).

The variation is over EVERY comparator cut. The final signed cost
difference does not retain turns, so bounding the two final costs or
their difference is insufficient. There is also a weighted identity:
the binary inversion difference drops by the actual physical marker
displacement, whereas the present total variation assigns one per
actual marker jump. The identities do not interchange these weights.

A genuine fixed-role bank has a further exact description. Each
initial HIGH source and LOW sink is an active vertex. In a binary
execution, a success consumes these two vertices forever: the source
becomes LOW and the sink HIGH. Thus the binary success set is exactly
the greedy maximal matching on the initial active bipartite graph,
with edges exposed in the literal comparison priority. Activating or
deactivating the marker's initial active vertex couples the two runs;
the marker jumps trace the resulting alternating matching discrepancy.
This reduction retains color ties and physical-edge constraints.

This motivates studying SAME-priority influence paths, rather than
importing output-distribution sensitivity. A primary reference is
Yoshida--Zhou, Sensitivity Analysis of the Maximum Matching Problem,
ITCS2021 Theorem12, full-version Theorem2.8 and AppendixA:
https://arxiv.org/abs/2009.04556 . Its theorem is formulated using
optimal-coupling earth-mover distance. It must not be used as a bound
on this actual same-gap-priority marker route without a valid matching
of the exact process and its fixed color blocks. In particular DM1's
random priorities are linear extensions of a metric tree on colors,
not independent uniform priorities of the individual physical edges.

The useful whole-word question remains whether these alternating
paths, inherited through successive dyadic bands, can be paid once
by their actual branching/rank witnesses. No per-band reinitialization
or free random-edge-priority substitution is being made.

## DM5. Exact feasible marker paths retain all physical chords

Consider the literal bank on 2q sites, with source columns i and sink
columns j in {0,...,q-1}; its comparisons have i<j and color a=j-i.
The entry is vertically q-held. Fix ONE permutation p of these colors.
A route is a sequence v_0,...,v_r alternating source/sink roles, with
pairwise DISTINCT column indices and legal consecutive bank edges.
Let e_i=v_(i-1)v_i. This route is realized by a q-held ternary input
with unique marker v_0, and no other active vertices, if and only if:

    p(e_1)<...<p(e_r),
    p(v_i v_j)>p(e_(i+1))
       for every real chord i+1<j.                         (DM5)

Only chords actually present in the triangular bank are tested. In
particular nonexistent reverse-oriented pairs are not manufactured.
The already-held vertical pairs have color0 and cannot be active.

Necessity: couple the two binary executions of DM2. After e_i and
before e_(i+1), v_i is free in exactly one greedy matching, whereas
every later path vertex is free in both until its first path edge.
A real chord to such a future vertex, if earlier than e_(i+1), would
be accepted and move the discrepancy there instead. Equality is
impossible because distinct edges at v_i cannot share a proper color.
The first marker vertex is handled before e_1 in the same way.
Each color is one matching phase, so the actual path priorities are
strictly increasing. The physical column distinction is necessary:
vertical q-order forbids an initial HIGH source and LOW sink at the
same column; the marker's other endpoint is inactive as well.

Sufficiency is literal. Put HIGH at each path source and LOW at each
path sink, replace v_0 by M, and make every other column LOW/HIGH.
The other endpoint in a path-source column is HIGH, and the other
endpoint in a path-sink column is LOW. Distinct columns make every
vertical comparison ordered. These arrays give exactly the path's
active induced binary graph, with v_0 deleted in one copy. Among the
remaining future active vertices, DM5 makes the next path edge the
first available edge: every other edge has an earlier endpoint v_i
and must be later than that endpoint's outgoing path edge. Previously
visited vertices are consumed in both copies except the discrepancy.
Induction therefore accepts precisely the required alternating path
edges as differing matching decisions, so the actual marker follows
v_0,...,v_r. Extra comparisons outside this induced graph are ordered.

For an actual route in a larger active graph, DM5 remains necessary;
removing the unused active vertices preserves the prescribed route by
the converse. Hence the bank's worst marker jump count is EXACTLY the
maximum length of a DM5 path. The fixed numerical input has been
eliminated from this one-bank extremal description, without deleting
any genuine chord. It does not license summing independent worst
paths over successive bands of a whole-word input.

The path condition is stronger than an increasing sequence of colors.
It is also stronger than a short additive-relation condition. It is
the current analytic object for metric-pivot contraction: a prior
pivot color joining two future vertices is forbidden even if it was
not chosen as a marker edge.

## DM6. A second complete priority law with exact level marginals

There is a distinct legal whole-word law that makes the late parity
classes easier to identify. For each full q=2^m metric tree, put iid
continuous labels U on its odd-offset leaves. Give every node v the
activation label min{U_leaf: leaf descends from v}. Sort nodes by
this activation label; ties execute ancestors first. Equivalently,
visit leaves in uniform random order, and immediately before each
leaf execute its still-unexecuted ancestors in top-down order.

Every node executes once and ancestors precede descendants. Thus all
sorting, matching and genuine DR linear-fee properties of DM1 remain.
After the construction the sampled word is again fixed, not adaptive.
For any ONE fixed tree depth, the nodes have disjoint equal-size leaf
sets. Their activation labels are independent and identically
distributed continuous minima, so their relative execution order is
EXACTLY a uniform permutation. In particular all odd offsets, which
are the leaves, execute in an exactly uniform order. Each nonzero
2-adic-valuation class of offsets is one tree depth and has the same
uniform restriction property. No independence between depths is
asserted; labels of ancestral nodes are correlated by construction.

This law differs from a uniformly chosen linear extension of all
nodes. For q=8 the latter has 80 extensions and its 24 possible leaf
orders have multiplicities 3 or 4, rather than equal weights. No
uniform-leaf substitution is made when using DM1's original law.
The alternative DM6 may be used as a new full-word candidate, but
its ordinary whole-input fee has not been bounded. The intended use
is the actual DM5 chord constraint together with these precise
marginals, not a fresh independent rank or stage model.

Fresh literal DM5 validation used 4,600 independently generated q-held
ternary banks at q=2,...,24 and arbitrary color permutations. All
3,576 observed marker jumps obeyed the chord inequalities and distinct
column condition; reconstructing only the path's active vertices gave
EXACTLY the same whole marker route in every case. This is a check of
the stated constructive equivalence, not a growing-q path upper bound.

### DM5a. Equivalent minimum-edge peeling form

DM5 is equivalent to this recursive statement: on the induced bank
graph of {v_i,...,v_r}, its UNIQUE earliest edge is v_i v_(i+1),
and after removing v_i repeat on the remaining vertices. The
uniqueness is literal despite color ties: if a different future edge
v_j v_k has j>=i, DM5 puts it after the outgoing edge at v_j,
which is no earlier than the one at v_i. Conversely the recursive
minimum condition gives both increasing path priorities and every
future-chord inequality. Isolated v_r is the terminal case.

This identifies a precise ordered-graph object without replacing the
triangular graph by an arbitrary proper coloring. A short color
relation bound alone does not bound this peeling depth; the metric
pivot's real chords still have to enter the proof. Different bank
peeling sets along one whole-word marker route are inherited states,
not independent adversarial subsets.

## DM7. The ordinary bank is ONE paired-update recourse trajectory

There is a total-cost formulation that does not require a separate
worst-marker bound. Fix one ordinary q-held two-row entry and ONE
color priority p. For numeric threshold K declare an initial source
vertex active if its value is HIGH (above K), and an initial sink
vertex active if its value is LOW (at most K). Let M_K be the greedy
matching on this induced triangular bank graph, using the SAME fixed
color order p. These are exactly the binary success sets of the
threshold collapses of the one ordinary execution.

As K passes an original source key, its active vertex is deleted;
as K passes an original sink key, its active vertex is inserted.
Each vertex updates exactly once. Vertical q-order says that, for
each column, its source deletion occurs BEFORE its sink insertion.
Conversely every total update order respecting these q paired
precedences specifies a unique genuine ordinary q-held entry by
assigning the increasing numeric ranks in that update order.

The symmetric difference M_K triangle M_(K-1) is precisely the path
of actual marker jumps for the original key at rank K. In the
fixed-role bank each vertex is consumed at most once in a binary
run, and a color is exposed once, so the discrepancy cannot revisit
a vertex or use an edge twice. The matching difference therefore
retains every temporal marker jump; there is no cancellation of a
later reversed traversal. Summing actual key participations gives

    W_bank = (1/2) sum_K |M_K triangle M_(K-1)|.         (DM7)

This is the total recourse of ONE canonical colored-greedy matching
along ONE paired insertion/deletion sequence. It keeps the ordinary
input compatibility exactly. It is not a sum of per-update maxima
and it is not earth-mover distance between matching distributions.
The fixed word supplies one common edge-color order throughout.

Thus an aggregate recourse proof can be weaker than a uniform bound
on every individual marker route and still pay the whole bank.
For a complete dyadic whole word, the bank inputs at later scales
are the actual outputs of the earlier passes; their paired update
orders cannot be chosen afresh. The remaining goal is a recourse
budget shared through that changing physical frame, or a priority
architecture whose real total recourse already has the needed
sublogarithmic per-scale price. Generic recourse results for a
different matching rule or independent edge priorities do not imply
this statement for a gap-color priority.

## DM8. A deterministic full-support refinement of the leaf law

DM6 gives a stronger dense-family selection than simply conditioning
a uniform permutation of all q-1 nodes on ancestor order. Let F_q be
the at-most-4q^2 coordinate orders specified in DE10: the odd affine
orders modulo q and the stated quotient/residue orders, with fixed
ties. Include also every restriction of one such order to a numeric
offset interval I contained in {1,...,q-1}. This includes all top-band
truncations caused by skipping gaps q+a>=N.

Put m=log_2 q, u=1+ln q, k=ceil(32u). Under DM6, for every fixed
frame, interval restriction, retained site, side, and original metric
depth, the successive priority ranks seen on that side form a uniform
permutation on at most q entries. This follows from the exact uniform
restriction within one depth, not from any across-depth independence.
The number R of record minima consequently has

    E z^R=product_(j=1)^n [1+(z-1)/j],
    P(R>=k)<=(e H_n/k)^k<=(e/32)^(32u),
    H_n<=1+ln q=u.

There are at most 4q^2 frames, q^2 numeric intervals, q retained
sites, two sides and m<=q depths, hence at most 8q^6 tests. Their
union failure probability is bounded by

    8q^6 (e/32)^(32u)<1/2

for every q>=2. If k>n the corresponding exact tail is zero, which
also covers the small initial sizes. The displayed inequality follows
already from 32 ln(32/e)>78 and ln q<u.

For a Cartesian tree, the ancestors of a fixed site on either side
are a subset of the record minima encountered while scanning that
side outwards. If such an ancestor belongs to an original metric
depth, it must also be a record in the subsequence of that depth.
Thus when all the tests pass, EVERY restricted coordinate order has
Cartesian vertex height at most

    1+2 m k = O((log q)^2).                            (DM8)

Now select the lexicographically first permutation of the odd leaves
whose DM6 activation priority passes these finitely many height tests.
The positive probability just proved guarantees existence. The tests
use only the leaf permutation, integer priorities, and finite height
computations; the continuous labels are only a proof of existence.
No efficient search time is asserted. At q=1 there are no offsets.

This defines a deterministic complete all-N full-support word:
execute descending dyadic anchors and, at each stage, this selected
activation priority, omitting actual gaps >=N. All ancestors precede
descendants, so the true DR bank costs <=8q, and MW7 restricted banks
cost <=18 times their own physical window length under this SAME
word. Every genuine one-child source in an F_q coordinate restriction
has at most O(log^2 q) active phases; no one-child property is assumed
for an arbitrary ordinary population. The restriction tests ensure
that the claim survives the actual top-stage truncation.

This is a separate dense candidate, not a modification of sparse
DE14. It contains each integer gap once. Its scan budget is exactly
N(N-1)/2, so it is presently a moves-oriented architecture. No
ordinary all-input move upper bound is deduced from DM8 alone. The
remaining task is the aggregate DM7 recourse of genuinely interleaved
populations, shared with their actual later-scale outputs.

A fresh direct check of DM7 used 3,600 genuine vertically q-held ordinary
banks at q=2,...,19, arbitrary fixed color orders, and all successive
numeric thresholds. The total 27,996 matching-edge changes were exactly
twice the literal ordinary bank swaps in every case. The test constructs
all matching states from the one initial input and color order; it does
not optimize the thresholds independently.

## DM9. Paired-update geometry to retain in the next recourse proof

DM7 restricts the update sequence more sharply than arbitrary dynamic
matching: at each column i, remove source i before inserting sink i.
At all cuts the two active sets of column indices are disjoint. The
active graph is the induced halfgraph i<j. A feasible discrepancy
path therefore uses distinct column indices, as required in DM5.

Removing the current earliest metric pivot matching transforms a
single update into at most one update of its unmatched remainder.
For example, deleting a source that was matched by the pivot frees
its partner sink; the source was already absent from the remainder
on both sides of the update. Thus there are not two fresh updates
at that first elimination step. Inserting an endpoint that becomes
matched removes its previously unmatched pivot partner from the
remainder, again one update. If it stays unmatched, the same endpoint
update passes through. This is an exact local conservation of one
discrepancy, not a bound on its future trajectory.

The obstruction to a direct tree-depth proof is that the remaining
left- and right-color subtrees share physical endpoints and interleave
in time. They are not disjoint matching instances. Sending the one
update independently into BOTH subtrees would lose the same-input
conservation; sending it into only one without proving a chord gate
would assert a false one-child premise. A successful aggregate proof
must retain the unmatched vertex through that interleaving, or price
actual branch switches using the root-centered forbidden chords of
DM5a. The paired update sequence supplies the ordinary rank source
for such a price, rather than an independent worst subset per node.

## DM10. Single-interval vertex lifetimes, with all partner changes kept

The DM7 matching states have an additional exact monotonicity. A source
vertex that is matched at threshold K cannot become unmatched while
remaining active at a later threshold: its final binary source value
would change from LOW to HIGH when the input gained LOW entries, which
is impossible under monotone compare-exchanges. It can only disappear
when its own initial rank is passed. Dually an active sink can cease
being matched once and cannot become matched again afterwards.

In actual ordinary bank notation, let initial values be L_i,R_i and
final values L'_i,R'_i. Fixed roles give L'_i<=L_i and R'_i>=R_i.
The exact threshold sets on which the vertices are matched are

    source i: L'_i <= K < L_i,
    sink i:   R_i  <= K < R'_i.                          (DM10)

This follows directly because a binary source is matched exactly when
it starts HIGH and ends LOW, and a sink is matched exactly when it
starts LOW and ends HIGH. Endpoint conventions can shift by one under
a different integer threshold convention; the half-open intervals
above use LOW iff value<=K.

Restricting the greedy process to the vertices matched in M_K does
not change M_K: every ignored vertex was unmatched, and none of its
incident edges was accepted or blocked any edge. Thus M_K is also the
perfect greedy matching of the currently present source/sink lifetime
intervals. These interval endpoints are the true ordinary entry and
exit values; they are not supplied independently for each threshold.

A single lifetime per vertex does not by itself bound recourse: many
partner changes can occur while both vertices stay present. DM7 counts
all of those changes, and they are the remaining ordinary fee. Still,
this description rules out using arbitrary fully dynamic matching
updates as a faithful model. The intended next potential must control
partner exchanges under the simultaneous interval lifetimes and real
metric-color priorities, with the next dyadic stage inherited from
the same ordinary exit.

A separate fresh DM10 identity check evaluated all rank cuts of 1,800
ordinary q-held banks at q=2,...,19. In every case the matching's source
and sink vertex sets equalled the actual half-open entry/exit intervals
in DM10 exactly. This checks simultaneous lifetime semantics and makes
no upper-bound extrapolation.

## DM11. Actual double-gradient transport, with foreign passes retained

Consider one literal two-row bank with q columns and vertically ordered
columns L_i<R_i. Before its complete offset-c pass suppose offset
alpha<c is held; offset zero means the q anchor. Put h=c-alpha.
If source i and sink i+c exchange values A>B, the two held comparisons
are

    L_(i+h) <= B < A <= R_(i+alpha).                    (DM11.1)

Both comparisons are at physical gap q+alpha, and all their indices
exist. In particular this uses a complete-pass checkpoint, not held
orders asserted inside a long insertion. Here the bank pass itself
is a simultaneous matching between the two rows.

For a row v put U_h(v)=sum_(j+h<q) (v_j-v_(j+h))_+.
The complete c pass separately does not increase U_h(L) or U_h(R).
Indeed source i falls by delta_i>=0, and delta_i>0 implies
L_i-L_(i+h)>=delta_i. Therefore, term by term,

 (L_i-delta_i-L_(i+h)+delta_(i+h))_+
       <= (L_i-L_(i+h))_+ -delta_i+delta_(i+h).

Every changed source has an outgoing h edge, so the last h deltas are
zero. Summation proves the source assertion. For sinks the first h
deltas are zero, each changed sink's incoming positive h difference
is at least its increment, and the reflected argument proves the sink
assertion. Thus this is one common variation inventory for all actual
passes with this same h and a retained alpha comparison.

There is a stronger, threshold-resolved transport statement. Fix ONE
numeric threshold tau and mark a chip on each positive binary row
gradient 10 across an h edge. For tau in (B,A], (DM11.1) says that both
source edge i->i+h and sink edge i+alpha->i+c carry chips. The source
change HIGH->LOW consumes its chip and either moves it one h step
LEFT, if the predecessor is HIGH, or annihilates it. The sink change
LOW->HIGH consumes its chip and either moves it one h step RIGHT, if
the successor is LOW, or annihilates it. There are no births of these
positive-gradient chips. Adjacent h-spaced source updates cannot occur
at this threshold in this pass: the right neighbor of an updated HIGH
source is OLD LOW by (DM11.1). The dual observation applies to sinks.
Consequently this description is well defined for the simultaneous
matching, without a choice of an artificial micro ordering.

For the full dyadic metric tree, offsets at one depth have the form
c=(2k+1)h and their lower ancestor boundary alpha=2kh is held. Hence
they use the same h. If two surviving source/sink chips meet again
after x left steps and y right steps in a subhistory containing ONLY
these h transports, their new color is

    c_new = c_old + (x+y)h > c_old.                    (DM11.2)

The two colors are odd multiples of h, so the increase is at least 2h.
This is an exact ascending-color constraint on repeated paired chips,
not an independent random record assertion.

The qualification on the intervening history is essential. A general
ancestor linear extension interleaves different metric depths; passes
at another depth can produce or relabel h gradients. Those passes
remain actual hooks/production in any application of (DM11.2). A BFS
depth block has no such intervening hooks, but its deterministic ASC
leaf order is already known to have a quadratic ordinary source. The
transport statement neither removes that example nor proves an
ordinary fee bound.

Finally each ordinary success transports these two chips for every
tau in its actual interval (B,A]. Integrating their counts gives a
delta-weighted bill, not the number of successes. Any proposed Green
energy or endpoint measure must retain the simultaneous source/sink
interval endpoints through splitting and later-scale output. Taking
independent worst thresholds or silently replacing delta by one would
lose the ordinary same-input problem.

A fresh direct ordinary check generated 7,250 q-held two-row inputs at
q=3,...,31, executed a genuine complete alpha pass followed by c>alpha,
and checked every successful endpoint inequality (DM11.1) and both
complete-pass U_h monotonicities. All passed. The analytic argument
above, including simultaneous threshold transport, supplies all sizes.

## DM12. The endpoint gluing which a joint interval price must respect

There is a useful exact finite object beyond the separate threshold
chip systems. For every successful bank comparator e write
I_e=(B_e,A_e], with A_e the source's OLD key and B_e the sink's OLD
key. On a fixed physical source, list its successful comparators in
execution order e_1,...,e_r. Then

    A_(e_(j+1)) = B_(e_j),

and these intervals partition (L'_i,L_i] in decreasing numeric order.
On a fixed physical sink, the reverse endpoint equality holds:

    B_(e_(j+1)) = A_(e_j),

and the intervals partition (R_i,R'_i] in increasing order. These are
equalities of ORIGINAL key identities, not just inequalities between
independently assignable interval endpoints. Every success interval
appears on exactly one source chain and exactly one sink chain. Hence
the diagram glues q descending source paths to q ascending sink paths,
using the same event edge on both sides.

For each fixed threshold tau, cutting this diagram at tau recovers
exactly the single greedy matching M_tau of DM7. Conversely, with
distinct initial key labels, a proposed set of successful comparators
is a realizable literal execution precisely when the following test
is acyclic. Route labels through the proposed swaps, and at EVERY
comparator impose the strict comparison between its two current
labels required by the proposed success or failure. These comparisons
form a directed graph on the original labels. An ordinary assignment
of distinct ranks realizes the execution if and only if that graph
is acyclic; a topological order supplies the ranks. Include the
initial vertical comparisons when requiring a q-held entry. This is
an exact finite characterization, without optimizing the rank cuts
separately.

In particular, the weaker condition that the event intervals can be
ordered downward along sources and upward along sinks is not a
replacement for actual endpoint gluing. A joint Green energy has to
be defined on the glued diagram, or proved compatible with its label
constraints. The DM11 transported interval is simultaneously a top
piece of its source h-gradient interval and a bottom piece of its
sink h-gradient interval. Its two endpoints are the tokens exchanged
in the real diagram. A fragmentation price cannot choose a different
pairing of those endpoints at a different threshold.

This exact object retains both the microscopic numeric rank source
and the whole ordinary bank. The outstanding estimate is a price on
this one glued diagram that is shared with the next scale's actual
output; neither its existence criterion nor its separate cut sizes
assert such a price.

## DM13. Exact mixed variation, rather than binary area

Use ranks a=0,...,N-1 and LOW iff key<=a. At every COMPLETE-pass
checkpoint t let

 M_t(a)=sum_(b<=a) position_t(b)-a(a+1)/2,
 M_t(-1)=M_t(N-1)=0.

Then the spatial discrete derivative is exactly the displacement of
one and the same original key:

    M_t(a)-M_t(a-1)=position_t(a)-a.                  (DM13.1)

For a true matching g pass put C_g(a) equal to its binary success
count at cut a. Each successful physical g edge contributes g to the
binary moment drop exactly on its actual numeric interval. Thus

    C_g(a)=[M_before(a)-M_after(a)]/g.

Every original key is the endpoint of at most one success in this
pass. Consequently its coefficient in the derivative of C_g is +1,
-1, or zero, with no cancellation between two events at that numeric
endpoint. Including the two zero exterior values,

    TV_a C_g = 2 W_g,
    2 W_word = sum_g TV_a C_g
       =sum_(a,g) |position_after_g(a)-position_before_g(a)|/g.
                                                               (DM13.2)

This identity uses each real checkpoint of the one input. It applies
to the matching full-band candidate and MR-compiled words; it is not
claimed with the same endpoint argument for an uncompiled long
insertion in which a key participates repeatedly within a pass.

Binary estimates control sum_g C_g(a) at each fixed a. Their ordinary
coarea is the numeric-span bill sum_success delta. The ordinary move
objective (DM13.2) instead asks for rank-direction variation of each
pass curve before summing in time. These two operations do not
commute: the signs at a can cancel across passes, precisely the marker
turns retained in DM4.

One further common inventory is exact but insufficient alone:

    TV_a M_t = sum_a |position_t(a)-a|.

It is nonincreasing through every inverted exchange, since the two
displacement vectors undergo a convex-order contraction. Full dense
entry held by all gaps>=2q also gives |Delta_a M_t|<2q throughout the
q band. Neither fact bounds (DM13.2): the literal ASC E_q source has
quadratic top-band moves while respecting them. A useful priority
proof must control its time variation, or transfer that variation
to the next band's actual displacement path, instead of charging
fresh pointwise binary envelopes.
