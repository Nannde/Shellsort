# Terminal matching completion paid by the true static inversion maximum

This note proves a constant-factor payment for TERMINAL gap1 on an actual
prefix image. It goes beyond charging only genus, but does not close the
unrestricted whole-history problem. In particular the terminal statement
is not silently applied to arbitrary targetg>1 with cross-runner constraints.
The chain-extension argument is elementary poset reasoning; no historical
novelty claim is made. OLD weighted-hole and Pratt completion facts are
explicit inputs.

## TS1. One prefix-fixed ordinary input pays at least N sqrt(K)/4

Let S be the actual held-distance semigroup on N sites, including the
vacuous tail[N,infinity). Suppose1 notin S, let K=|[1,N)\S|, and define

    I_N(S)=max_{x in Fix(S)} Inv(x).

Every x in Fix(S) is itself an original-input preimage under the whole
prefix: all prefix passes fix it. Thus the maximum is over a genuinely
reachable class, although it is NOT the fee on every actual input.

Let m be the least positive member of S below N, or m=N if none exists.
Then2<=m<=N. The position poset has i<_(S)j iff i<j and j-i in S. Its
residue classes modulo m are chains C_0,...,C_(m-1). Let

    E=sum_(h notin S,1<=h<N)(N-h)

be its number of incomparable physical pairs. OLD section117.1 gives
E>=NK/2. One self-contained justification: positive members of S belowN
form arithmetic tails modulo m. Each nonempty tail's first plus last
element is at least N, so their average is at least N/2. All positive
integers belowN have average N/2; hence holes have average at most N/2.
When there are no positive members belowN the conclusion is equality.

For each chain C_r there exists a linear extension placing every y
incomparable to x in C_r before x. To see this, add relations y<x for
all such pairs. A directed cycle would have successive added edges
y_j->x_j and original paths x_j<=y_(j+1), with all x_j in C_r. Necessarily
x_j<x_(j+1): otherwise x_(j+1)<=x_j<=y_(j+1) contradicts their
incomparability. Strict increase around a cycle is impossible. The
augmented relation is acyclic, and any topological order supplies the
claimed extension.

Assign ranks0,...,N-1 in that extension to obtain a concrete ordinary
array x^(r) in Fix(S). For every incomparable pair i<j, the extension
for the chain containing i places j before i, so x^(r)_i>x^(r)_j.
Consequently

    sum_r Inv(x^(r))>=E,
    I_N(S)>=E/m>=NK/(2m).                           (TS1)

A second explicit prefix-fixed source reverses each consecutive block
of length m, with increasing disjoint rank intervals between blocks.
Every positive held distance is>=m, so it cannot invert across a block
boundary. Its full m-blocks alone give

    I_N(S)>=floor(N/m) binomial(m,2)
            >=N(m-1)/4>=Nm/8.                     (TS2)

Taking the larger of these TWO valid source lower bounds, not adding
their costs, and using max(a,b)>=sqrt(ab), proves

    I_N(S)>=N sqrt(K)/4.                            (TS3)

This is not claimed sharp. One actual source achieving the bound exists:
choose whichever of the m chain-extension arrays and block source has
largest inversion count. The construction is finite and explicit.

## TS2. A matching suffix whose scans are paid by that maximum

The quotient conductor is c=1+max([1,N)\S)<=2K. OLD section432's
completion executes missing2^a3^b<c in decreasing order, skipping held
requests. It sorts every input in Fix(S), every pass is universally
matching on that entry class, and it never assumes a free acquisition.
All original-prefix fees remain paid separately.

If P(t) counts smooth numbers below t, then its true scan bill b satisfies

    b<=N P(2K)<=16N sqrt(K)<=64 I_N(S).              (TS4)

For completeness put t=log2 K>=0. The elementary rectangular count gives
P(2K)<=(t+2)^2. Since ln2>=2/3, the ratio (t+2)^2/2^(t/2) is at most
(t+2)^2 exp(-t/3), whose maximum at t4 is36 exp(-4/3)<16.
Thus the constant in TS4 is uniform, including K1 and unequal finite
runner lengths inside the actual suffix.

Its actual matching comparisons and TOTAL satisfy

    max_(x in Fix(S)) C_suffix(x)<=96 I_N(S),
    max_(x in Fix(S)) TOTAL_suffix(x)<=192 I_N(S).   (TS5)

Additionally W_suffix(x)<=Inv(x) pointwise, since every success decreases
ordinary inversions and the suffix sorts. This last assertion is OLD MR.
TS4/5 pay scans using the true static maximum, not just a hole inventory.
There is no assertion that the suffix scan bill is bounded by Inv(x) on
each input; a sorted input has zero inversions and still incurs scans.

## TS3. Whole-word consequence with the prefix actually paid

Take ANY fixed sorting word w=P followed by its first gap1; subsequent
passes can be removed since all inputs are already sorted. Let S be P's
closure. If1 is already held, no suffix is needed. Otherwise replace the
last pass by TS2's fixed matching suffix Q, retaining P exactly. Write
M_C=max_x C_w(x) and M_T=max_x TOTAL_w(x).

For every x, C_P(x)<=M_C and TOTAL_P(x)<=M_T, by nonnegativity of the
remaining original pass cost. Also choose a prefix-fixed source attaining
I_N(S). Its P passes are genuinely executed (with zero moves and their
full scans/comparisons), and its final1 has W=I_N(S), C>=I_N(S).
Hence I_N(S)<=M_C and2I_N(S)<=M_T. Therefore TS5 proves

    max_x C_(P Q)(x)<=97 M_C,
    max_x TOTAL_(P Q)(x)<=97 M_T,
    W_(P Q)(x)<=W_w(x) for every x.                 (TS6)

This is a universal all-N, fixed-word terminal normal form with the old
prefix costs retained. The maximum used to bound P and the fixed-point
witness used to bound I need not be the same input: both are separately
bounded above by the SAME whole-word worst value, and only upper bounds
are added. No sum of incompatible input lower witnesses is used.
The prefix P can still contain nonmatching passes. TS6 does not transform
the entire word to a universally matching one.

## TS4. What this does not transfer

The bound concerns a terminal gap1 and the ENTIRE fixed-point class of
its prefix. For a particular expensive earlier history, its actual array
may have far fewer inversions than I_N(S). Different checkpoints' static
maxima cannot be summed as a same-original lower bound. Replacing a
terminal pass by TS2 has the whole-word domination TS6, but repeating a
static charge at many checkpoints may accumulate a growing factor.

For g>1, the original prefix may contain nonmultiples of g. They impose
constraints across g-runners. Independently constructing the chain-
extension or block witnesses on each runner need not yield a global
member of Fix(S). TS3 is not applied to that situation. A whole-word
extension requires precisely this compatibility or a different joint
history payment; neither is proved here.

Thus this result narrows the gap between capacity and actual static cost
for the terminal operation, while the unrestricted matching-asymptotic
goal, all-atom occupation and actual-history aggregation remain open.

## TS5. Reproducible checks

`verify_root_terminal_static_payment.py` enumerates367 proper finite
semigroups at N2..12 and constructs1785 chain extensions. It verifies
all13358 incomparable-pair reversal assignments, the block witnesses,
the exact squared form16I_witness²>=N²K, actual parent premises and the
scan bound. It executes10150 real macro passes on those original arrays,
checking final sorting and pointwise move nonincrease. All PASS.
An additional25 fixed prefixes, including repeats and nonmonotone orders,
are tested on ALL29550 corresponding original permutations through N7.
Both original and refined complete words are executed; exact finite maxima
check TS6 and each same-input history checks move nonincrease. This does
not replace the analytic worst-value argument with a finite extrapolation.
These checks support the implementation; TS1--5 are all-parameter proofs.

Dependencies reused: section117.1 and section432 in
scratch-chebyshev-prime-weighted-critical-refresh.md;
scratch-root-capacity-matching-refinement.md. Main goal ACTIVE/OPEN.
