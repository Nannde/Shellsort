# Sparse support defeats every product gate but still has huge actual moves

2026-10-14. Root working alone. New analytic boundary of the370/373
sufficient box-product test, not Lean-verified. Explicit structured
sources, actual movement payment, all integer thresholds. No final
universal optimality or novelty claim.

## A support at the support-count scale

Take integers R>=16 and even J>=4, and set

    N=R^J, A=R^2,
    S={1} union union_(k=1)^(J-2) {R^k+1,...,R^k+2k}.     (1)

All clusters are disjoint. Since 2k<=R^k, their largest gap is at most
2R^(J-2)<=N/2. Every gap is legal. The number of distinct gaps and
the deterministic scan cost of a word executing each gap exactly once
are

    |S|=1+(J-2)(J-1),
    N|S|/2 <= B=sum_(g in S)(N-g) <= N|S|.               (2)

Any fixed ordering ending at1 sorts; permutations and repetitions are
also legal, with their full real fees. No movement upper is asserted.

## ALL thresholds fail the independent-coordinate certificate

At any integer16<=d<=N/A, let j>=1 be the smallest positive integer
with R^j>=d. Then j<=J-2. For j>=2, d>R^(j-1)>=2j; for j=1, d>=16>2.
Thus the cluster's2j consecutive integers R^j+1,...,R^j+2j contains
at most ONE multiple of d, and at least2j-1 effective gaps.

Every such gap g>d. Its allowance c_g=floor((g-1)/d) satisfies

    1<=c_g<=R,

because R^j<=Rd and2j-1<d. Since R<R^2/2, all are active at amplitude
A=R^2 and their bin factors satisfy ceil(A/c_g)>=R. The product over
ALL effective active gaps consequently obeys

    L_*(d)>=R^(2j-1)>=R^j>=d>d/16.                    (3)

This proves failure of the section373 sufficient witness condition at
EVERY allowable integer d, including threshold16, powers of R and
the upper endpoint N/A. Exact-phase multiples of d have already been
removed; redundant coordinates do not drive this conclusion.

In particular this support passes373's NECESSARY inventory for the
proposed budget U=R^2/32768 when R>=256, so ceil(32768U)=A. It is a
fully explicit all-threshold example, stronger than synthetic supports
checked only at selected geometric thresholds in373. It still proves
no low-cost sorting word and no move upper.

## Correlated phases admit a much larger explicit source

Let j=J/2, d=R^j=sqrt(N), M=d-1, and

    T=floor(d/(2j)).                                    (4)

Then d>=256, T>=32, dT<=N. Use the ordinary periodic triangle with
ONE character t=1:

    F_r=floor(T min(r,d-r)/d),
    v_r=dF_r-sum_s F_s,
    X_i=i+v_(i mod d), 0<=i<N.                          (5)

The raw keys are all distinct (their numeric residue map is a common
shift), so compress ranks once to create an ordinary finite input x.
The entire larger support E={g in S:g>=d} consists exactly of clusters
k>=j. For g=R^k+r with1<=r<=2k and j<=k<=J-2, we have2k<d and

    g mod d=r, c_g=R^(k-j),
    ceil(T ||g/d||) <=ceil(T r/d)
                   <=ceil(k/j)<=R^(k-j).               (6)

The last inequality is trivial at k=j. With n=k-j>=1, ceil(k/j)
<=n+1<=2^n<=R^n. The triangle's integer drop is at most the first
ceiling in(6), hence X_(i+g)-X_i>=g-dc_g>=1. ALL gaps in E are sorted
initially. All higher cluster centers have EXACT zero phase; their
nearby offsets share this same small phase. These are correlated
constraints, not independent torus coordinates.

The direct finite high/low residue pair count in370 applies to this
literal triangle: it only requires orbit length>=16, T>=32 and dT<=N,
not the box-product hypothesis that was used to FIND a character.
Here the character is explicitly supplied, so

    Inv(x)>=NdT/8192.                                   (7)

Classical preservation of initially held orders keeps EVERY E gap
sorted throughout ANY actual ordering of S, even after active small
passes. Every successful shift has gap<=d-1. Thus the same real
whole-word source has

    W_Q(x)>=NdT/[8192(2d-3)]>NT/16384
           >=N^(3/2)/(32768J).                         (8)

The last inequality uses T>=d/(4j) and J=2j. Every comparison/early
pass fee remains real. Repetition and adding arbitrary gaps<=d-1
cannot repair the move lower. New gaps>=d may invalidate the common
source; arbitrary independent later large gaps cannot be omitted.

The fact that certificate(3) fails at amplitude R^2 for every threshold
does not imply that it also fails at all other amplitudes. More
importantly, even when the product criterion fails at a chosen larger
amplitude, an exact character may still exist. Our source uses(4),
and is proved by(6), not by a claim about product sufficiency there.

## Infinite subsequence at the Poonen scan scale

For K=2^s, s>=3, choose R=2^K, J=R^2/K (even), so

    N=2^(R^2), A=R^2=log2 N,
    J=Theta(log N/log log N).

Then this support's once-per-gap deterministic scanning has order
Theta(N(log N/log log N)^2), and it passes the all-threshold product
necessary conditions for a proposed worst-move O(N log N) budget.
Nevertheless EVERY fixed ordering/repetition of this same support has

    worst moves Omega(N^(3/2) log log N/log N).          (9)

This excludes a full architecture, not every gap word. It is an
explicit strong failure of interpreting the product/scan conditions
as sufficient, even at the correct support-count order. Raw gap
quantity can hide arithmetic redundancy; a constructive optimum
requires useful independent connectors AND a paid actual trajectory
budget. For the secondary average-time direction, this support already
has super-NlogN deterministic scans, so it cannot be an average-time
candidate. Its special source does not prove an average move lower.

## Correlated-cluster certificate for broader supports

The exact source above has an order-free extension, useful for testing
rich arbitrary supports. Fix d>=16, T>=32, dT<=N. If every g in the
ENTIRE support with g>=d satisfies

    ceil(T min(g mod d,d-g mod d)/d)<=floor((g-1)/d),     (10)

the t=1 finite triangle is initially sorted at ALL those gaps and the
whole word satisfies the first bound in(8). This includes unions of
windows about multiples of d, provided each window width is paid by
its actual allowance. The interval condition is conservative relative
to exact floored-triangle drops, but no independent-coordinate product
is charged. Classical preservation and370's finite pair count give
the proof. No disconnected per-scale adversaries are added.

This explicit-character case is an application of370's source proof
and332's exact cone, not a claim to have discovered a new preservation
theorem. It directs the next search toward phase diversity, or a
common-input lower for supports with genuinely diverse phases.

## Compress the pigeonhole coordinates to weighted generators

There is also a general guaranteed-existence version, which no longer
requires guessing an exact character. Choose d>=16, T>=32, dT<=N and
M=d-1; impose ALL larger support E={g in S:g>=d}. Let
H={g in E:1<=c_g=floor((g-1)/d)<floor(T/2)}. Exact-zero multiples of
d can be omitted. Suppose there are integer generators h_1,...,h_s,
integer coefficients a_(g,l), and positive integers B_l such that

    g = sum_l a_(g,l) h_l mod d for every retained g in H,
    T sum_l |a_(g,l)|/B_l <= c_g for every such g,
    16 product_l B_l <= d.                             (11)

Write L=product_l B_l and use L+1 points z=0,...,L on the s-coordinate torus
z h_l/d, with B_l equal bins in coordinate l. A repeated box supplies
ONE positive difference1<=u<=product B_l and
||u h_l/d||<1/B_l in EVERY coordinate. The triangle inequality on
R/Z and the exact integer representation give

    T ||ug/d|| <= T sum_l |a_(g,l)| ||u h_l/d|| < c_g.

For retained nonzero residues at least one coefficient is nonzero;
this makes the last inequality strict even if the budget is an
equality. Gaps with zero residue are automatic; g=d has zero allowance
and is exactly annihilated. Height-free gaps have no extra constraint.
The orbit length d/gcd(u,d)>=d/u>=16, so370's literal finite triangle
with character t=u has Inv>=NdT/8192. Preservation then gives the
same whole-word bound NdT/[8192(2d-3)] for ANY fixed ordering.

The proof is finite and uses just ONE source. The earlier per-gap box
criterion is the special case with one generator per retained gap,
unit coordinate coefficients and B_l=ceil(T/c_g). Passing to a smaller
generating system is useful only when its coefficient budgets in(11)
are actually paid; arbitrary algebraic generation with enormous
coefficients does not give free phase control.

For the clustered support at d=R^j, take a single generator h=1,
coefficients r<=2k for g=R^k+r. Since r/c_g<=2j for all k>=j, choose
T'=floor(d/(32j)) and B=2j T'. Then the budgets hold and16B<=d.
Whenever T'>=32, (11) guarantees a source with move lower>NT'/16384,
despite the rich independent-coordinate product. The earlier explicit
character(5) allows the larger T=floor(d/(2j)), so it remains the
stronger stated source. This compressed guarantee is a reusable
arithmetic necessary test for prospective low-move supports.

Specifically, if W*<=NU and T=ceil(32768U), then EVERY admissible
weighted-generator description at any d with dT<=N must violate at
least one condition of(11). Otherwise its source forces W/N>2U.
This adds a condition on true phase diversity to373's raw inventory.
It still does not exclude supports with no cheap generating description,
and does not turn sufficient source failure into an algorithm upper.

## Independent verification scope

The standalone verifier independently checks exact floor windows,
ALL integer thresholds on bounded literal supports, large-parameter
endpoint arithmetic without building enormous inputs, explicit phase
admission, rank compression, inversion counting and real complete
histories with early active small passes/nonmonotone order/repetitions.
The infinite-subsequence construction is checked with exact exponents;
no giant array or actual all-N upper is claimed. No frozen verifier,
constructor or laboratory is imported.

Completed independent audit: 220153 ALL-integer-threshold checks on
seven literal supports, 378 source-parameter cases, 24192 explicit
phase checks and10 exact infinite-subsequence exponent checks. Three
true finite histories paid164276232 moves and167404498 comparisons
over27 passes, with15 permanently inert large passes and108 held-order
checks. One history materializes the full theorem length R^J; the other
two use N=dT with the same large-gap constraints and are explicitly
supplemental finite source tests. Six additional two-generator finite
sources check48 coefficient budgets and60 full-period gap admissions;
they are not claimed as additional completed sorting histories.
