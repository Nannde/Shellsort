# Shared birth-rank packing: all Green creation charges on one actual input

Date: 2026-10-10. Independent proof scratch; shared main file unchanged.

This note strengthens the earlier creation ledger into a same-input,
shared-block lower. It leaves the disjoint knapsack theorem intact but
removes the inference that Green witnesses can only be combined using
separate position blocks. A canonical nested family of masks admits a
common rank assignment and simultaneous lower at every pass.

## 1. General chronological nested-cut packing

Let B>=1, let q_0,...,q_(s-1) be any positive gap word, and let
I_0,...,I_(s-1) be nested physical subsets of [0,B):

    I_0 subset I_1 subset ... subset I_(s-1).

Non-strict inclusions and cardinality jumps are allowed. Assume each
I_j is a binary low-set fixed by every earlier pass q_i, i<j. Equivalently,
for every valid physical edge x->x+q_i with i<j,

    x+q_i in I_j => x in I_j.                        (1)

Define the target binary inversion charge

    c_j=# {x<y<B: q_j divides y-x, x notin I_j, y in I_j}.

### Theorem 1 (one common initial rank assignment)

There is a single permutation of [0,B) whose actual execution of the
whole word satisfies, at every stage,

    kappa_(q_j) >= c_j,
    total moves >= sum_j c_j.                       (2)

Proof: assign ranks by the first index at which a physical position
enters the nested I_j; positions never entering form the final group.
Order the groups from earliest entry (lowest ranks) to latest entry.
Choose arbitrary distinct rank orders within groups. Then every I_j
is exactly the initial low-rank set of cardinality |I_j|.

Fix j. Its binary projection is already q_i-sorted for every i<j by
(1). Binary threshold projection commutes with complete gap-sort, so
all actual earlier passes leave this binary mask unchanged. At the
q_j-pass input, every high-before-low pair in that q_j-chain is a
real permutation inversion. Hence the move count is at least c_j.
The argument holds for every j on the same initial rank assignment;
charges are paid in different passes, so summing does not overcount
moves from one pass. QED.

This proof is static: no adaptive comparison history or per-stage
selection of a new maximizer is used. The nested initial cuts supply
all threshold compatibility at once. It does not assert that a cut
remains fixed after its own target pass; each *future* cut is separately
fixed by all passes preceding that future target.

## 2. Canonical semigroup birth cuts

Let S_0 be any additive submonoid of N_0 and set

    S_j=<S_0,q_0,...,q_(j-1)>, j=0,...,s.

The usual empty-prefix case is S_0={0}. Fix a block length B and let

    I_j={x in [0,B): B-1-x in S_j}.

These reflected masks are nested. They satisfy (1): if B-1-x-q_i is
in S_j, add q_i in S_j to deduce B-1-x in S_j.
Their q_j binary inversion count is exactly

    Gamma_(q_j)(S_j;B).

For endpoint u in [0,B), define its finite-prefix birth time

    tau(u)=min{j in {0,...,s}:u in S_j},

with tau(u)=s+1 for an endpoint still outside S_s. Assign ranks to
physical positions x in increasing lexicographic order of

    (tau(B-1-x), x).                                (3)

This specifies the canonical permutation, including the terminal
unborn group and a physical-increasing tie order.

### Theorem 2 (all creation Green charges share the same block)

The canonical permutation (3) has

    kappa_(q_j) >= Gamma_(q_j)(S_j;B) for every j,
    total moves >= G_B(Q;S_0):=sum_j Gamma_(q_j)(S_j;B). (4)

Moreover it is S_0-sorted. If a completed earlier prefix generates
S_0, the canonical input is fixed by that prefix, so (4) is an actual
whole-word lower, not merely a common-image state bound.

Proof of the additional S_0 claim: for g in S_0 and reflected endpoints
u+g,u, one has tau(u+g)<=tau(u), because g belongs to every S_j.
The physically earlier endpoint u+g therefore has no larger birth time;
if the times coincide, tie-breaking in (3) puts that earlier physical
position first in rank order. Every valid gap-g pair is increasing.
All other claims are Theorem 1 applied to these I_j. QED.

The word need not be decreasing, distinct, or repetition-free. A repeated
or already implied gap has Gamma=0; a gap >=B has no block edge and
also contributes zero. These cases require no special convention.

## 3. Copies, joint block optimization, and the pair-capacity bound

For global length D>=B, place floor(D/B) copies of (3) in physical
blocks with increasing disjoint contiguous rank bands, and take the
remainder as a sorted highest-rank block. Every gap-sort preserves
these blocks setwise and acts independently inside them, because each
chain visits rank-ordered segments. Therefore one global input has

    total moves >= floor(D/B) sum_j Gamma_(q_j)(S_j;B). (5)

Consequently

    worst_moves >= max_{1<=B<=D}
                         floor(D/B) G_B(Q;S_0).     (6)

One may also use a disjoint knapsack over different B values, but the
item value is now the whole shared-stage sum G_B, rather than one
individual stage charge. Different block lengths' birth permutations
are not automatically compatible on shared positions; (6) does not
claim their maxima can be added without a length budget.

The creation identity gives an exact endpoint expression:

    G_B = sum_{u in (S_s\S_0) intersect [0,B)}
          # {a>=1: u-a q_(tau(u)-1) in S_(tau(u)-1)}. (7)

Indeed every Green upper endpoint u is born exactly in S_(j+1)\S_j.
It is a hole before that stage and equals v+a q_j for an old source
v in S_j. Thus different stages' upper endpoints are disjoint, although
one endpoint may have multiple old sources at its own birth.

With the tie choice (3), the initial ordinary inversion count is

    C_tau=# {0<=v<u<B: tau(v)<tau(u)}.

All ordered endpoint pairs counted in G_B form a subset of these pairs,
so

    G_B<=C_tau<=binom(B,2).                          (8)

This proves a safe same-block pair budget for the new sum. It neither
claims the actual token pair associated with an endpoint stays at that
physical position, nor prohibits token-pair rebirth. The simultaneous
lower uses fixed binary masks, not endpoint-token identity.

Generally the birth permutation's actual total moves can exceed G_B.
For B=5 and word (3,2,1), its stage costs are (1,2,2), while the Green
charges are (1,2,1). Therefore G_B is a lower certificate, not an exact
actual-cost formula or an exact maximum oracle.

## 4. A strict gain over isolated principal witnesses

For D large and 1<=s<D/2, take the prefix

    Q=(D-1,D-2,...,D-s),

without appending gap 1. Before each of these targets the truncated
semigroup contains only 0 and earlier larger gaps. Each stage has
Gamma_(q_j)(S_j;D)=1, so the shared birth input pays at least s moves.

The old individually replicated Green bound is exactly 1: any item
with positive charge requires B>q_j>D/2, so only one block fits, and
that charge is 1. The old disjoint-stage knapsack also has value 1.
The new shared-stage certificate gives s. Taking s=floor(log_2 D)
shows an unbounded logarithmic improvement on an O(log D)-pass prefix.
This example is not a near-linear terminal and is not used as a general
complexity lower; it isolates the new packing gain.

If gap 1 is appended, its canonical principal charge is already
Theta(D), so this particular logarithmic ratio gain disappears. The
new lower remains mathematically valid, but one must not advertise
an asymptotic gain where another single-stage block already dominates.

## 5. General nested ideals repair the high-gap blindness family

For the prefix (D-1,...,D-s) followed by 1, choose s<D/2, M=D-2s.
Let a=floor(M/2), b=M-a. Define a constant nested family of low sets
for all passes:

    I=[0,s) union [s+a,D-s).

The middle physical interval [s,D-s) has binary word 1^a 0^b.
Every earlier high gap >=D-s connects only the left band [0,s) to
the right band [D-s,D), hence sends low to high. The mask I is fixed
by all those passes. Its final gap-1 binary inversion count is

    a b=floor(M^2/4).

Theorem 1 therefore recovers an Omega(D^2) lower for s=O(log D) using
one common rank assignment, despite every canonical principal Green
density being bounded. This shows that arbitrary nested ideal cuts
are strictly more expressive than the canonical single-origin S_j.
No full multicolor rank tree is needed merely to recover the order of
this particular blindness example.

## 6. A sharp width-one limitation for the full descending word

Consider the complete word

    Q=(D-1,D-2,...,1).

At target h, every gap >h has completed. Any binary mask fixed by that
prefix has at most **one** gap-h inversion. First, chain distances
2h,3h,... are already sorted by completed gaps, so any possible
inversion has positions (i,i+h). If there were two such inversions
(i,i+h) and (j,j+h), i<j, then position i is high and j+h is low,
with difference h+j-i>h. That pair is required sorted by an earlier
gap, a contradiction.

Hence *any* choice of one prefix-fixed binary ideal per pass, nested
or otherwise, has total certificate at most D-1. Canonical birth cuts
attain D-1: before h the semigroup is {0} union [h+1,D), and the sole
Green pair is (h,0).

For even D=2m, section 114's half-rotation input has actual moves
m^2=D^2/4 on this same word. Therefore even optimizing arbitrary
nested ideals in Theorem 1 leaves an unbounded factor gap. This is
a limitation of **one binary cut per pass**, not a counterexample to
the shared birth theorem or to all multicolor packing mechanisms.
The word has D-1 passes; this limitation alone does not establish a
no-go on O(log D)-pass schedules.

## 6a. Pratt's creation sum is exactly linear

For the complete decreasing Pratt word {2^a 3^b<D}, every target h
has its multiples kh for k>=2 already in the prefix closure whenever
kh<D: write k=2u+3v, and use earlier literal generators 2h,3h only
when their sizes permit them. Thus a Green pair at that stage can only
have lag one. Every new endpoint u can be represented as v+k h with
old v in S_j; if k>=2, k h is already old, contradicting that u is new.
Therefore k=1, with the unique predecessor v=u-h, and

    Gamma_h(S_j;D)=|(S_(j+1)\S_j) intersect [0,D)|.

Summing births from S_0={0} until gap 1 has completed gives exactly

    G_D(Pratt)=D-1.

This is a sharp warning against extracting a superlinear lower from
source-birth telescoping alone. The same-input theorem is valid, but
the canonical creation ledger can still miss multicolor cost. The
Pratt comparison overhead is Theta(D(log D)^2); that separate fact
must not be inferred as a moves lower from this linear Green sum.
## 7. A safe multi-cut extension needs an explicit overlap divisor

At pass j, one may select several rank cuts t in a set T_j, provided
all their initial physical masks are jointly nested across the entire
chosen family and each is fixed by that pass's earlier prefix. Choose
one common rank assignment for them. Then each target inversion with
endpoint ranks A>B is counted once for every cut t with B<t<=A.

If a proved bound c_j says every possible target inversion crosses at
most c_j selected cuts, then

    kappa_(q_j) >= (1/c_j) sum_{t in T_j} c_(j,t).    (9)

Summing over passes is safe. In the absence of such a bound, setting
c_j=|T_j| is always safe but may erase the gain. One cannot mechanically
sum all threshold inversions: that gives rank span A-B overpayment.
Proving a small overlap multiplicity for the actual feasible rank
assignment, or assigning pair channels to rank-LCA nodes, is exactly
the additional information needed beyond Theorem 1.

This statement is a sufficient packing interface. It does not assert a
small universal c_j, nor infer it from semigroup birth counts alone.

## 8. Independent finite checks

All 1,023 descending gap-subset prefixes for B=1,...,10 were evaluated
independently. Their canonical birth-rank inputs satisfied every
stage's actual move lower in (4). A separate search found the strict
B=5 example distinguishing actual cost from G_B. The proof applies to
unsorted and repeated words as well; the finite checks below extend to
such words and do not replace the threshold invariance argument.

Extended checks through B=6, word length up to four, every word over
gaps 1,...,B+1, and three initial semigroups ({0}, even multiples,
all nonnegative integers) covered 16,890 cases and 64,062 stages.
They verified the canonical input is S_0-sorted, the current threshold
mask at each stage is exactly the original reflected S_j, and the
actual move count dominates that stage's Green charge. Unsorted words,
repeated gaps, already-implied gaps, and gaps larger than the block were
all included; every check passed.

