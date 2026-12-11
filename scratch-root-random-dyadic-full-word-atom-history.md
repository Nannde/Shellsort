# Random full-support dyadic bands: paid atom histories and a risk boundary

2026-10-14. Root alone. Analytic actual same-input history result on
the CLOSED ATOM CLASS of187, not all permutations. Not Lean-verified.
Uses187's proved fragmentation, elementary finite random-order
conditioning and exponential-moment lower bounds. No novelty claim.

## One input-independent full word

For fixed N, partition gaps1,...,N-1 into dyadic bands
[m,min(2m-1,N-1)] for powers of two m. Execute bands in decreasing m,
uniformly permuting the gaps independently within each band. This
samples ONE full sorting word before the input. It is not an adaptive
choice of a gap from a current array. The word contains all gaps once
and ends at1. Every input pays deterministic comparison scans
N(N-1)/2; this is a main MOVEMENT investigation, not a secondary
average TOTAL NlogN candidate.

An initial input is an ordered direct sum of187 atoms A_h and sorted
singletons, with consecutive rank intervals in the same physical
block order. Write H=sum initial atom halfsizes, so2H<=N. These inputs
are fixed before the word is sampled. After every complete pass the
same class is retained by187. No independent stage sources are used.

## The actual active chain inside one band

Fix band[m,2m-1] and condition on its actual entry array and preceding
bands. Every entry atom has halfsize h<=2m-1: a completed larger gap
2m (when present) leaves all atom halfsizes<2m; if it is absent, the
initial physical size already implies that bound. Atoms with h<m
are inert throughout this band.

For an active atom m<=h<2m and a gap m<=g<=h,187 has a=1 and
eta=h-g. The cost is exactly g, and the remaining atoms have halfsizes

    eta, eta, v=g-eta-1=2g-h-1,

with zero-size atoms omitted and singleton endpoints retained. Since
eta<m, ONLY the v child can remain active in this band. Also v<g and
v<h. Thus each entry atom has ONE actual active descendant chain,
not a branching sum of independent maxima.

The first relevant gap among[m,h] in a uniform remaining band order
is uniform over that interval. Gaps>h are genuinely inert for the
atom; removing them does not change its input. After a success at g,
all gaps<=v remain unprocessed: a previously processed gap at mostv
would have been active earlier and made the current size smaller
than that gap. Conditional on the already exposed prefix, the suffix
order is still uniform. This validates event-time conditioning on
ACTUAL relevant gaps; it does not assume a uniform future partner
value in a general sorting array.

Let T_m(h) be expected remaining band moves of this atom, and set it
to0 for h<m. The exact finite recurrence is

    T_m(h)=1/(h-m+1) sum_(g=m)^h [g+T_m(2g-h-1)].       (1)

If h=m+a, the active child condition is2(g-m)>=a+1. Among a+1
choices, at most half satisfy it. Each such child has size<h.
Induction therefore gives

    T_m(h)<=h+ (1/2)*2h=2h.                            (2)

This is a bound on the real paid moves in the entire band, including
all active descendants. Correlation between different entry atoms'
gap orders is harmless: each has the same marginal recurrence, and
linear expectation suffices. No independence of atom move costs is
claimed. The sum of halfsizes can only decrease under fragmentation.

## Whole-word fixed-input expectation on the closed class

There are at most ceil(log2(H+1)) bands that can act on an input of
initial maximum atom halfsize<=H. At each band, condition on its
actual entry state; the fresh within-band permutation is independent
of preceding bands. Sum(2) over its active entry atoms; their halfmass
is at most H. Thus the SAME original input satisfies

    E_word W_Q(x)<=2H ceil(log2(H+1))=O(N log N).        (3)

This is a whole standard insertion history, not a static inversion
certificate and not a cost upper on arbitrary permutations.187's
entropy lower already gives Omega(NlogN) on a single large atom for
EVERY legal fixed word. Hence this random full-support family has
matching expected order on that particular hard class. It may have
much worse inputs outside the class, and(3) does not imply a single
deterministic word simultaneously has this upper on all inputs.

## A concrete exponential-risk obstruction to naive derandomization

There is a direct deterministic alternative ON THIS SAME closed class:
in every descending dyadic band execute its MINIMUM m first, followed
by all remaining gaps in any fixed order. An entry atom m<=h<2m then
splits at g=m into two atoms of size h-m<m and one of size2m-h-1<m.
Consequently all other gaps in this band are genuinely inert. The
first pass pays m per active entry atom, at most the total entry
halfmass H. Thus ONE input-independent full-support word simultaneously
satisfies W_Q(x)<=H ceil(log2(H+1)) for EVERY input in this closed
class. This is consistent with187's earlier halving schedule; here
we retain the FULL support by filling inert gaps within each band.
It does not cover arbitrary arrays, on which those gaps can be active.
The random expectation below therefore is not needed to derandomize
this restricted class; its risk boundary concerns attempts to promote
the random law to a GENERAL all-input result.

The random law assigns positive probability to the full descending
word, namely P_desc=1/product_bands |band|!. On the SAME fixed atom
A_H at N=2H,385/187 give W_desc=H(H+1)/2. For any lambda>0,

    log E_word exp(lambda W_Q(A_H))
       >=lambda H(H+1)/2 -sum_bands log(|band|!)
       >=lambda H(H+1)/2 -log((N-1)!) .                (4)

Since log((N-1)!)<=N log N, for any fixed positive lambda the
log-moment has a quadratic lower along growing N, despite(3)'s
NlogN mean. Therefore a common-word risk potential using THIS full
unconditioned law cannot have an O(NlogN) total budget at fixed
lambda while bounding that same initial log-moment; the actual
moment itself contradicts such a claimed bound.

This is not impossibility of good fixed band orders, of all random
word distributions, or of a changed risk parameter. Excluding or
conditioning away costly orders changes the law and needs a new
proof. Taking lambda very small changes the log(N!)/lambda term in
the existing common-word union bound; that term must still be paid.
No exchange of max_input and E_word, no average-input conclusion,
and no all-input NlogN theorem is inferred from(3).

## Next substantive task

The deterministic closed-class bound cannot be promoted to arbitrary
inputs just by choosing the band minimum first. For N=2H with H a
power of two, the minimum-first then ASCENDING remainder order has
top band H,H+1,...,2H-1. On the actual input

    x=(2H-1,2H-3,...,1 | 2H-2,2H-4,...,0),

the top band's gap H+j pays exactly H-j moves, as in193/195's
ascending macroband source. Its paid prefix is H(H+1)/2, and no later
smaller pass can refund those moves. This is an application of the
previous ascending-band counterexample, not a new source theorem.
It rejects that complete deterministic ordering on general inputs,
not every minimum-first ordering or the uniform random band law.
The initial halves are internally descending, outside187's closed
atom/direct-sum class. The precise entry condition is essential.

385 proves static support-only initial-held-large inversion certificates
are too weak for a universal move optimum: full support bounds them
byN, even though actual descending cost is quadratic. Here random
band orders control one closed history class, so order is a genuine
escape for that class. Next need a paid actual-history analysis beyond
closed atoms, or an adversary shared with each chosen order.194's
fixed-role harmonic lemma may help matching bands but cannot be
applied to longer insertion chains without controlling role changes.
The new risk boundary tells why simply union-bounding the mean under
uniform band orders is insufficient.

Secondary uniform-input average TOTAL O(NlogN) remains open; full
support has quadratic scans and cannot answer it. Random WORD
expectations in(3) are explicitly different from average INPUT cost.

## Independent verification scope

The verifier compares the exact recurrence against literal insertion
for every band permutation at bounded sizes, then checks arbitrary
ordered direct-sum atom histories and full words. It preserves the
same initial input throughout. Descending event probabilities and
moment contributions are checked with integer counts/exact fractions;
unbounded conclusions follow from(1)-(4), not numerical extrapolation.

Completed independent audit:40319 ALL bounded band-permutation atom
histories,276327 complete band passes and28 exact recurrence checks.
There are118 ALL small full-word atom histories,829 whole-word passes,
511 further rational recurrence bounds and128 descending-risk-event
checks. Sixty-four sampled direct-sum histories pay13555 moves and
620806 comparisons over7508 passes;64 deterministic minimum-first
histories separately check their proved bound. Samples are not used
as expectation proofs; the recurrence supplies that guarantee.
Eight literal ascending-top-band general-input counterexamples also
check11050 paid prefix shifts, confirming the restricted-class boundary.
