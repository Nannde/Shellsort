# Recursive divisor acquisition has an exact paid scan barrier in the explicit closure class

2026-10-16. Root alone, continuing456 from conditional entrance budgets
to an actual completed schedule with the acquisition prefix included.
New not Lean-verified. Recursion, geometric sums, finite Bellman
minimization and the classic gap-order preservation/additive closure
principles are not claimed as new. This is an EXACT architecture-class
audit, not a universal lower over all Shellsort schedules or a new
Pratt-order algorithm record. Its DENSE terminal cleanup is explicit
and essential to the scope.

## An actual recursive schedule, including every acquisition pass

First letN=2^K. Choose ANY ordered composition

    K=k_1+...+k_l, k_i>=1,

which may change arbitrarily withN. At stagei the physical stride is
D_i=2^(k_1+...+k_(i-1)), the local chain length isn_i=N/D_i, and the
chosen radix isq_i=2^k_i. The recursive prefix is constructed on the
q_i local residue chains by taking the remainder composition's word
and multiplying every gap byq_i. All those local sorts are executed
simultaneously by the same scaled full-array passes. Their costs are
part of this ONE original word, not a separate free q-sort oracle.

After this prefix, the local input is genuinelyq_i-sorted. Let
R_i=log2(n_i/q_i). Clean its dyadic bands in descending order:

    H=2^(log2n_i-1),...,q_i;
    for each H execute H+1,...,H+q_i-1 once;
    finally execute every local gap1,...,q_i-1 once.

Any order within one representative batch and within the terminal
dense batch is allowed; for the executable representative we use
descending order. Multiply all these local gaps byD_i in the original
array. The terminal dense batch contains1, so once it has occurred
the local chain is sorted and stays sorted under later gap sorts.

419/420's universal representative theorem supplies the band induction:
q_i dividesH, gapH is already held, and H+r together withq_i orders
every larger gap of that residue. The previously completed larger
bands stay held. This is a genuine standard insertion schedule on
ordinary input arrays, not an image-distribution reset.

No duplicate physical gap is hidden in the count. Stagei's cleanup
gaps have local values NOT divisible byq_i, while every deeper-prefix
gap is divisible byD_i q_i physically. Stages occupy disjoint ranges
of 2-adic valuations. Within a stage the q_i-wide windows are disjoint,
and its terminal gaps are belowq_i. Every physical gap is legal and
appears once. Deleting repetitions would therefore not reduce the
scan cost. The final original array is fully sorted.

## Exact mandatory scans of every selected radix stage

At one stage writek=k_i,q=2^k,R=R_i,n=q2^R,D=N/n.
There areR representative batches, each ofq-1 gaps, and one terminal
dense batch ofq-1 gaps. Thus

    t_stage=(q-1)(R+1),
    sum(local gaps)=(q-1)(n-q)+(R+1)q(q-1)/2.           (1)

Every real insertion pass of physical gapDg makes at leastN-Dg
comparisons on EVERY input. The stage's exact mandatory-scan component,
including its recursive acquisition when all stages are added, is

    Scan_stage/N=(2^k-1)[R+(1-R)/2^(R+1)].              (2)

This counts scans on the original full array. It is not localn scans
forgotten at a residue boundary, and not a count after replacing the
prefix by its cheaper final transformation.

For the whole composition, sum(1)/(2) over ALL stages. Sorting all
q_i chains uses the same physical passes, but each pass's N-Dg scans
are paid once. The formula already handles their full total.

## Exact optimum across ALL radix compositions in this class

Define

    f(K)=K(K-1)/2+K/2^K, f(0)=0.

Letc(k,R) be the right-hand side of(2). For everyk>=1,R>=0,

    c(k,R)+f(R)>=f(R+k),                              (3)

with equality IFFk=1, or k=2 andR=0.

For k=1, substitution gives equality. ForR>=1 andk>=2,

    c(k,R)>=(2^k-1)(3R+1)/4,
    f(R+k)-f(R)<=kR+k(k-1)/2.

The first follows from2^(R+1)>=4. The second follows because
t/2^t is nonincreasing for integert>=1. The elementary inequalities
2^k-1>=k(k+1)/2 and3(2^k-1)/4>=k show that the former bound is at
least the latter forR>=1; the actual comparison is strict, including
the boundaryk2/R1. AtR=0, the comparison is

    (2^k-1)/2 >= k(k-1)/2+k/2^k.

It is equality fork1,2, direct strict fork3, and strict fork>=4
by the elementary exponential/quadratic inequality and induction.
This proves(3) and all its equality cases without finite extrapolation.

Apply(3) successively along the SAME composition. Intermediatef(R)
terms telescope. The exact class minimum is therefore

    min_layout Scan(N)
       =N f(K)=N K(K-1)/2+K.                           (4)

It is attained by all radix2 stages, and by all radix2 stages except
one final radix4 stage. ForK>=2 these are the ONLY optimal exponent
compositions; forK1 the sole layout is(1). This does not say the two
resulting gap orders have the same moves on every input.

Similarly the exact minimum pass count is

    min_layout t=K(K+1)/2.                            (5)

For completeness, one-step induction uses
(2^k-1)(R+1)+R(R+1)/2 >=(R+k)(R+k+1)/2;
the difference is(2^k-1-k)R+(2^k-1)-k(k+1)/2>=0.
The exact scan result(4) is stronger than estimating all scans by a
uniform fraction ofN, and its proof keeps the large physical gaps.

## The binary layout has a genuine all-input O(Nlog²N) upper

For all radix2 stages, the number of passes ist=K(K+1)/2. During
one actual stage, the deeper prefix has REALLY sorted the two residue
chains. Before a local cleanup gapH+1, all local gaps>=2H have
actually been established by the preceding larger cleanup bands.
387's long-span argument applies inside EACH actual stride-D chain:
the full gapped insertion pass makes a matching of successes, at
most half that chain's sites. Summing the real residue chains gives
at mostN/2 shifts for EACH physical pass.

The last local gap1 also has this property: the local input holds2
and all larger gap orders, so only adjacent, disjoint inversions remain.
The deepest length2 acquisition has the same elementary bound.
No rank-maximizing inputs are independently concatenated; this is
a deterministic upper on EVERY actual input at every pass.

Thus the explicit binary member satisfies

    W <=N K(K+1)/4,
    C <=N K(K-1)/2+K+N K(K+1)/4,                       (6)

by the actual per-pass comparison transfer. On the other hand C is
at least(4) for EVERY input, even an already sorted input. Its worst
comparisons and uniform-original-INPUT expected total comparisons
are thereforeTheta(Nlog²N). The moves upper in(6) is not claimed
matching. This recovers a familiar classical scale in a fully paid
explicit construction; it is not an improvement over Pratt.

This audit shows why456's fixed-q linear conditional band budget cannot
be converted to a globalNlogN result merely by recursively acquiring
that divisor using the SAME closure architecture. The recursive
acquisition contributes real passes, and the summed scan lower is
independent of how cheaply their successful shifts are estimated.

## Arbitrary original lengths: true padding, no padded scan charge

For ANYN>=2 letM=2^ceil(log2N), choose a composition oflog2M,
build itsM-word, and remove all gaps>=N. This is a legitimate
input-independent actualN schedule. Pad an ordinary input with the
larger increasing ranksN,...,M-1 for analysis. Those keys never
move, all added comparisons are ordered, and the fullM word sorts.
The originalN word therefore sorts and has EXACTLY the original
positions' move history. Its mandatory scans are

    Scan_N=sum_(g in M-word)(N-g)_+;                   (7)

the analysis does not chargeM-g to the original array.

An exact restriction identity preserves the class lower. Restricting
theM-word to gaps<M/2 gives the class word onM/2 whose LAST radix
exponent has been decreased by1 (delete it if it becomes0). Proof
is by its actual recursive word construction: the top representative
window disappears and the deeper scaled word restricts in the same
way; in the single-radix case the terminal dense word simply truncates.
The within-batch orders inherit their allowed relative orders.

LetL=2^floor(log2N),k=log2L. The original word contains a complete
class word at lengthL (itself ifN is a power of2, otherwise the exact
half restriction). For each of its gaps, N-g>=L-g. Consequently

    Scan_N>=L k(k-1)/2+k=Omega(Nlog²N),                (8)

uniformly over EVERY selected radix layout in this least-power padding
class. Layouts may change withN; the lower remains on EVERY input.
The binary choice also hasO(Nlog²N) actual moves/comparisons because
M<2N, every real pass has at mostM/2 moves by(6)'s padded execution,
and the original scans use(7). This gives an allN matched comparison
scale for the specified class, not the unrestricted minimax problem.

Since(8) is input-independent, this class also cannot answer the
secondary original-uniform-INPUT expected TOTALO(NlogN) question.
That conclusion needs no change between random WORD and random
INPUT; neither distribution can erase mandatory scans.

## Scope: where an improved architecture can still escape

The class deliberately requires complete universal dyadic band closure,
power-of2 recursive radices, and DENSE terminal local gaps1,...,q-1.
The scan formula does not prove those three requirements mandatory
for all Shellsort schedules. In particular final order1 alone sorts;
the dense terminal batch is an architecture choice. Replacing it by
a separately optimized whole retained-image suffix is outside this
theorem and reopens432/441's faithful original-problem difficulty.
Interleaving acquisitions, sharing stronger semigroup constraints,
allowing partially unordered band exits, other radices and a direct
global occupation proof also remain possible.

The first q-order in each recursive stage really is obtained, not free,
and before its cleanup the prefix operation equals a full q-sort on
the actual residue chains. All later preserved orders and extra
fees remain. The result excludes only the proposed direct recursion
of the current universal-closure interface as an improved asymptotic
answer. It does not exclude nontraditional/nonrecursive schedules
or establish an all-schedules superlog move lower.

## Reproducible implementation and independent verification

`scratch_root_recursive_divisor_closure_scan.py` is pure/no writes.
It provides exact stage/whole scan arithmetic, explicit legal sorting
words, binary all-input bounds, one-step Bellman replacement gaps,
and the true originalN truncated word/cost. Pass/integer-bit limits
return UNKNOWN without a word or cost. Scope labels identify the
dense terminal class, and no generic optimum is returned.

The independent verifier constructs full words by a different literal
recursive list implementation and sums their ORIGINAL physical scans.
It executes ordinary insertion on all small inputs for every layout,
checks every actual acquired divisor and universal band checkpoint,
and separately minimizes exact stage scan sums by finite Bellman.
It verifies both the half restriction and real high-key padding.
All-size optimality follows from(3), not the finite minimum table.

Final checks:127 ALL small radix compositions/actual words/scan sums
and127 exact half restrictions;161930 ordinary complete sorting
histories/1070066 actual insertion passes;324814 truly paid recursive
acquisition stages/247024 actual band-closure checkpoints;242364
binary per-pass matching bounds;7 exhaustive composition minima and
all equality layouts;210 exact one-radix replacement checks/20
independent finite Bellman optima/4160 larger rational gaps;5 hugeN
exact arithmetic calibrations;1429 arbitraryN/radix layouts with
27777 actual originalN sorting/padding histories and6066 binary
allN cost checks;4 UNKNOWN-without-answer/4 invalid layouts. All passed.
No earlier frozen verifier/audit was modified or run mutating. New
not Lean-verified.

The final unrestricted matching goal and secondary general INPUT
expected TOTAL question remain OPEN/ACTIVE. Audited Poonen comparison
lower, Pratt upper and the separate move-only optimum are unchanged.
The next useful step must reduce the actual acquisition/cleanup
architecture's summed scans or bypass its universal closure obligation;
refining successful-shift estimates for the same compulsory word
cannot change the proven scan obstruction.
