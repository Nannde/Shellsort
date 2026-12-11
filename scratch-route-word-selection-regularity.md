# Finite original-input amplification and a global Pratt-scale dichotomy

2026-10-16. New unregistered forward result. All new files use the
`scratch-route-word-selection-` prefix. No frozen source, registration,
old verifier, Lean source, or guide is changed/run/read. This is a
growing-N consequence for the optimum over ALL legal fixed Shellsort
words, not merely a conditional rank-graph interface. It does not select
which side of the new dichotomy holds or close the Poonen/Pratt gap.

## 1. The global result

Fix nonnegative coefficients alpha,beta,gamma, not all zero, and charge

    J_w(x)=alpha W_w(x)+beta C_w(x)+gamma B_w(N),
    B_w(N)=sum_{g in w}(N-g)_+.

Let T_J(N) be the minimum of max_{x in S_N} J_w(x) over ALL finite legal
input-independent sorting words. Nonmonotone order and repeats are
allowed. In particular the cases W, C, and TOTAL=W+C+B are separate
instances, with their own words and maximizing ordinary inputs. Write

    f_J(N)=T_J(N)/(N (ln N)^2),         N>=2.

The new unconditional regularity theorem is

    limsup_{N->infinity} f_J(N)
        <=8 liminf_{N->infinity} f_J(N).                    (R1)

Consequently exactly one of the following holds:

    T_J(N)=Theta(N (ln N)^2),
    or T_J(N)=o(N (ln N)^2).                               (R2)

The lower order alternative has no assertion about its exact logarithmic
correction. Poonen's comparison lower remains in force. The theorem rules
out an intermittent regime with unbounded-factor improvements only at
very sparse sizes while a positive fraction of the Pratt scale returns
infinitely often. Existing lower/upper bounds do not choose a side of
(R2). No new lower bound is assumed in the proof of (R1).

The proof supplies a concrete deterministic full sorting word for EVERY
target N from ANY finite original-input word certificate. Its source size
n is an offline seed and remains distinct from the physical target N.

## 2. A scan-paid finite window for one genuinely retained class

Take q>=2, S=<q,q+1>, conductor c_q=q(q-1), and hole first moment

    A_q=sum_{h notin S}h=q(q-1)(q^2-1)/6.                  (R3)

Let U be an algebraically reduced word on this class, ending in1.
Its gaps are distinct holes of S, hence all <c_q. Let t=|U| and rho_U
be the exact intrinsic wholeword move price from430/524. On every
ordinary S-held input of any length m,

    W_U<=m rho_U,
    C_U=W_U+tm-R_U,
    B_U=tm-sum_{g in U}min(m,g),
    0<=R_U<=2A_q,        sum_{g in U}g<=A_q.               (R4)

The comparison identity and record bound are443's actual newly-acquired
hole payment. Records are not discarded, comparisons are not assumed
block additive, and all scans are charged.442 gives at every finite m

    max_{Fix(S),m} W_U <=m rho_U
        <=max_{Fix(S),m} W_U+A_q.                         (R5)

Define the joint density

    pi_U=(alpha+beta)rho_U+(beta+gamma)t,
    d_J=alpha+3beta+gamma.

Then the SAME-input weighted maximum has the uniform finite window

    max_{Fix(S),m}J_U <=m pi_U
        <=max_{Fix(S),m}J_U+d_J A_q.                      (R6)

For the upper use (R4), W<=rho*m, and nonnegative coefficients. For the
other inequality choose ONE finite move-maximizing input in (R5); (R4)
shows its joint objective is at least m*pi_U-d_J*A_q. This does not add
independently attained move and comparison maxima. The case alpha+beta=0
is covered by the same formula using any ordinary input. Error constants
are A_q for moves, 3A_q for comparisons, and 5A_q for TOTAL.

Equation (R6) is a direct extension of443 that includes scan work. Its
error is independent of word length, source period, graph-state count,
target length, and critical-cycle bridge length.

## 3. Turn an ORIGINAL n-input certificate into a homogeneous macro

Suppose a legal full sorting word w on source size n has a proved bound

    max_{x in S_n} J_w(x)<=D.                              (R7)

This must be an ALL-original-input certificate, not an average or sampled
maximum. Restrict its action to Fix(S) and canonically delete every
already held gap, each repeat, and everything after the first1. Call the
remaining word U. Every deleted pass is actually move-inert on this
class and its comparison/scan fees are nonnegative, so pointwise

    J_U(x)<=J_w(x)             for every x in Fix(S),n.

The reduced U ends1 and sorts Fix(S) at every physical length; U is a
single fixed word and not a per-input choice. Applying (R6) at SOURCE n
gives the PROVED all-length macro budget

    pi_U <= (D+d_J A_q)/n =:P(n,q,w).                     (R8)

No bound on a sample of held inputs is substituted for (R7). No original
prefix that acquires S is omitted: the next section obtains its needed
orders through actual previously paid macros on the target array.

## 4. Actual coarse-to-fine arithmetic grids give a complete original word

For target N>=2 list all grid nodes

    H=q^a(q+1)^b<N,        a,b>=0,

in decreasing numeric H. At node H execute the entire scaled macro H*U,
retaining U's order, and omit only gaps >=N, which are genuinely vacuous.
Call the resulting word G_(N;q,U). At the beginning of node H the actual
array holds qH and (q+1)H:

* if a parent is <N, its larger grid node has already been executed and
  its macro ends at that parent gap;
* if a parent is >=N, its sortedness is genuinely vacuous.

Previous sortedness is preserved by all actual insertion passes, so
each physical H-chain really holds local q and q+1. On this chain the
whole macro is U, including its genuinely vacuous local passes. Costs
for H-multiple passes decompose exactly over H-chains. Thus (R6)/(R8)
pay this WHOLE actual macro by N*P. Summing paid macros is a valid upper,
not an equality of independently attained stage maxima. Node1 exists,
and its final actual gap1 sorts every original input.

Moreover all actual gaps in this word are distinct. U contains no
multiple of q or q+1, since those belong to S. If
q^a(q+1)^b*u=q^a'(q+1)^b'*u', cancel common powers. Any unequal remaining
q exponent forces u or u' divisible by q, using gcd(q,q+1)=1; likewise
for q+1. Thus a=a',b=b',u=u'. This is an ALL-N legal once-only word with
gap1 last, even when the original source w had repeats/nonmonotone order.
The constructed word generally remains nonmonotone; it is not silently
numerically reordered.

Let T_q(N) be the exact number of grid nodes, x=ln N, u=ln q, v=ln(q+1).
Decreasing-function summation of the triangular lattice gives

    T_q(N)<=x^2/(2uv)+x/u+x/v+1,
    T_q(N)=x^2/(2uv)+O_q(x).                              (R9)

For example sum over a the bound (x-au)/v+1 and bound that decreasing
sum by its integral plus its first term. Conversely the analogous
interior triangular cells give the matching leading area; only the
upper is needed here. The full original-input certificate is

    max_{x in S_N}J_(G_(N;q,U))(x)
        <=N P(n,q,w) T_q(N)                              ALL N. (R10)

In particular for each FIXED finite source certificate (n,q,w,D),

    limsup_{N->infinity} f_J(N)
        <= (D+d_J A_q)/(2n ln q ln(q+1)).                 (R11)

Every prefix acquisition, successful shift, failed key comparison and
scan in this full word is covered by (R10). There is no free retained
entry, target-N endpoint error, or independent lower/attainment bridge.

## 5. Prove the factor8 and the dichotomy

For every source n>=16 choose an ORIGINAL J-optimal fixed word w_n and

    q_n=floor(n^(1/4)),   D=T_J(n).

Such an optimum is attained in a finite space. Any full sorting word
must contain1: (1,0,2,...) holds every gap>=2. Truncate after the first1
and delete repeated gaps, which are genuinely inert since their first
pass and preservation. Ordered subsets of 2,...,n-1 followed by1 therefore
contain an optimum, with no a priori order restriction.

The exact quartic arithmetic is

    q_n^4<=n<(q_n+1)^4,
    A_(q_n)/n<=1/6,
    ln(q_n)/ln n ->1/4,
    ln(q_n+1)/ln n ->1/4.                                (R12)

Apply (R11) to EACH fixed n separately. Only afterward let the source
sizes n tend to infinity along a subsequence realizing liminf f_J(n):

    limsup_N f_J(N)
      <=inf_{n>=16} [T_J(n)+d_J A_(q_n)]
                             /[2n ln q_n ln(q_n+1)]
      <=8 liminf_n f_J(n).                               (R13)

The additive term is <=d_J/[12 ln q_n ln(q_n+1)] and tends to zero.
No nonuniform simultaneous N=n limit is taken. The inner target-N
limsup always uses one fixed source macro. Classical Pratt gives a
finite upper bound on f_J, and f_J is nonnegative. If its liminf is
positive then T_J=Theta(N ln^2 N). If the liminf is zero, (R13) forces
the entire normalized sequence to zero. This proves (R1)/(R2).

The factor8 is a proved transfer constant, not claimed optimal. It comes
from a quartic source window and a two-dimensional grid area. Improving
that constant is distinct from proving which asymptotic regime occurs.

## 6. A computable self-improving ALL-N family, not just existence

For fixed rational weights, the preceding result can be made uniform.
Let m(N)=floor(log_2 N). For all 16<=n<=m(N), exactly compute T_J(n) and
one optimal source word by the finite ALL-word/ALL-input enumeration
above. Form its q_n macro and calculate the exact rational target bound

    N * [T_J(n)+d_J A_(q_n)]/n * T_(q_n)(N).

Select the smallest such bound and its word, using only N and offline
finite certificates. Also allow classical Pratt as a fallback with its
proved actual J bound. For small N use that fallback directly. No target
input, input sample, target N! enumeration, or unknown remaining-cost
oracle is used to choose the word.

Put

    K_J=inf_{n>=16} [T_J(n)+d_J A_(q_n)]
                              /[2n ln q_n ln(q_n+1)].

The resulting computable family V_N satisfies

    limsup_N max_x J_(V_N)(x)/(N ln^2 N)<=K_J,
    K_J<=8 liminf_N f_J(N),
    K_J=0 IFF T_J(N)=o(N ln^2 N).                         (R14)

To justify uniformity, fix any one source n. For all sufficiently large
N it belongs to the finite search, and selection is at most its exact
bound. Take limsup_N and then the infimum over these fixed sources.
Thus no simultaneous q,N error estimate is needed. This also shows that
the complete two-close-generator grid class, with slowly growing offline
macros, is qualitatively complete for beating the Pratt order. Fixed
finite tiles still individually have ln^2 order; a growing source is
essential if K_J=0.

Offline synthesis is finite and has the explicit bound

    N^{O(log log N)} bit/arithmetic work                  fixed weights. (R15)

There are <e(n-2)! canonical original words and n! inputs at each source
size n<=m(N). A literal wholeword run uses polynomial n work; therefore
enumeration is exp(O(m log m))=N^{O(log log N)}. Exact rational comparisons
have polynomial-log bit sizes for fixed rational weights. This synthesis
cost is reported separately from the fixed word's sorting-execution J.
It is not claimed nearlinear or included in (R10)/(R14).

The macro has at most q_n(q_n-1)/2<=sqrt(n)/2 holes, and the grid has
O(log^2 N) nodes uniformly for q>=2. Hence even for moves-only the
produced word has O(log^(5/2) N) passes, rather than quadratic scans.
When beta+gamma>0, pi_U>=(beta+gamma)|U| and the Pratt fallback also
implies O(log^2 N) passes for a selected amplified candidate. These are
execution-size statements; the synthesis search remains (R15).

## 7. Implementation and independent checks

New module `scratch-route-word-selection-regularity.py` includes exact
finite original-input certificates, exact all-word finite optimization
with honest work caps, actual canonical restriction, quartic arithmetic,
full grid words and exact-rational selection among finite certificates.
An analytic all-input source may also be supplied, but its status is
explicit: the module verifies the transfer, not an external proof of its
source bound. Sample-only source statuses are rejected.

New independent verifier `scratch-route-word-selection-regularity-verify.py`
uses literal chain compare-exchanges, independent numerical-semigroup
hole enumeration, and independent exact intrinsic duals. It exited zero:

* 75,744 ALL-original finite source costs;
* 75 finite-to-intrinsic weighted price transfers;
* 211,350 literal paid macro entrances and65,400 ALL-small-original full
  grid histories, with the actual parent orders checked before each macro;
* 1,530 larger paid macro entrances and180 larger original histories;
* 148 exact hole moment formulas and3,056 all-size quartic arithmetic cases;
* 18 complete legal words at N=10^20,10^60,10^100, including genuine parent
  closure and distinctness of every actual gap;
* 3 UNKNOWN work limits and rejection of sample-only source evidence.

The large-N word constructions do not pretend to execute N-key sorting;
ALL-N validity is the proof (R4)--(R13). Finite computations validate the
implementation and exact-source quantifiers, not a small-case extrapolation
of the limiting dichotomy. No new Lean or external verification is claimed.

## 8. What remains open

This is a strict positive whole-original-word amplification theorem and
a new global constraint on ALL-schedule optimal complexity. It rules out
one possible irregular answer without assuming a small-moment antecedent.
It does not prove whether K_W or K_C is zero, does not turn a measured
finite maximum into an all-input certificate, and does not make average
uniform INPUT or random WORD estimates into deterministic worst bounds.
The exact matching rates within the Poonen/Pratt comparison window and
the unrestricted move-only optimum still require further mathematics.
