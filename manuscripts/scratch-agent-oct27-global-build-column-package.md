# Exact column packages and a sharper cost/scan gate for binary barriers

2026-10-27. This note checks Root's proposed legal column order, applies
the old exact two-sorted fold theorem, and sharpens the old DS1 digit
count. It does not claim a lower bound on unrestricted schedules, or a
new final upper rate. No frozen ledger or registered audit is modified.

## CP1. A real complete column-major word, for every length

Fix an integer B>=2 and let J be the least integer with B^J>=N. For
j=J-1,...,0, execute the gaps

    B^s+B^j,  s=J-1,...,j+1,
    B^j.

Omit only gaps >=N. The last request is1 when N>=2. This is a fixed
complete-insertion word on the ORIGINAL array. It is not the old row
order with its old fee certificate silently reused.

Before column j put d=B^j. Every previous gap is a multiple of Bd and
the preceding column ended with Bd. Therefore the ENTIRE real prefix
has output exactly F_(Bd)(x), the direct complete Bd-sort of the original
input. This also holds for the first column because Bd>=N. In particular
its image is exactly all Bd-sorted arrays: all such arrays make the
prefix inert. There is no additional independent higher-column image
constraint. Within any original d-runner, intrinsic rank normalization
thus gives an arbitrary B-sorted input.

For a nonanchor g=B^s+B^j, the following real orders are available at its
entry:

    Bg = B^(s+1)+B^(j+1),
    (B+1)g = (B^(s+1)+B^j)+(B^s+B^(j+1)).

The first is from an earlier column; the first summand in the second
line is from the preceding request in this column. At the top these
orders are vacuous. The second summand is from a higher column, or is
2B^s in the diagonal case s=j+1, a positive multiple of an old anchor.
For the final anchor d, Bd and (B+1)d are held, the latter being the
just-executed first-offset target or vacuous. Positive-semigroup
preservation justifies every use. For B=2 every actual pass is therefore
2g/3g-ready and matching. For general B this is the real B/(B+1) parent
certificate; matching is not asserted.

Column j has the normalized word

    M_(B,t)=(B^t+1,B^(t-1)+1,...,B+1,1),
    t=J-j-1,

on its original d-runners. Its actual exit is EXACTLY F_d(x), independently
of all earlier within-column operations. Consequently Root's SH6 may
project, truncate or replace this entire package once, and attach any
common later suffix with exactly the same actual suffix state and fee.
The entry still has only the B-sorted constraint above. The whole-package
permission is real, but does not itself supply a smaller joint density.

## CP2. The old digit count has a strict binomial improvement

Use the old exact fold theorem in scratch-root-two-sorted-fold-action.md
and the notation of scratch-root-two-sorted-digit-scan-lower.md. Let an
arbitrary fixed word merge EVERY 2-sorted input of length n. It may have
repeated gaps, arbitrary order, and vacuous passes. Even gaps are inert
on this class. A complete universal merger must contain1, since the
array with only its first two ranks exchanged is 2-sorted and every gap
>=2 is inert on it.

Put m=floor(n/2), M=floor(m/2), and assume M>=1. Follow each original
integer edge e=0,...,M through the exact odd-gap fold

    d_i=floor((e_(i-1)+(q_i-1)/2)/q_i),
    e_i=(-1)^d_i (e_(i-1)-q_i*d_i).

Centered remainders give |e_i|<=|e_(i-1)|. Hence all odd gaps q>m are
inert on all these trajectories. Let P count the remaining odd gap
OCCURRENCES, including repetitions, and put

    A=max_(0<=e<=M) sum_i |d_i(e)|.

All trajectories end at zero, because a gap1 occurs and every later
fold fixes zero. Reversing e_(i-1)=q_i*d_i+(-1)^d_i*e_i uniquely recovers
the original edge from its signed quotient vector. Thus M+1 distinct
edges give M+1 distinct integer vectors of length P and l1 norm <=A.

The exact number of such vectors is

    Z(P,A)=sum_(k=0)^min(P,A) binom(P,k)*2^k*binom(A,k).

Indeed choose k nonzero coordinates, their signs, and positive absolute
values of total at most A. A simpler upper sufficient here is

    M+1 <= Z(P,A) <= 2^A binom(P+A,A) <= 2^(P+2A).       CP1

The middle inequality counts nonnegative vectors first, then assigns
at most 2^A signs. This retains the canonical coordinate order that
the older DS1 alphabet estimate (2P+1)^A discarded. In particular

    P+2A >= log_2(M+1).                                 CP2

No independence among folds or approximation to actual endpoints is
used. This is a bound on one exact quotient program.

Choose j<=M of fee A. The old exact rankword

    B^j (AB)^(m-j) A^(j+(n mod2))

is ONE original 2-sorted permutation. Its actual complete-word moves
satisfy W>= (m-j)A >=(m-M)A. Every counted pass has n-q>=n-m scan
positions, and actual key comparisons C>=W and C>=scans separately.
Thus, if c is the worst actual comparisons on the 2-sorted class,

    c >= max{(m-M)A,(n-m)P}
      >= min{m-M,n-m} * (P+2A)/3
      >= (m-M)/3 * log_2(M+1).                          CP3

The same lower holds for C+scans or for TOTAL=W+C+scans. It follows
that the optimal fixed 2-sorted merger has worst actual comparisons
and TOTAL Theta(n log(n+2)): the old powers-of-three matching merger
provides the matching upper. This does NOT prove Theta(nlogn) moves;
P can be very large and the payment can be scans/comparisons.

## CP3. What this says about actual completed-column architectures

At a completed binary child barrier, an adversarial parent 2-sorted
rank allocation can be combined with independently hard child originals:
embed each child's relative hard order in that child's chosen parent
rank set. The child output is the prescribed increasing chain, so the
parent sees exactly its chosen original merger input. Induction constructs
ONE original array paying all these stage costs. This is the old completed
barrier preimage argument, with CP3 replacing DS4's weaker estimate.

For n=2^J the sum of binary merger comparison lower bounds is

    Omega(n sum_(ell=1)^J ell)=Omega(n log²n).

The same statement applies to any completed fixed even-B architecture:
Fix(2) is a subset of Fix(B), so every B-way merger must meet CP3.
For n=B^J, summing the top completed stages gives

    Omega(n (log n)^2/log B),                           CP4

with the usual small-node truncation, uniformly whenever J>=2 and n
is sufficiently large. For growing B the one-stage CP3 lower should
also be retained. This concerns completed residue-child barriers, not
arbitrary nonmultiple mixing schedules. In particular the B=2 version
of CP1 is a valid baseline package but cannot acquire a sub-Pratt TOTAL
rate merely by optimizing each complete column or applying SH6 to it.

For B even and growing, CP4 leaves a genuine gap between the current
O(nlog²n) compiled whole-word certificate and the barrier lower. Nothing
here proves the joint growing-B upper needed to exploit that gap.

## Fresh check and scope

The companion standalone checker imports no old verifier. It enumerates
the exact signed-vector counts, checks fold recovery and monotone edge
magnitude, executes explicit rankword witnesses by ordinary insertion,
and checks CP1's real parents, exact column entry/exit, and final sorting
on common original inputs. Its audit records only finite consistency;
the all-size conclusions follow from the proofs above.

Reproduce from this directory:

    python scratch-agent-oct27-global-build-column-package.py

This is an improvement to a restricted comparison/scan gate and an exact
account of a concrete candidate, not a resolution of the main unrestricted
worst-cost question. Constructive work must now use growing arity with a
real joint price or depart from the completed-barrier arrangement.

## CP4. The corresponding true uniform-input comparison/scan gate

This reuses the exact uniform bridge occupation theorem in
scratch-root-uniform-input-binary-occupation-lower.md, rather than assuming
that an arbitrary prefix has a uniform output. Put

    L=floor(sqrt(m)/2), r=floor(L/2), m=floor(n/2).

For m>=16 its old exact coefficients obey mu_e>=L/2 on 1<=e<=r.
Consequently for EVERY fixed merger word

    E_(uniform Fix2) W >= (L/2) sum_(e=1)^r A_w(e).    CP5

Let P count odd gap occurrences <=m, as before. Quotient trajectories
from these central edges have unique signed vectors, so for any integer
a>=1 at most Z(P,a-1) of these edges have action <a. In particular the
following finite lower is valid, without guessing a largest-action edge:

    E C >= max{(n-m)P,
               (L/2) a*(r-min(r,Z(P,a-1)))}.           CP6

For large r write b=floor(log_2 r). If P>=b/4, the scan term gives
Omega(nlogn). Otherwise choose a=floor(b/8). The number of edges of
action <=a is at most 2^(P+2a)<=2^(b/2)<=sqrt(r). Thus a positive
fraction of the r central edges have action >=a, and CP5 gives
Omega(L*r*logr)=Omega(nlogn) mean moves in this SECOND branch. Combining
the two branches gives

    inf_(fixed universal mergers) E_(uniform Fix2) C
      =Theta(nlog(n+2)),
    inf_(fixed universal mergers) E_(uniform Fix2) TOTAL
      =Theta(nlog(n+2)).                               CP7

The upper is again the real fixed powers-of-three merger. There is no
claim that mean MOVES alone are Omega(nlogn) for all words: in the first
branch the compulsory payment may be scans. This distinction is essential.

The old completed-child shuffle factorization is exact: conditional
only on a node's actual rank set, each child rank allocation has equally
many original relative permutations, and complete child sorting therefore
pushes the uniform original input to uniform Fix2 at the parent. Applying
CP7 at each node and using linearity of expectation, with all stage costs
allowed to be correlated, proves for N=2^J

    E_(uniform original S_N) C_completedbinary
       =Omega(Nlog²N),
    E_(uniform original S_N) TOTAL_completedbinary
       =Omega(Nlog²N).                                CP8

These architecture lower bounds are sharp by the usual fixed binary
matching-merger recursion. They exclude optimizing only the completed
binary column or its finite joint kernel as a route to a subquadratic-log
mean TOTAL. They do not transfer uniform Fix2 mass to uniform FixB for
growing B, nor constrain prefixes that mix children before completion.

The expanded fresh checker enumerates actual uniform rank allocations,
compares exact aggregate ordinary insertion moves with the independent
binomial occupation sum, and checks CP6's action-capacity lower. It does
not invoke the old mutating occupation verifier.

The completed fresh run reports 12,725 exact fold trajectories, 1,518
literal worst-witness histories paying 222,792 actual moves, 30,093
common-original complete column histories, 101,070 real parent checks,
65,590 exact column exits, and 56,424 literal uniform original rank
allocations across 88 independently checked binomial mean profiles.
All checks passed; the standalone run takes about 1.4 seconds here.
