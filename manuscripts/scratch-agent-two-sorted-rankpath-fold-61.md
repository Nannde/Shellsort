# Two-sorted rankpath folds, unweighted gross action, and an exact word maximum

2026-10-11. Independent continuation of the divisor/barrier risk closure.
No frozen source, §270, main index, Lean source, or guide is modified.
This note proves a lossless integer fold/action representation of standard
Shellsort on the **two-sorted input class**, including arbitrary odd words,
finite boundaries, exact moves, comparison records, and risk polynomials.
It does not solve the optimal arbitrary-input Shellsort asymptotics.

Existing sources were checked: main §158 already has two-list coarea and
active rank-clock accounting; Report 29 already has increasing-rank
chain-counter DP; the rank-grid note already gives the exact local merge
maximum. Those interfaces are reused and credited. The distinct structural
specialization here is that two-sorted odd passes update the whole rankpath
pointwise, their **unweighted** action becomes a fee on one integer edge,
and a fixed word's worst moves reduce to one scalar template parameter.
Root independently proposed the fold/action and nearest-remainder formulas
and checked them; the proofs and verifier here are independently developed.

## 1. The finite rankpath and its retained zero count

Let x be a distinct permutation on positions 0,...,N-1 with both parity
subsequences increasing. Reading ranks 0,...,N-1 in increasing order, write
A if the token occupies an even position, B otherwise. This colorword
uniquely determines x. At rank cut τ define

$$
a_τ=\#A_{<τ},\quad b_τ=\#B_{<τ},\quad h_τ=a_τ-b_τ.
\tag{1}
$$

Thus h_0=0, h_N=ε=N mod 2, and every slope is +1 for A or -1 for B.
Crucially the total low-key count is τ=a_τ+b_τ. A height by itself describes
one cut, while reconstruction after a pass uses both τ and the new height:

$$
a'_τ=(τ+h'_τ)/2,\qquad b'_τ=(τ-h'_τ)/2.
\tag{2}
$$

The finite parity capacities are ceil(N/2) and floor(N/2). Every unit-step
walk of length N from 0 to ε is one legitimate colorword: its final counts
fix those capacities, and its earlier counts cannot exceed their final ones.

For an odd gap q=2r+1, define the periodic triangular fold

$$
F_q(h)=-r+\min(v,2q-v),\qquad v=(h+r)\bmod 2q\in[0,2q).
\tag{3}
$$

The main endpoint statement is exact:

$$
\boxed{h_τ(F_qx)=F_q(h_τ(x))\quad(0\le τ\le N).}
\tag{4}
$$

The notation on the left means applying a complete gap-q numerical sort;
on the right F_q is the scalar map (3). All later scalar formulas use (3).
It maps into [-r,r+1], preserves integer parity, fixes 0 and 1, and changes
each unit slope to a unit slope. It covers odd N, q≥N noops, and q=1.
For q=1 it is the rank-cut parity τ mod 2, giving a globally sorted array.

## 2. An independent finite-padding proof of the triangular fold

At one cut, the threshold-zero sites are the first a even and first b odd
sites. Extend to all integer positions by the exact two-step binary profile
B(a,b): zeros at even sites 2i with i<a and odd sites 2j+1 with j<b.
For an actual finite cut, the extension is all zero to the left of 0 and
all one to the right of N-1. No low keys or padding counts are omitted.

For arbitrary integer a,b, the profile differs at finitely many sites from
the reference binary step that is zero at i<0 and one at i≥0. In residue
c∈{0,...,q-1}, define its finite signed zero charge as the sum of those zero-
indicator differences. Intrinsic complete q-sorting replaces that chain by
zeros at c+kq for k<charge(c). This definition handles negative charges
without summing an infinite number of zeros.

For an original finite profile, charge(c) is exactly the number of its zeros
in the actual q-chain, between zero and that finite chain's length. Therefore
its sorted zeros remain inside the actual finite interval, and intrinsic
sorting is exactly the ordinary finite complete pass. Ordered padding never
introduces a comparison with an inverted outside token.

The intrinsic sort commutes with translation. Explicitly, translating by 2
sends residue c to c'=(c+2) mod q and chain index k to k+d, where
c+2=c'+dq. The charge becomes charge(c)+d, so its sorted cutoff translates
by the same amount. Translation by 2 changes (a,b) to (a+1,b+1).
Consequently output height a'-b' is invariant under adding the same integer
to a and b; it depends only on h=a-b.

The output is still two-sorted. Intrinsic chain sorting preserves pointwise
binary order: a profile with more zeros everywhere has an earlier-or-equal
sorted cutoff on every chain. Applying this fact to B_i≤B_(i+2), and using
translation commutation, gives the same inequality after the q-sort.
Its even and odd zero sites are therefore prefixes with two cutoff counts.

It remains to compute the one-variable map. For h≥0 translate to (a,b)=(h,0).
Increasing h to h+1 adds one zero at site 2h. Write h=uq+s, 0≤s<q. The residue
is 2s mod q and the old charge of that residue is u. The new sorted zero has
parity (2s mod q)+u, so output height increases by

$$
(-1)^{u+\lfloor2s/q\rfloor}.
\tag{5}
$$

Because q=2r+1, this gives + signs for s=0,...,r and - signs for s=r+1,...,2r
when u is even, with signs reversed when u is odd. Consecutive blocks join
into an initial increasing segment of length r+1, then alternating decreasing
and increasing segments of length q. Starting at output height zero, this
is exactly (3) for h≥0.

For h=-b≤0 translate to (a,b)=(0,b). The new zero is at site 2b+1. Writing
b=uq+s gives parity 1+floor((2s+1)/q)+u. The output-height increments as b
increases are initially - for r steps, then + for q steps, then - for q steps,
and so on. This gives the negative half of the same formula (3), including
r=0. This derivation is independent of the matching-regime argument.

Finally thresholding commutes with complete numerical sorting. Every binary
threshold has the above finite fold, and the numerical output retains the
increasing parity subsequences. Its parity rank counts are therefore (2),
which proves (4) simultaneously on the whole rankpath. At τ=N, h_N=ε is
fixed by every fold, so the unequal finite parity capacities remain correct.

## 3. Exact unweighted gross action, including multiple winding

At the next increasing rank τ, write current lower-key counts a,b and h=a-b.
If that rank is A, its original site is 2a; if B, its site is 2b+1. A complete
insertion pass uses exactly its entry same-q-chain inversion count. Charge
each such inversion once to its larger endpoint as that rank is assigned.

For an A/up step, all earlier A ranks lie physically left and cannot be
inverted. Lower B ranks to its right and in its q-chain have index
j=a+r+qℓ<b, ℓ≥0. For a B/down step, lower A ranks to its right have index
j=b+r+1+qℓ<a. Thus the exact local move actions are

$$
g_A(h;q)=\max(0,\lceil(-h-r)/q\rceil),
$$

$$
g_B(h;q)=\max(0,\lceil(h-r-1)/q\rceil).
\tag{6}
$$

Summing these local integer counts over the rankpath gives actual W_q.
There is no threshold integral, no rank-distance weight, and no projection
of endpoint token displacement in this formula. It counts all initial q-
chain inversions, hence all successful insertion shifts, even when a token
swaps several times in the pass.

On an undirected edge e↔e+1, one up/down traversal pair has fee

$$
A_q(e)=g_A(e;q)+g_B(e+1;q)
=\max(0,\lceil(|e|-r)/q\rceil).
\tag{7}
$$

The rankpath starts at 0 and ends at ε∈{0,1}. Every edge has equally many
up/down crossings except edge 0, which has one extra up crossing for odd N.
Both directed actions on edge 0 are zero. If n_e is the paired crossing count,

$$
\boxed{W_q=\sum_e n_eA_q(e)
=\frac12\sum_{τ=0}^{N-1}A_q(\min(h_τ,h_{τ+1})).}
\tag{8}
$$

This is the required deweighted gross-action identity.

## 4. Nearest-remainder edge folding and a whole-word action

Let E_q(e)=min(F_q(e),F_q(e+1)). The quotient/remainder representation is

$$
d=\lfloor(e+r)/q\rfloor,\quad u=e-qd\in[-r,r],
$$

$$
\boxed{E_q(e)=(-1)^du,\qquad A_q(e)=|d|.}
\tag{9}
$$

To verify it directly, on this centered quotient block the vertex fold is
u for even d and 1-u for odd d. At the right boundary the adjacent block
joins with the same edge minimum. Its slope is (-1)^d. Since q is odd there
is no nearest-integer tie: d(-e)=-d(e), and E_q is odd while A_q is even.

For any fixed odd word w=(q_1,...,q_s), evolve every integer edge e by (9),
using the same gaps for every e. Let its cumulative fee be

$$
A_w(e)=\sum_{j=1}^s A_{q_j}(e_{j-1}),\qquad
 e_j=E_{q_j}(e_{j-1}),\quad e_0=e.
\tag{10}
$$

It is even, nonnegative, and A_w(0)=0. A folded original unit edge remains a
unit edge; orientation can reverse, but an up/down crossing pair stays a
pair. Hence arbitrary order and repeats cause no difficulty:

$$
\boxed{W(x;w)=\sum_e n_e(x)A_w(e)
=\frac12\sum_{τ=0}^{N-1}A_w(\min(h_τ,h_{τ+1})).}
\tag{11}
$$

All costs are evaluated on one actual original path. This is not a sum of
independent per-stage maxima. The fold quotient |d| retains the multiple-
winding cost that endpoint slope changes discard.

## 5. Endpoint slope flips: the exact discrepancy and matching condition

On edge e, the scalar fold derivative is (-1)^A_q(e). A rank's A/B label
flips exactly when A_q(e) is odd. Therefore

$$
\boxed{W_q-\tfrac12\#\{\text{flipped rank labels}\}
=\sum_{τ=0}^{N-1}\lfloor A_q(\min(h_τ,h_{τ+1}))/2\rfloor.}
\tag{12}
$$

This nonnegative discrepancy can be large. For N=10, take

    x=(5,0,6,1,7,2,8,3,9,4), q=3.

The actual pass uses 5 moves but only 6 ranks change parity labels, giving
an endpoint estimate of 3. Ranks 4 and 5 each swap twice and retain their
original parity label. The missing gross action is 2, exactly (12).

A two-sorted array is p-sorted, for odd p=2s+1, iff its entire rankpath lies
in [-s,s+1]. This follows either from the fixed points of (3), or from (8):
all traversed edge fees vanish exactly when the path stays in that strip.

Now suppose entry is also p-sorted and p≤3q. Its traversed edges satisfy
|e|≤s≤(3q-1)/2, so A_q(e)≤1. Then (12) has zero discrepancy, and
W_q is exactly half the slope-flip count.

There is also a direct physical matching proof. Even chain offsets are
sorted because entry is two-sorted. For odd offsets t≥3, the distance tq
is p plus a nonnegative even distance, so is sorted by the retained p and
2 orders. Thus every q inversion is between adjacent q-chain sites.
Two such inversions cannot overlap: their outer sites are distance 2q and
already ordered. The complete pass therefore swaps a disjoint matching,
uses at most floor(N/2) moves, and each affected rank changes parity once.
This matching conclusion is explicitly limited to the stated retained regime.

## 6. Exact worst moves of a fixed word need only one parameter

Put k=floor(N/2). There are k paired edge crossings in any original rankpath.
Using the even, nonnegative fee A_w from (10), the exact answer is

$$
\boxed{\max_{x\in\mathrm{Fix}(2)}W(x;w)
=\max_{1\le j\le k}
\left[\sum_{e=1}^jA_w(e)+(k-j)A_w(j)\right],}
\tag{13}
$$

with value zero for k=0. It holds for arbitrary odd words, even those not
ending in 1. In particular the answer is identical for N=2k and N=2k+1.

Proof of the upper: choose a visited edge of largest fee M=A_w(j), j≥1.
To reach it, the path must traverse the edges of absolute levels 1,...,j
at least once in paired crossings. A positive excursion of an even-ended
walk also traverses the zero-fee edge 0, consuming one additional pair;
ignoring that pair only weakens the upper. For an odd-ended walk the unmatched
0→1 crossing has zero fee and gives access to either side. Subtract one paired
crossing for each of the j forced edges. All other k-j pairs have fee at most
M. This bounds the cost by the bracket in (13). If all visited fees are zero,
the bound is immediate.

Attainment is explicit. Use the rankword

$$
B^j(AB)^{k-j}A^{j+ε}.
\tag{14}
$$

It descends j edges, performs k-j additional back-and-forth pairs at edge -j,
and returns to height ε. Its cost is exactly the bracket. Thus the upper is
attained by one of only k arrays, with no permutation enumeration or suffix
oracle. For odd N this template is the even-N template followed by the new
global maximum at the last physical site; the extra rank is inert.

Compute A_w(1),...,A_w(k) by (9) in O(k|w|) integer arithmetic operations,
then evaluate (13) by one prefix-sum scan. This is an exact worst-move oracle
for a fixed merge word, much smaller than an exponential remaining-cost
Bellman state. Bit complexity must still account for arithmetic sizes.

For example w=(5,3,1), N=8 has fees (1,2,3,2), maximum 9 at j=3, and the
explicit worst input (3,0,5,1,6,2,7,4). This word is not claimed optimal:
small exact searches give a better word (3,1) with maximum 7 at N=8.

## 7. Strict descending odd normal form within this input class

Every even pass is inert on a two-sorted array, and all complete passes retain
two-sortedness. After an odd p has been executed, every odd q≥p is inert,
because q=p+2a for a≥0 and retained p/2 orders imply that distance is sorted.
Equivalently the current edge image lies in [-r_p,r_p], and every larger-q
nearest quotient in (9) is zero.

Therefore delete all even gaps, vacuous gaps, repeats, and any odd gap that
is not a new strict minimum. Moves and output are unchanged, while actual
comparisons can only decrease by deleting these noops. The remaining word
is strictly descending and odd. A universal merge of this class requires
gap 1: an array with one adjacent inversion and all other ranks sorted is
fixed by every gap ≥2. Everything after gap 1 is inert and can be deleted.

Thus move-optimal and comparison-optimal universal two-sorted merges both
admit a strict descending odd word ending in 1. This is a special-class
normal form; it does not justify descending normalization for arbitrary
Shellsort inputs or for the main fundamental-gap matching problem.

Combining with (13) gives an exact finite variational expression for the
move-only optimum in this class: minimize its bracket maximum over strict
odd gap dictionaries ending in 1, while every edge follows the shared signed
nearest-remainder dynamics (9). This replaces factorial permutations by
integer edge trajectories. No asymptotic value of that minimum is proved.

## 8. Exact finite risk transfer, including actual comparison records

The directed action is retained for integer polynomial exponents. At original
rank time τ and edge h→h+σ, follow the two endpoint heights through the vertex
folds of the word. Before each pass their difference is the current slope
σ_j∈{+1,-1}. Sum g_A or g_B from (6) to define the integer move action
L_w(h,σ). It is independent of τ.

With P_0(0;t)=1, propagate the finite walk transfer

$$
P_{τ+1}(h+σ;t)\mathrel{+}=t^{L_w(h,σ)}P_τ(h;t).
\tag{15}
$$

Discard states that cannot reach ε in the remaining steps. Its final
coefficient polynomial P_N(ε;t) is exactly

$$
\sum_{x\in\mathrm{Fix}(2)}t^{W(x;w)}.
\tag{16}
$$

For scalar t evaluation, precomputing directed move actions costs O(N|w|),
and the walk transfer has O(N²) states/transitions. Coefficient operations
carry an additional degree and bit-complexity factor. There is no suffix-
value oracle and no enumeration of binom(N,ceil(N/2)) inputs.

Actual comparisons add a failed-comparison indicator. At a current cut use
a=(τ+h)/2 and b=(τ-h)/2. A new rank has a failed insertion comparison iff
there is a lower rank physically to its left in the same q-chain. Direct
counting gives

$$
f_A=1[\ a\ge q\ \text{or}\ (a+r)\bmod q<\min(a,b)\ ],
$$

$$
f_B=1[\ b\ge q\ \text{or}\ (b+r+1)\bmod q\le\min(b,a-1)\ ].
\tag{17}
$$

The first option is a previous own-parity rank; the second a previous
opposite-parity rank. Add f to g in each pass before applying its fold.
The rank time τ is now needed, but is already the DP's clock. This gives
an exact actual-comparison partition in O(N²|w|) scalar arithmetic operations.
The one-parameter worst-move formula (13) is not asserted for comparisons.

The transfer also encodes the full output risk ensemble. Each transition
emits the final slope obtained after all vertex folds. To compute the risk
mass of a specific final two-sorted output, retain only transitions emitting
its rank colorword. Its fiber polynomial is then computed by the same DP.
This is a finite weighted transducer with O(N²) clock-height states, not
merely a global-moment match. If a preceding completed g=2 barrier has
constant risk density A(t), multiply these fiber polynomials by A(t), as
proved in the frozen closure note. Arbitrary nonuniform two-sorted entry
weights require their own exact representation; they are not reset to uniform.

## 9. A rigorous structured-merge upper, and its precise scope

Choose the descending odd gaps 2^j+1 below N, for j≥1, and append 1.
The virtual preceding gap 2^(j_max+1)+1 is at least N and hence vacuously
sorted. Consecutive gaps obey p=2q-1≤3q; the last 3→1 also obeys p≤3q.
The retained matching lemma therefore pays every pass by at most N/2 moves
and at most W+(N-q)_+≤3N/2 key comparisons. There are O(log N) passes,
giving O(N log N) moves and comparisons on the two-sorted input class.
Small N is covered by just gap 1 and a virtual gap 3.

This is a structured merge bound. Obtaining a two-sorted entry from an
arbitrary original permutation can be expensive; it does not supply an
O(N log N) comparison sort or contradict the known universal lower bound.
The exact maximum of this specific word is given by (13). Finite examples
include 9 at N=8, 23 at N=16, 57 at N=32, and 137 at N=64. These values are
exact word evaluations, not evidence for an asymptotic optimum.

## 10. Independent audit and what remains

Verifier: `verify_agent_two_sorted_rankpath_fold_61.py`.
Audit: `scratch-agent-two-sorted-rankpath-fold-audit-61.json`.
No existing implementation is imported. Actual complete insertion is checked
against direct physical lower-key inversion/record counts for each rank;
those checks are independent of the scalar fold and cycle formula.

The audit passes:

- 53,832 actual complete passes on all two-sorted rank allocations for N≤14,
  including q≥N, q=1, odd N, and multiple winding;
- 702,776 rank edges and 1,405,552 direct physical per-rank checks;
- 237,681 retained-p matching cases and 726 signed finite-padding templates;
- 113 arbitrary-order distinct odd words ending in 1, through 19,828 actual
  input runs, with the exact one-parameter maximum and explicit attainers;
- 20,352 normal-form input checks, including repetitions and even noops;
- 144 move/comparison partition polynomials and 206 actual-output risk fibers;
- the multiple-winding counterexample, and structured-word worst templates
  actually run through N=1024.

The finite move optima at N=4,6,8,10 are 3,5,7,9. They are stated only as
finite exhaustive results, not extrapolated to a linear merge theorem.

The main positive result is the exact fold/action compression and lossless
risk transfer, with actual same-path gross counting. The remaining asymptotic
problem is to optimize the common odd gap dictionary under (13), or use the
compressed risk model to obtain useful bounds with compatibility retained.
Neither the two-sorted optimum's asymptotic scale nor arbitrary-input optimal
Shellsort complexity is solved by this note.