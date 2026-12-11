# A genuine random-macroband input beats the sorted-half envelope

2026-10-14. Root alone. Exact finite actual-history counterexample,
not Lean-verified. Builds on193/194's macroband,198's proved restricted
sorted-half formula and306's common rank-path interface. Those are
prior results, not new claims. Main and secondary objectives remain open.

## The specific extension that is false

Let N=2H and execute each gap H+d,d=0,...,H-1, once in a uniformly
random permutation. These are complete standard insertion passes,
each of whose chains has at most two elements; its successful shifts
are exactly the physical matching compare-exchanges
(i,H+i+d),0<=i<H-d. The band alone need not sort the whole input.

198 proves that for inputs with BOTH halves internally ascending,
the largest expected moves is the exact half-rotation expression E_H.
For H=7, that value is85/8. Extending this as an upper to all inputs
is FALSE. Take the ordinary permutation

    x=(8,6,9,10,11,12,13 | 0,1,2,3,4,7,5).            (1)

Its two halves are not sorted. Actual execution over ALL5040 words
has total53556 successful shifts, hence

    E_WORD W(x)=53556/5040=4463/420
               =85/8+1/840.                           (2)

Sorting the SAME halves internally gives

    y=(6,8,9,10,11,12,13 | 0,1,2,3,4,5,7),

with actual total53550 shifts/5040 words, exactly85/8. The half rotation
z=(7,8,9,10,11,12,13 | 0,1,2,3,4,5,6) has the same total53550.
Thus x exceeds the MAXIMUM of ALL sorted-half inputs, not merely
the cost of its own sorted version. A rank-path reflection proof
that assumes both halves ascending cannot be promoted to x.

Every word costs exactly H(H+1)/2=28 key comparisons in this band.
The difference concerns successful moves. It is not a comparison
or complete-sort counterexample, nor a statement about uniform input
expectation. Appending any sorting suffix pays additional real fees;
one cannot infer a full-word upper from these band totals.

## Exact orderwise accounting and its small net difference

For each SAME diagonal word compare W(x)-W(z). All5040 differences
have the histogram

    -3:197, -2:66, -1:802, 0:2490, 1:1462, 3:23.

The counts sum5040; their weighted sum is6. Consequently the net
expectation excess is6/5040=1/840. This is not inferred from floating
means or sampled words. Many orders make x cheaper, while others
make it dearer; the shared order law is essential.

For example diagonals(2,0,1,3,4,5,6) give W(x)=10 and W(y)=W(z)=9.
Both matching and direct standard insertion implementations reproduce
every reported cost. Arrays evolve from the original input without
resetting halves or choosing a new source between passes.

The tiny excess does NOT disprove an O(H) upper for arbitrary inputs,
the looser bound2H, or194's already proved O(HlogH) harmonic bound.
Those general improvements remain separate questions. It disallows
the particularly tempting exact domination by the sorted-half envelope.
It also does not settle387's cross-band input compatibility.

## How the finite search retained one input across all words

An UNREGISTERED new C++ laboratory uses306's rank revelation for
this finite random-word law. For a set I of initially positioned keys
already assigned smaller ranks, and next-rank position u outside I,
place lows0 on I, a marked key1 at u, and larger unknowns2 elsewhere.
Execute the actual macroband. The fee of the marked rank as LARGER
endpoint is the number of times it crosses a smaller low key. Its
trajectory/fee is independent of the relative ranks of unknowns.

Sum that fee over ALL H! words to obtain an integer edge reward
a(I,u). Then the exact Bellman recursion is

    V(I)=max_(u notin I) [a(I,u)+V(I union {u})], V(all)=0.

Every full rank path represents ONE ordinary initial permutation,
and sums the cost of that SAME input over all random words. Hence
V(empty)/H! equals max_INPUT E_WORD W. Summation over words occurs
before the common-path maximization. This does not exchange max and
expectation. The C++ implementation coalesces marked-position bitsets
to accumulate all u's rewards together, but it retains that exact
recursion and reconstructs a worst expected input.

This exact bounded search ran H=1,...,7 (N through14) and reported
maximum expectations1,5/2,4,45/8,29/4,143/16,4463/420. Up through6
these match198's sorted-half value; at7 the witness(1) strictly exceeds
it. There is no all-H growth theorem or generic algorithm upper from
this finite series. The complexity includes2^(2H) states and H! words,
not an efficient asymptotic input optimizer.

The separate verifier fully reconstructs the ternary-marked rank DP
through H=4 with a different implementation, and direct enumeration of
all input permutations through H=3. For H=5,6,7 it independently
executes every word on the reported witness; these are independent
lower witnesses, not independently exhaustive global-upper proofs.
The counterexample(2) itself only needs its ALLword direct verification.
No global H7-optimality claim is required to reject the extension.

## Consequence for the next all-input band budget

387 closes fixed-role applicability using actual long-span orders,
giving O(Nlog²N) WORD expectation. Removing its per-band log requires
a stronger ALL-input argument. The sorted-half reflection198 is a
useful exact subclass, but(1) shows internal-half disorder can add
expected traffic beyond that formula. A correct general bound must
account for this disorder/record feedback while preserving the actual
shared word and rank path. It cannot replace arbitrary halves by
sorted ones or maximize separate rank rewards independently.

Main worst-case matching and secondary uniform-input average TOTAL
NlogN remain open. Random WORD expectation on a designed input is
neither the user's average INPUT time nor a deterministic minimax word.
Full-support scan costs and386's exponential-risk boundary stay paid.

## Independent verification

The standalone verifier imports no C++ algorithm, old kernel or
frozen verifier. It uses ternary arrays for marked-rank rewards and
actual insertion for costs, complete word enumeration for the witness
and comparators, and exact Fraction arithmetic. It checks the histogram,
prefix checkpoints and the restricted sorted-half formula on its
legitimate inputs. Numerical observation is not promoted to an all-H
upper or a new random-input complexity theorem.

Completed independent audit:4 fully reconstructed ternary-rank Bellman
cases through H4 with1252 common rank-edge rewards, plus746 ALL input
permutations through H3. All5913 reported witness/word histories across
H1..7 are independently replayed. The H7 witness and its two comparators
have15120 complete actual histories and105840 insertion passes; totals,
histogram and strict1/840 excess are exact. Larger reported global DP
optima are not labelled independently exhaustive upper evidence; the
counterexample itself is independently established by the witness costs.
