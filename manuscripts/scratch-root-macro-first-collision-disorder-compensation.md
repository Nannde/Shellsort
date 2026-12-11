# Exact internal-disorder compensation through first-collision probabilities

2026-10-14. Root alone. Exact random-WORD rank correction for the
macroband, not an all-H linear upper or a deterministic minimax word.
Reuses307's adjacent-rank coalescence theorem and198's legitimate
sorted-half formula. New result not Lean-verified; no priority claim
for Markov conditioning or the earlier coalescence identity.

## One shared input and one word law at each correction edge

Fix H, macroband gaps H+d for d=0,...,H-1, uniformly permuted before
the input. Write mu(x)=E_WORD W(x). Let x' be x with adjacent numeric
ranks a,a+1 exchanged at their initial physical positions. Until those
two ranks are first compared by an actual matching gate, their two
arrays differ only by those labels: their comparisons with every
third rank agree. At that gate the two arrays coalesce; future moves
and comparisons agree. If they never meet, all costs agree.

By307, their move difference is +1 when at the first comparison rank
a occupies the physically earlier endpoint, -1 when a+1 is earlier,
and0 when no meeting occurs. Therefore

    mu(x')-mu(x)=p_+(x,a)-p_-(x,a),                     (1)

where p_+/p_- are probabilities of the two REAL first-meeting
orientations under the SAME random color law. Each actual macroband
word's comparisons are fixed H(H+1)/2, so no comparison change is
inferred from(1). The first-meeting direction is not assumed equal
to the initial direction or a uniform future partner choice.

## A finite-state law avoids factorial word enumeration

For a fixed x,a, replace ranks<a by0, the two adjacent ranks by1,2,
and ranks>a+1 by3. Before coalescence this four-color actual array
routes the two marked ranks EXACTLY as the numerical permutation:
all external ranks have the same comparison relation to the markers.
Equal low/high keys may be left unchanged without altering the
marker trajectory. The state consists of the four-color array and
the set R of remaining diagonal colors. It is sufficient; no other
history is omitted that affects the future event law.

At the next global color round, each d in R is uniformly chosen.
Run all its matching gates on this state. If the markers meet, record
its sign and terminate the event process: later cost differences are
zero. Otherwise retain the actual updated array and recurse on R\{d}.
When R is empty, return no-collision probability1. This yields exact
rational recurrences for p_+,p_-,p_0 with total1. The implementation
memoizes states rather than enumerating H! orders.

There can still be exponentially many states: with a lower-rank count
a, a crude bound is 2^H (2H)(2H-1) binom(2H-2,a). No polynomial
all-input optimizer is claimed. All transitions remove one color, so
the event recursion is finite and exact; conditional remaining orders
are uniform because the initial word law is uniform. It does not
assume that later ARRAY values are uniformly distributed.

## Sorting halves induces a signed exact compensation, not a free reduction

Let Sx mean internally sorting each half of the SAME input, retaining
its two rank sets. Connect x=x_0 to Sx=x_D by adjacent NUMERIC rank
transpositions, using any fixed shortest path in the permutation of
rank labels. Intermediates may change which ranks occur in each half;
they are auxiliary ORIGINAL input corrections, not actual sorting
checkpoints or free input transformations.

For example, at each step form the target ranks read at the positions
currently occupied by numeric ranks0,...,2H-1. Swap an adjacent
inversion of this target sequence. Its inversion count decreases by1,
so the path is shortest and ends at Sx. For each edge compute(1) on
its own full current input under the SAME word distribution. Then

    mu(Sx)-mu(x)=sum_(j=0)^(D-1) [p_+(x_j,a_j)-p_-(x_j,a_j)]. (2)

This sum is legitimate: exact differences telescope along ONE shared
rank-input path. It is not a sum of separate worst states or source
maxima. Every correction law depends on the current input and its
current lower-rank mask. Choosing an independently worst sign per
edge would destroy the compatibility that(2) preserves.

198 gives mu(Sx)<=E_H<2H. Thus a general O(H) macroband expected
bound would follow from a uniform O(H) upper on the NEGATIVE of
the signed sum in(2). This is a precise paid disorder gate, not a
proved bound. The trivial |p_+-p_-|<=1 only gives O(D), and D can
be quadratic. Taking absolute values also discards the important
cancellations. No unknown signed budget is silently treated as small.

## The H7 excess has an explicit four-edge explanation

For388's input x=(8,6,9,10,11,12,13|0,1,2,3,4,7,5), the canonical
shortest rank correction to its sorted halves has adjacent-rank
indices6,5,7,6. The exact event laws are

| step | rank pair a,a+1 | p_+ | p_- | p_0 | mu(next)-mu(current) |
|---|---|---|---|---|---|
|1|6,7|43/210|121/420|71/140|-1/12|
|2|5,6|1/16|3/140|513/560|23/560|
|3|7,8|1/16|3/140|513/560|23/560|
|4|6,7|8/35|8/35|19/35|0|

The total is -1/840, exactly388's actual expectation difference.
The first negative contribution is almost canceled by the next two
positive contributions. The last law has substantial probability
of meeting in each orientation but net zero. Bounding meeting counts
alone, assuming all internal disorder is beneficial, or declaring
all first meetings have their initial orientation would be incorrect.

The memoized laws use424,587,587,363 states respectively, each much
smaller than enumerating every path separately, but this finite
efficiency is not an all-H complexity claim. Direct numerical replay
of ALL5040 words independently verifies each law and the four total
cost differences. No all-H superlinear lower or O(H) upper follows
from this example.

## Relation to the all-input whole-word objective

387 proves actual completed-long-span bands reduce to fixed-role
proper-colored graphs, obtaining O(Nlog²N) WORD expectation through
194. For a single macroband,198's exact sorted-half reflection is too
small a state class by388. Equation(2) locates the missing internal
disorder traffic as a signed common-rank compensation. A usable
uniform bound needs its true sign/correlation structure, or a different
actual potential; simply sort the input halves is not authorized.

Even proving O(H) in this macroband would not by itself solve the
deterministic all-input Shellsort optimum: general band embeddings,
cross-band rank compatibility, word selection, and386's exponential
risk obstruction remain. Full-support words have quadratic comparison
scans, so they do not solve the secondary uniform-input average TOTAL
NlogN question. The probability in(1)-(2) is over WORD order, never
uniform INPUT cost. Full main and secondary goals stay active.

## Independent verification scope

The verifier imports ONLY the new event algorithm under test; all
reference event probabilities and fees use direct numerical runs
over complete diagonal permutations. It checks both arrays before
first meeting, exact coalescence afterward, cost signs, path length,
telescoping and the H7 coefficient table. No old kernel or frozen
verifier is imported. General formulas use307's proved first-collision
identity and finite conditional-state reasoning, not extrapolated data.

Completed independent audit:3930 adjacent-rank input cases and41714
ALLword paired numerical histories, plus746 complete small input
correction paths with4612 shortest-path edges. The H7 coefficient
table is independently checked on all5040 words for EACH of its four
edges (20160 paired event histories). Both arrays agree after first
meeting and differ only by the adjacent labels beforehand. Costs and
event probabilities match the new subset-state DP exactly.

Minor strictness clarification for385: the intermediate inequality
qd²L/[128t(2d-3)]>qdL/(256t) is strict when L>0; at L=0 both sides
are0 and the necessity is vacuous. Its necessary L bounds and all
capacity conclusions are unchanged. This records the endpoint without
modifying frozen385 source bytes.
