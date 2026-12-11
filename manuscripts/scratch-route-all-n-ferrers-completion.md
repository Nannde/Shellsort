# All-N retained-order completion by an exact smooth-hole frontier

2026-10-16. Forward construction route, unregistered scratch. No frozen
file is changed or imported. Not Lean verified. This is a finite-size
sufficient tail compiler and an analytic exact support representation;
it does not solve the unrestricted Shellsort matching problem.
The standard preservation theorem, Pratt's 2/3 argument, Apéry shortest
paths, and binary search are reused without a novelty claim. The added
interface retains the **actual joint semigroup**, its exact smooth-hole
frontier, all unequal physical chain lengths, and the price of the
original acquisition prefix. This sharpens the conductor-only fallback
of §432 rather than replacing its proof with a new complexity record.

## 1. Actual retained entry and the finite Ferrers diagram

Let N>=1, and let A be any finite set of positive gaps actually held by
the current ordinary input. S=<A> includes zero. S need not be cofinite;
its gcd need not be one. A may contain gaps >=N, which are vacuous but
harmless. Define

    D_(S,N)={(a,b) in Z_>=0^2: 2^a 3^b<N and 2^a 3^b notin S}.

It is a down-set: an additive semigroup is closed under positive integer
multiples, so if a monomial is held, all monomials northeast of it are
held. The finite N cutoff is also a down-set. Thus row b is exactly
0<=a<A_b for a nonincreasing finite sequence A_b. Let p=sum A_b.

**Completion theorem.** Execute once each gap 2^a 3^b for (a,b) in
D_(S,N), in decreasing numerical order. This is a fixed legal sorting
word for EVERY ordinary N-input holding A. It is determined by N and A,
without inspecting the input. It works with arbitrary earlier acquisition
order and repetitions. No physical divisor partition is frozen in its
cost proof, so changes of gcd and cross-divisor traffic do not need a
free atom-transport assumption.

Proof: before executing g, both 2g and 3g are already held. If a parent
is >=N its order is vacuous. If it is in S it was held at entry.
Otherwise its monomial lies in D and the larger parent was executed
earlier. Preservation keeps these orders true. Each actual g-chain
therefore holds local gaps 2 and 3, hence every local gap >=2. Its only
inversions are adjacent and cannot share a vertex: two overlapping
adjacent inversions would violate local gap 2. Executing g corrects
these disjoint pairs. Gap 1 is either initially held or occurs in the
word, which proves full sorting. This proof concerns the same actual
array at every stage, with no image-law reset.

For fixed cofinite S, the infinite smooth-hole diagram D_S is finite.
Its area p(S) gives the homogeneous sufficient move density p(S)/2.
For growing S or short N, use the finite D_(S,N) and the exact bounds
below. Nothing treats p(S_N) as a uniform constant.

## 2. Sharp one-pass bounds with every unequal chain paid

Write

    M(N,g)=g floor(N/(2g)) + max(0,(N mod 2g)-g).

This equals sum_r floor(L_r/2) over the actual, possibly unequal,
g-chain lengths. For any input holding 2g and 3g,

    W_g <= M(N,g),
    C_g <= (N-g)_+ + M((N-g)_+,g).                 (1)

Both bounds are simultaneously sharp for the entry class Fix(2g,3g).
On a chain of length L, moves are the number of inverted adjacent
matching edges. A non-root inverted edge contributes one additional
comparison beyond the L-1 obligatory insertion tests; a root inverted
edge does not. Hence

    W_chain<=floor(L/2),
    C_chain<=L-1+floor((L-1)/2).

For even L, reverse pairs (0,1),(2,3),... . For odd L, leave position 0
and reverse pairs (1,2),(3,4),... . These ordinary chain inputs attain
both bounds. Apply them in every real residue chain using the initial
identity ranks; the result still holds 2g and 3g. This establishes the
joint sharpness, not merely two unrelated attaining inputs.

For the compiled tail Q, therefore, on every actual retained input,

    W_Q <= sum_(g in Q) M(N,g) <= Np/2,
    C_Q <= sum_(g in Q)[N-g+M(N-g,g)],
    B_Q = sum_(g in Q)(N-g),
    TOTAL_Q <= sum_(g in Q)[M(N,g)+N-g+M(N-g,g)] + B_Q.  (2)

TOTAL means W+C+B, as in the current project convention. The per-pass
maximizers in (1) are NOT claimed simultaneously attainable across Q.
Equation (2) is an upper on the actual single history. In particular
C_Q<=3Np/2 is a safe simple consequence, with all scans retained.

## 3. Exact arithmetic elimination of Apéry states for smooth supports

Suppose every retained generator is a monomial 2^ai 3^bi. Then for
EVERY a,b>=0, without an N cutoff,

    2^a 3^b in <2^ai 3^bi : i>
       iff some i has ai<=a and bi<=b.               (3)

The forward direction is the substantive exact simplification: the
additive closure cannot acquire a new 2/3 monomial outside the
multiplicative upward closure of the original support.

Proof: if no generator divides the target, assign every generator with
ai>a to group I, and all the others to group II, whose bi>b. Any alleged
positive representation gives

    2^a 3^b = U 2^(a+1) + V 3^(b+1), U,V>=0 integers.

Modulo 2^(a+1), the equation implies 2^a divides V. V cannot be zero
because the left side is not divisible by 2^(a+1). Thus V>=2^a, and
V 3^(b+1)>2^a 3^b, a contradiction. The converse follows by multiplying
a divisor generator. The proof also works for any two coprime integer
bases >=2; no primality assumption is needed.

Consequently, with the empty minimum interpreted as infinity,

    A_b = min( ceil_log2(N/3^b), min_(i:bi<=b) ai ),   (4)

where ceil_log2 here means the first a with 2^a 3^b>=N. This is an
integer stopping exponent, not a floating-point logarithm. Arbitrarily
large retained moduli need no q-dimensional Apéry array. A sorted
exponent frontier and O(log N) cutoff rows suffice. Dominated generators
may be removed. If the smooth support has gcd 1, it contains a pure
2-power and a pure 3-power (or 1), so the infinite diagram is finite.

For example S=<4,9>, the infinite diagram is the exact 2-by-2 rectangle.
For EVERY N>=7 the compiled tail is (6,3,2,1). A conductor-only Pratt
fallback below c=24 would use ten gaps. At N=200 the exact sufficient
tail bounds are W<=397, C<=1179, B=788, TOTAL<=2364. This is a
conditional improvement in the fallback certificate, not a full sorter
cost until the acquisition is paid.

The equality (3) is special to two bases. It must not be extended
without proof to three prime coordinates: 30=3*4+2*9 belongs to <4,9>
although neither generator divides 30. Here 30 is a 2/3/5 monomial.
This example only delineates the proven positive interface.

## 4. General retained generators and finite resource honesty

For general A, choose q=min A and compute exact Apéry thresholds w_r,
allowing infinity for unreachable residues. A target m belongs to S
iff w_(m mod q)<=m. Along a row b, this membership is monotone in a.
Binary search on the integer range from 0 through the first exponent
with 2^a 3^b>=N finds A_b in O(log log N) membership queries per row.
The finite cutoff supplies the sentinel even when S is noncofinite.
After an Apéry table exists, the descriptor uses O(log N) rows and
O(log N log log N) membership queries; expanding the actual word takes
at least p output operations. These are schedule-construction costs,
not hidden comparisons performed by Shellsort on its input.

The implementation returns an explicit ResourceUnknown exception, with
no answer or partial word, if the q-array, row, or word-output budgets
are exceeded. For pure smooth support it bypasses the q-array entirely.
The verified 4097-bit N example with generators 2^2000 and 3^1700
constructs the descriptor with an Apéry modulus budget of only 1.

## 5. A concrete original-input schedule, with acquisition paid

Let P be ANY fixed prefix and A its positive gaps. Full passes preserve
all completed orders, so its actual output holds A. Apply Q_(S,N) above.
The concatenation P Q is a complete legal fixed sorter on every original
N-input. No feasibility or uniform-image hypothesis is added.

For a simple fully explicit bound, let

    U(N,h)=sum_(real h-chains) binom(L_r,2).

Each actual original-prefix pass has BOTH W_h<=U(N,h) and C_h<=U(N,h).
Vacuous h>=N passes are deleted. Thus the compiler returns

    max W_(P Q) <= sum_(h in P,h<N) U(N,h) + W_tail_upper,
    max C_(P Q) <= sum_(h in P,h<N) U(N,h) + C_tail_upper,     (5)

with B equal to the sum of N-gap over every executed prefix and tail
occurrence. Stronger actual-prefix bounds may replace the chain caps,
but acquisition can never be omitted. Repeats in P keep their real
scans even when their moves are zero. For P=(4,9), for example, the
actual complete word is (4,9,6,3,2,1), not a free Fix(4,9) algorithm.

This gives a constructive fallback for a retained-constraint search:
a candidate paid prefix can be terminated at once by a certified tail,
using one shared semigroup diagram instead of summing separate divisor
obligations or constructing an exponentially large rank graph. It
provides an admissible upper and an ordinary executable word. It does
not certify that this fallback is the best tail, nor improve Pratt's
unrestricted O(N log^2 N) asymptotic bound.

## Verification

New files only:

- scratch-route-all-n-ferrers-completion.py: pure compiler and finite bounds;
- scratch-route-all-n-ferrers-completion-verify.py: independent literal verifier;
- scratch-route-all-n-ferrers-completion-audit.json: its dedicated new audit.

The verifier independently computes coin-DP semigroup membership and
enumerates monomials rather than using the compiler's Apéry/frontier
algorithm. It runs literal standard insertion on ordinary arrays and
checks every intermediate 2g/3g order, retained order, W, and C. It also
constructs joint sharp one-pass attainers. Final exit 0: 1590 independent
finite frontiers; 10000 exact smooth-additive/divisibility identities;
16289 ALL-N joint matching attainers; 10216 exhaustive held complete
histories and 45313 actual tail passes; 1584 fully paid original-input
sorters with arbitrary prefix order/repetitions/non-smooth gaps; one
huge no-Apéry frontier and three resource UNKNOWN cases. No registered
verifier was imported or run, and no old audit was overwritten.

The main unrestricted all-fixed-schedules moves/comparisons matching
goal stays ACTIVE and OPEN. The audited Poonen lower and Pratt upper
are unchanged. This result is a positive analytic all-N tail interface;
the missing final task remains a growing paid prefix/whole-word budget
that improves the global upper, or a matching unrestricted lower.
