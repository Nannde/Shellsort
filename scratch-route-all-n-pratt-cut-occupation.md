# Full-word rank-cut occupation, with exact Pratt prefix conductors

2026-10-16. Unregistered forward research. New files only, no registered
verifier imports or old audit writes. Not Lean verified. This develops
an actual whole-word occupation bound, rather than another conditional
sorter fallback. It applies simultaneously to the numeric cuts of ONE
ordinary input through ONE actual word. The final unrestricted move
and comparison matching question remains OPEN / ACTIVE.

The inversion/moment identity, Abel summation, Apéry boxes, telescopic
numerical semigroups, and irrational-rotation equidistribution are
standard tools, without a priority claim. §153 already proves the
Pratt O(g log g) conductor upper via a binary-valuation basis; it is
not new here. The additions are an exact no-q-array conductor formula,
its leading asymptotic, and a running-minimum occupation envelope
that includes all actual passes of arbitrary words and yields a
source-sensitive bound for the complete numerical-descending Pratt word.

## 1. One actual cut and every actual pass

For an ordinary distinct-key input x of length N, fix a numeric threshold
tau and write

    M_tau(x)=sum_(x_i<tau) i - choose(tau,2).

For a generic binary input use tau=#LOW in the binomial term. M is the
ordinary binary inversion count; it is nonnegative and at most
tau(N-tau). A conceptual successful g-chain swap A>B lowers M by g
exactly when B<tau<=A, and otherwise does not change it. Consequently,
for the actual history x_0,...,x_p under ANY positive gap word,

    M_(t-1)-M_t = g_t K_(tau,t),                    (1)

where K counts the actual successful exchanges whose numeric interval
crosses this fixed threshold. This counts the original ordinary input's
actual exchanges, not an independently chosen binary source at each pass.
Threshold projection commutes with the full g-sort, so K is also the
successful-exchange count of the projected binary history.

Suppose the actual checkpoint x_t holds every gap >=c_t. This may follow
from the exact joint semigroup of the actual prefix; held gaps >=N are
genuinely vacuous. Then

    M_t <= U_t := min(M_0, floor(c_t^2/4)).          (2)

Indeed the first HIGH and last LOW, if present in that order, are at
distance at most c_t-1. All binary inversions lie in this one dirty
interval of at most c_t sites. If it has u LOWs and v HIGHs, their total
inversions are at most uv<=floor(c_t^2/4). If no finite conductor is
known, retain just M_t<=M_0. No per-stage maximizer is selected.

## 2. Running-minimum Abel envelope, including nonrecord acquisition

Set r_t=min(g_1,...,g_t). Every actual pass, including a nonrecord gap,
has K_t=(M_(t-1)-M_t)/g_t <=(M_(t-1)-M_t)/r_t. Abel summation gives

    sum_t K_t + M_p/r_p
       <= M_0/r_1 + sum_(t=1..p-1) M_t(1/r_(t+1)-1/r_t)
       <= M_0/r_1 + sum_(t=1..p-1) U_t(1/r_(t+1)-1/r_t). (3)

All reciprocal coefficients are nonnegative. Thus (3) holds for arbitrary
gap order, repetitions, nonrecord passes, vacuous passes, and arbitrary
pass count. Acquisition has not disappeared: EVERY original pass was
paid by its actual moment loss before the harmless inequality g_t>=r_t.
Nonrecord passes can strengthen the checkpoint conductor and lower later
stock, while their own actual K_t remains in the left side. For a strictly
decreasing word the first inequality is an exact identity.

One may retain the final refund M_p/r_p for a nonsorting prefix. The pure
interface returns an upper on sum K_t after subtracting this refund when
the caller supplies the genuine final moment. No negative reciprocal
coefficient is upper-bounded by an independent positive stock.

For arbitrary nonnegative cut weights lambda_tau, summing (3) on the
SAME ordinary history gives a joint bound on

    sum_(actual swaps B<A) sum_(B<tau<=A) lambda_tau. (4)

In particular lambda=1 gives the total numeric rank-span of actual swaps.
This is not the unweighted ordinary successful-move count.

## 3. Exact conductor of the smooth-threshold prefix

For an integer h>=1 let

    S_h=<2^a3^b : 2^a3^b>=h>.

This is precisely the abstract held semigroup after the numerical
descending Pratt word has completed gap h (when h is a Pratt gap).
Generators >=N are vacuously held on an N-array. Adding them to S_h
cannot create a new distance below N using positive sums, so it is
legitimate to use this infinite arithmetic semigroup in the finite proof.

Put B=min{b:3^b>=h} and

    a_b=min{a:2^a3^b>=h},  g_b=2^a_b 3^b, 0<=b<=B.

Then a_0>...>a_B=0 and g_0,...,g_B are the exact minimal generators.
Every smooth number >=h is a multiple of one of them. Let

    q=g_0=2^a_0,
    e_b=2^(a_(b-1)-a_b), 1<=b<=B.

The Apéry set modulo q is EXACTLY the digit box

    {sum_(b=1..B) d_b g_b : 0<=d_b<e_b}.          (5)

Proof: e_b g_b=3^(b-b_prev)g_(b-1), here b_prev=b-1, so carry any
coefficient of g_b modulo e_b into the preceding generator, from b=B
down to 1. All carries are nonnegative. A representation reduces to
one digit box value plus a nonnegative multiple of q. The box has
product e_b=q points, and its residues are distinct: at the largest
index where two digit vectors differ, the difference's 2-adic valuation
is strictly below a_(b-1), while all earlier terms are divisible by
2^a_(b-1). Hence that digit box value is the smallest represented
nonnegative number in its residue.

Therefore, with T=sum_(b=1..B)(e_b-1)g_b,

    conductor(S_h)=T-q+1,
    genus(S_h)=(T-q+1)/2.                         (6)

The h=1 empty digit box gives conductor 0. Formula (6) takes O(log h)
integer arithmetic operations and O(log h) words of storage. It never
constructs q states, q Apéry entries, ordinary inputs, or an N-array.
At h=2^32, for example, q=2^32 but only 22 generators are needed and
the exact conductor is 244373330442.

For a general smooth antichain 2^a_i 3^b_i with first b_0=0, last a_k=0,
and strictly decreasing a / increasing b, the same argument works with
e_i=2^(a_(i-1)-a_i) and carry multiplier 3^(b_i-b_(i-1)). This is an exact
analytic handle on all joint smooth retained orders, not independent
divisor maxima. It improves the prior binary-basis conductor upper to
the true conductor for this class.

## 4. Exact conductor's all-height leading asymptotic

Writing natural logarithms, uniformly over integer h tending to infinity,

    conductor(S_h) = [2/(ln2 ln3)+o(1)] h ln h.      (7)

Here is the direct derivation, so no numeric fit supplies the coefficient.
Let theta=log_2 3, beta=2-theta, t=log_2 h. Except at the final O(1)
boundary terms and at most O(1) exact endpoints, put u={t-b theta}.
Then g_b/h=2^(1-u), and e_b is 2 when 0<u<=beta and 4 otherwise.
The summand (e_b-1)g_b/h is consequently

    F(u)=2^(1-u)             for 0<u<=beta,
         3*2^(1-u)           for beta<u<1.

Its circle average is

    integral F = [2(1-2^-beta)+6(2^-beta-1/2)]/ln2
               =2/ln2, because 2^-beta=3/4.

The theta rotation is irrational. A geometric-series bound makes the
average of each nonconstant exponential over B consecutive rotations
O(1/B), uniformly in its starting phase. Approximation from above/below
by trigonometric polynomials, or the elementary interval version of
equidistribution, therefore gives B^-1 sum F -> integral F uniformly in
t. F is bounded and Riemann integrable. Finally B~ln h/ln3; subtracting
q and the endpoint terms contributes O(h). This proves (7).

Equation (7) is a property of the exact actual-prefix semigroup, not a
claim that the running time itself has the same leading coefficient.

## 5. Complete numerical-descending Pratt cut occupation

Let P_N contain each 2^a3^b<N once in numerical descending order. Adjacent
gaps have ratio at most 2, and its first gap is at least N/2. From the
old binary-valuation basis (or the exact formula above), after gap g>=2
the checkpoint conductor obeys

    c(g)<=3g ceil(log_2 g); c(1)=0.                (8)

Apply (3) to the ENTIRE original-input word and (8). For every binary
cut with initial moment M, all actual crossings satisfy

    K_tau(P_N,x)=O(sqrt(M) log(M+2)),               (9)

with an absolute constant, independent of N, tau, and x. The pure module
also gives the exact rational finite envelope using (6) at every pass.
Thus this is a growing-N whole-word result with the original acquisition
and all later cross-scale work in one account.

For completeness an integer proof of a uniform explicit bound follows.
Let D=ceil sqrt M and b=bit_length(M+1). If D<2b, use K<=M<=D^2<2Db.
Otherwise take H=floor(D/b)>=2. The passes with g>=H cost at most M/H
<=2Db by (1). Below H, the previous gap is at most twice the current
gap; all relevant logarithms in (8) are at most b, since 2D<=M+1 for
M>=3. The initial tail stock divided by its first gap is at most
9Hb^2. The remaining Abel terms are at most

    (9b^2/4) sum g_t^2(1/g_(t+1)-1/g_t)
       <= (9b^2/2) sum(g_t-g_(t+1)) <=(9/2)Hb^2.

Together these are <=16Db, and the advertised conservative interface
bound 64Db follows. If the tail were to start with the word's first
gap, feasibility M<=N^2/4 and g_first>=N/2 still gives the required
initial stock bound; equivalently, in the nontrivial H choice the first
gap is already >=H. Zero M gives zero moves.

Consequences, with the quantifiers kept separate:

* On EVERY two-valued input of length N, the actual complete Pratt word
  makes O(N log N) successful shifts. All ordinary-key swaps inside the
  same binary side disappear on projection, so this is a binary-input
  move statement.
* On EVERY ordinary permutation, summing the simultaneous cut bounds gives
  sum_(actual swaps)(A-B)=O(N^2 log N). More precisely one can retain
  sum_tau O(sqrt(M_tau(x)) log(M_tau(x)+2)) for that SAME input.
* For any R>0, actual swaps of numeric rank-span >=R have occupation
  O(N^2 log N/R), with the source-sensitive version obtained before
  replacing the initial moments by their common finite maxima.

These consequences do NOT assert ordinary W(P_N,x)=O(N log N). Each
ordinary success may span only one numeric cut, and replacing rank-span
occupation by a uniform count loses the needed information. Existing
§189 descending-record lower omega(N log N) for ordinary keys is fully
consistent. Binary comparisons/TOTAL also still pay the actual Pratt
scan count Theta(N log^2 N); (9) is not a binary TOTAL claim.

## 6. Files, verification, and remaining global task

Pure module: scratch-route-all-n-pratt-cut-occupation.py.
Independent verifier: scratch-route-all-n-pratt-cut-occupation-verify.py.
Dedicated audit: scratch-route-all-n-pratt-cut-occupation-audit.json.

The verifier uses independent coin-DP rather than formula (6), literal
Apéry digit expansion and ordinary complete insertion histories. Final
exit 0 verifies 300 exact conductors/genera, 66219 literal Apéry points,
5913 exhaustive ordinary Pratt inputs, 254 exhaustive binary inputs,
385536 actual cut/gap moment drops, 48746 same-history whole-word
envelopes, 210 larger joint rank-span histories, 420 arbitrary-order /
repeated / nonrecord / nonsorting whole histories with independently
computed actual-prefix conductors, 45 scalar source-sensitive bounds,
and a 1001-bit symbolic conductor with no q-array. The counts concern
finite implementation verification; (3), (6), (7), and (9) have the
all-size proofs above. No old verifier or audit was mutated.

The useful next design obligation is now more precise: budget the
small-numeric-span occupation jointly with this paid large-span flow,
or choose a new global word whose conductor-vs-running-record path
makes (3) itself sufficiently small. The running-record interface
already supports nonmonotone and irregular acquisitions. The final
ALL-fixed-word moves/comparisons asymptotic matching remains unresolved.
