# A paid finite boundary transfer for the full rough-core matching history

2026-10-28. Analytic all-size transfer for the actual mixed priority word.
RF1--6 originally closed the finite-boundary obligation conditionally.
RF7 below now applies CT30--33 directly to the centered canonical source
and proves the ordinary all-N move order for this specific priority word.
The unrestricted Shellsort optimum remains unresolved.

## RF1. Exact objects and the finite original

Let X(i)=i+v(i) be an integer bijection of Z, with v periodic of period R,
zero average and |v(i)|<=D for all i. Consider the complete priority word
whose gaps are r*2^a3^b<N, r in{1,5,11}, in decreasing r*(2^a3^b)^2
priority with decreasing-gap ties. This is the existing PC construction.
Every2g and3g parent is earlier if below N and otherwise vacuous.

Set U=2D+1, and define the EFFECTIVE request word to be the same priority
ordering restricted to gaps g<U. Let

    T=sum_(effective requests) g.

For any N>=U, restrict the ORIGINAL raw keys X(0),...,X(N-1) and rank
them once. This gives a distinct ordinary permutation. Throughout the
finite execution, attach each rank to its original raw key. Insertion
comparisons of ranks and raw keys coincide. Equality with the affine
process below means equality of these actual transported raw labels;
it does not assert that compressed numeric ranks equal raw values.

## RF2. All omitted large passes are real identities; retained ones are local

Initially every gap g>=U is ordered, since
X(i+g)-X(i)>=g-2D>0. Complete passes preserve each such order, so all
these large requests are inert throughout the FINITE history. Their
comparisons and scans still occur and are retained in the recorded costs.

On the affine line the same large gaps are inert. Each smaller pass has
its2g and3g orders held, either from actual earlier requests or because
those distances were initially ordered. Every runner separation k>=2
is a positive combination of2 and3, so all possible inversions are
adjacent runner pairs and they are disjoint. Thus a complete g-pass is
exactly the simultaneous swap of its inverted distance-g pairs, in BOTH
the finite and affine histories.

The affine displacement bound D is preserved: for an inverted pair
at i<i+g with raw keys a>b, the key moved to i is at most a<=i+D and
at least i+g-D>=i-D; the key moved to i+g is at least b>=i+g-D and
at most i+D<=i+g+D. Unmoved positions retain the bound. This proves
large-gap inertness throughout the periodic history without assuming it.

## RF3. Every complete checkpoint has an explicit protected interval

Let T_j be the sum of the first j effective gaps, T_0=0. Initially the
finite raw labels equal X(i) on every physical position. After the first
j effective passes they equal the corresponding affine state at every

    T_j <= i < N-T_j.                                (RF1)

Proof by induction: a matching g-pass determines an output position
using only that position and its two distance-g neighbors. If the old
agreement interval loses g sites at each end, all those neighbors are
still in the old interval. The same comparisons and same matching swaps
therefore occur at the retained positions. Inert large passes do not
alter the agreement interval. This uses actual matching at the finite
boundaries, not an unproved locality claim for a general insertion pass.

Let e_j be the number of inverted left endpoints in ONE period of the
affine state at effective pass j. Every such inversion whose endpoints
are in the old agreement interval also occurs in the finite entry.
The fixed integer interval [T,N-T) is a sufficient set of left endpoints
for every effective pass: it lies inside the old interval and adding
the current gap keeps its endpoint there, because T_j<=T.

Every run of R consecutive left endpoints contains exactly e_j of the
periodic inversions. Consequently the finite pass has at least
floor((N-2T)/R)*e_j moves, and summing on this ONE original proves

    W_finite >= floor((N-2T)/R) E,
    E=sum_j e_j.                                    (RF2)

In particular if N>=4T+2R,

    W_finite >= (N/(2R)) E.                          (RF3)

This is a whole-history finite inequality, not an equality of boundary
fees. It needs no assumption about how different passes' maxima combine:
the affine trajectory and the finite original are fixed throughout.
Comparisons and TOTAL are at least this same moves bill. The word sorts
the finite original because its last gap is1.

## RF4. The required physical size is only logarithmically larger than the source span

For a fixed core r and power2^a, the sum of all gaps r2^a3^b<U is less
than3U/2 by a geometric series. There are at most bitlength(U) possible
values of a, and three cores. Hence

    T <= (9/2) U bitlength(U).                       (RF4)

For the rectangular Pratt-frontier source with m binary levels and k
ternary columns, R=2^m and each composed row displacement is bounded by
3^b(R-1). Thus directly, independent of the mixed trajectory,

    D <= (R-1)(3^k-1)/2,
    U <= R3^k.                                      (RF5)

Combining RF4/5 gives an explicit sufficient size for transferring any
mixed periodic fee E_(m,k). No closed-form mixed frontier is assumed.

For an ALL-N consequence take m=k as the largest nonnegative integer
such that6^(2m)<=N, equivalently floor(log_6(sqrt N)). Then R3^k<=sqrt N
and R<=sqrt N. For N>=2^32,

    4T+2R <= sqrt N[18(log2(sqrt N)+1)+2] <= N.       (RF6)

The last inequality follows on each dyadic interval2^t<=sqrt N<2^(t+1)
from18(t+2)+2<=2^t for t>=16, verified at16 and preserved by induction.
Thus the previous source fits every sufficiently large N, not just
special product lengths, with the transfer fraction1/2 uniform in m.

## RF5. Historical conditional implication (resolved for this candidate in RF7)

If one proves an absolute epsilon>0 such that the actual mixed PRIORITY
trajectory of the square periodic source satisfies

    E_(m,m) >= epsilon * 2^m * m²                    (RF7)

for all sufficiently large m, then RF3/6 give ONE ordinary original at
EVERY sufficiently large N with mixed-word movesOmega(Nlog²N). The old
PC upper would then give a matching move order for this particular
{1,5,11} candidate. Its C/TOTAL order is already known from scans.

At the time of RF1--6, the periodic condition in equation RF7 was unproved;
the diagnostic ratios in RC alone did not establish it. CT30--33 and
section RF7 below now close the candidate lower using a direct canonical
source, without requiring this rectangular-source route.
The new theorem RF1--6 closes only the legitimate finite transfer,
including source ranking, all rough helpers, real boundary effects,
vacuous/large requests and arbitrary input lengths. It does not prove
an unrestricted Shellsort lower or a better upper.

The local-agreement method is elementary and related boundary arguments
already occur in the workspace. The contribution here is its complete
application to this mixed chronological word with an explicit summed-gap
radius and all-N source sizing; no external novelty claim is made.

## RF6. Independent execution audit

The verifier creates12 ordinary originals at lengths4T+2R and4T+2R+1,
executes1734 complete passes, and separately updates the affine matching
state. It checks13,362,985 central raw-label equalities,522 finite fee
lower inequalities and1212 actual inert large passes. All finite arrays
finish sorted. Every W,C and scan is counted by ordinary insertion;
the comparison is against exact periodic integers, not sampled trends.

The largest actual case has N98541,R16,D564,T24627,E128 and moves784960,
comparisons20782659,scans19998102. All checks pass. The proof of RF1--6
is analytic; the audit calibrates its implementations and interval
endpoints. No frozen old proof or audit was overwritten. The main goal
remains active and unresolved.

## RF7. Direct canonical source proves the ordinary all-N candidate lower

The periodic premise is now supplied by CT30--33 in
scratch-root-oct28-rough-cutoff-transducer.md. There is no need to route
this finite transfer through a square rectangular source or a bulk-child
approximation. Use the SAME canonical source directly, centered by a
constant key translation. Put

    Q=3^j, R=2^floor(log_2(2Q)),
    X(i)=i+(Q-1)/2*(R-1-2[(Q^(-1)i) mod R]).

Subtracting (Q-1)/2 from CT22 changes no comparison or transported-key
ordering. X is an integer bijection: modulo R its key map has invertible
slope Q^(-1), plus a constant, and X(i+R)=X(i)+R. Its mean displacement
is zero and its exact displacement bound is

    D=(Q-1)(R-1)/2, U=2D+1<=RQ<2Q^2.

For each integer N>=N_0=4*81^8 choose j to be the LARGEST integer with
4*81^j<=N. Then j>=8, U<=sqrt(N), and R<=sqrt(N). The already proved
RF4--6 radius estimate applies, since N_0>2^32:

    4T+2R<=18U bitlength(U)+2R<=N.

All gaps g>=U are genuinely inert throughout, on both the periodic
source and its ordinary finite restriction. Their real comparisons and
scans remain in the original word. Thus the FULL effective periodic
fee E is at least CT33's canonical prefix fee, even if some of that
prefix's listed large gaps were initially inert. We have

    E>=Rj^2/32.

Rank the N distinct raw keys X(0),...,X(N-1) once. RF3 on this ONE
ordinary input, with the entire mixed priority word actually executed,
now proves

    W_N>=N E/(2R)>=N j^2/64.                       (RF8)

The choice of j is made for EVERY N>=N_0, not a subsequence of special
product lengths. Moreover j>=ln(N)/(2ln81) in this range, giving the
explicit though deliberately conservative bound

    W_N>=N(ln N)^2/[256(ln81)^2].                   (RF9)

The proof retains actual raw-key transport until the initial ranking,
all effective-pass boundary losses, every earlier rough pass, vacuous
orders, and the original comparison/scan bills. It does not glue
independently optimized intermediate entries.

### Exact asymptotic scope

For this SPECIFIED gap family and priority order, the number of passes
is O(log^2 N). Every pass is universally matching, so its moves are at
most N/2, its scans are N-g, and its comparisons are at most scans plus
moves. This gives O(Nlog^2 N) upper bounds for W, C, B and their sum.
RF9 supplies the worst-case W lower and hence the worst-case C lower.
The scan lower is input-independent: the core1 subset with
2^a,3^b<=N^(1/4) supplies Theta(log^2 N) distinct gaps at most sqrt(N),
each paying at least N/2 scans for large N. Consequently

    worst W = worst C = B = Theta(Nlog^2 N)

for the fixed {1,5,11} priority candidate; the same order holds for
W+C+B. This closes that candidate's move-growth question. It does NOT
establish a lower over all fixed schedules, arbitrary orders or repeats,
nor a global optimum. Other schedules remain the main research task.

The new independent canonical_transfer_audit uses direct formulas for
the centered source at j2,3 and executes four ordinary finite originals
at 4T+2R and 4T+2R+1. These small cases calibrate the RF coupling, not
the j>=8 asymptotic lower. It checks730 complete passes,6990954 protected
raw-label equalities,494 genuinely inert large passes, and full ordinary
W/C/B. Another363 integer sizing cases cover j8,...,128 at interval
endpoints and neighbors; they allocate no large arrays. The all-N
conclusion follows from CT30--33 and the analytic radius bounds above.

## RF8. Ordinary move lower throughout the overlapping-weight interval

CT40 proves a weaker but broader uniform periodic estimate for
44/45<lambda<=11/5: its actual canonical prefix pays at least3Rj/32.
Use exactly RF7's centered canonical original, all-N choice of j,
effective cutoff U, and summed-gap radius T. Gap support is unchanged
by the weight, and every2g/3g parent remains earlier because same-core
priorities multiply by4 or9. Consequently the entire finite-boundary
proof applies in the ACTUAL perturbed order, with its full scans and
comparisons retained. For N>=4*81^8 it gives

    W*_(N,lambda)>=3Nj/64
       >=3N ln N/(128 ln81).                      (RF10)

CT37 uses a zero-mean normalized inverse window, while RF7 centers the
forward canonical array by a constant. They differ by fixed integer
physical/key translations; periodic pass costs are translation-invariant.
RF7's explicitly bounded centered array is therefore a valid source
for this fee. There is no replacement of an evolved prefix state.

The constants are uniform over this larger weight interval, including
lambda=2 and the admitted upper endpoint11/5. Only the narrower CT34
interval has the proved quadratic move lower. Outside it, the present
rigorous move bounds are Omega(NlogN) and O(Nlog^2N); the missing factor
must still be addressed on the actual trajectory. Comparisons, scans
and TOTAL already remain Theta(Nlog^2N), since the unchanged support
has that deterministic scan bill and the entire word is matching.
These statements concern the specified weighted family, not the
minimum over arbitrary fixed gap schedules.

The weighted canonical-transfer audit executes12 ordinary originals
at weights49/50,2,11/5 and j2,3, using both radius-boundary lengths.
It checks2190 complete passes,20936894 protected raw-label equalities,
1482 genuinely inert large passes and every actual matching parent.
The finite executions are calibrated against the exact affine fee;
363 existing integer size checks cover the all-N sizing inequalities.
All pass. The asymptotic bound comes from CT40 and RF3, not extrapolation
of these small ordinary arrays.
