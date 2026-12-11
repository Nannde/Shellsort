# Strict dyadic Shellsort with three or four sampled gaps per scale

2026-10-28. Independent continuation of the user's constant optimization.
This note proves a small-k extension CONDITIONAL on the binary monotonicity
lemma A, exact Fourier/residue identity C, and footrule-to-moves transfer
in `claude-independent-average-nlogn-proof.md`. It replaces that document's
logarithmic reference drift B by the elementary adjacent-odd lemma below,
and rederives the restricted large-sieve constants from Montgomery--Vaughan.
No Lean, peer-review, or unrestricted worst-input fixed-word claim is made.

The user-supplied k700 optimization text was available in the conversation.
Its named independent checker was NOT found in the workspace. The older
direction-B proof and checker were read, but no old checker is imported
or used as evidence for the new constants. This note's exact-rational
checker and practical generator are separate new files.

## 1. A constant reference contraction at the cost of a larger fixed noise

Fix an EVEN integer T>=4 and G={odd q:T<=q<2T}, |G|=T/2. Let
J={odd q:T<=q<2T-2}, so |J|=T/2-1. For each q in J, both q and q+2
belong to G and gcd(q,q+2)=1. Every integer at least q²-1 belongs to
<q,q+2>: the usual residue argument gives conductor
(q-1)(q+1)=q²-1. For completeness, choose a representative b(q+2),
0<=b<q, for each residue modulo q, then add multiples of q. The largest
such representative minus q plus one is q²-1.

Apply the two complete passes q,q+2 to ONE actual binary entry y.
Held-order preservation gives all orders >=q²-1 afterward. In a binary
array with all orders>=C held, if any inversion remains, the first1 and
last0 are less than C apart. All inverted endpoints lie inside that
interval, so M<=C²/4. Using the common C=4T², the two-pass endpoint
therefore has M<=4T^4, even when C exceeds the physical array length.
The bound then merely becomes loose; no padding is executed.

By lemma A, D_(q+2)(S_q y)<=D_(q+2)(y), where D_g=M-M_after. Thus

    D_q(y)+D_(q+2)(y) >= M(y)-4T^4.

Sum over q in J. Each gap of G appears at most twice and D_g>=0.
For every physical length n>=2T, this proves

    E_(q uniform G) M(S_q y)
      <= (1-delta)M(y)+4delta*T^4,
    delta=1/2-1/T.                                  PK1

This is an actual same-entry drift statement, not two independently
maximized endpoints. The larger T^4 noise is intentional: T is fixed
once for the whole construction. It will be absorbed into h² only for
the explicitly imposed h>=H, with coefficient T^4/H² retained.

## 2. Restricted large sieve with separate M and boundary constants

Use the classical Montgomery--Vaughan inequality on an integer interval
of length n and circle-separated frequencies of spacing>=1/L:

    sum_theta |sum_i a_i exp(2pi i i theta)|² <= (n+L)sum_i|a_i|².

Primary source: Theorem1, H. L. Montgomery and R. C. Vaughan,
*The large sieve*, Mathematika20(1973),119--134,
https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf .

For the binary signed deviation f, let M=sum |i||f_i|, let m be the
number of positive coefficients, and F its Fourier polynomial. For
L a power of two with L>=2^42, put z=log2(2L)>=43. Then

    sum_theta |F(theta)|² <= 32z M+16L m.             PK2

Here are all constants. The core |i|<=L has at most2L+1 positions and
at most2m nonzero coefficients, so its squared norm is <=8Lm.
For a shell R<|i|<=2R with R=L2^j, let a_R be its support count.
Applying the sieve separately to its positive and negative intervals,
then combining their norms, gives shell norm<=2sqrt(R a_R): each
interval has length R, R+L<=2R, and sqrt(a_+)+sqrt(a_-)<=sqrt(2a_R).
Also a_R<=2R and sum_R R a_R<=M.

Put s=sqrt(M), treating M=0 separately. The shells R<=s have total
norm<=4sqrt(2M), by their geometric radius sum<=2s. Those with
s<R<=Ls number at most z and contribute <=2sqrt(zM). The remaining
tail R>Ls has coefficient L1 norm<=M/(Ls), and at most L separated
frequencies, hence norm<=sqrt(M/L). If Ls falls below L this tail
description still only enlarges the bound; for nonzero binary M>=1.

The noncore norm is consequently at most
(4sqrt2+2sqrt z+1/sqrt L)sqrt M. Since L>=2^42 and z>=43,
4sqrt2+1/sqrt L<6<2sqrt z. Its square is at most16z M.
Finally (core+noncore)²<=2core²+2noncore² proves PK2.

For odd reduced denominators d in[R,2R), their fractions are separated
by at least1/(4R²). Put L=4R². If a gap law on[h,2h) satisfies
P(d|gap)<=lambda/d, use PK2 with R=2^j, j>=b, D=2^b, b>=20.
Weighting by lambda/(2R) and summing gives

    (1/2)sum_(odd d>D) P(d|gap) Phi_d
      <= a M+128lambda*h*m,
    a=16lambda(4b+10)/2^b.                           PK3

Indeed sum_(j>=b)(2j+3)/2^j=(4b+10)/2^b, and the radii R<2h sum
to <4h. Frequencies with d>=2h have zero weight. The first actual
sieve separation parameter is L=4D²>=2^42, as required.

## 3. Dynamic good histories remove the fixed bottom-window loss

A group samples a uniform k-subset of the n odd gaps in[h,2h), then
executes the sample in descending order. After j gaps, let m=k-j and
n_j be the number of population gaps below the previously revealed gap;
n_0=n. The exact conditional law for the next maximum has largest atom
m/n_j. Fix an integer L0>=2 and declare step j+1 GOOD when

    n_j >= floor(m*n/(L0*k)).                         PK4

This is measurable from the already revealed sample prefix; no future
gap or current input is used. Assume h>2L0*k*(2L0*k+1). Since
n>= (h-1)/2 and m>=1, a good history gives

    m/n_j <= (2L0*k+1)/h = P/h.                     PK5

To verify the rounding: floor(mn/(L0k))>=mn/(L0k)-1, so m/n_j is
at most L0k/(n-L0k), which is <=(2L0k+1)/h under the displayed h bound.

For j>=1, failure of PK4 means the (m+1)-st smallest selected index lies
among the first B=floor(mn/(L0k)) population indices. Therefore at least
m+1 of the k sampled points lie in that initial segment. Sampling
without replacement gives the union bound

    P(step j+1 bad) <= binom(k,m+1)(B/n)^(m+1)
                      <=binom(k,m+1)(m/(L0k))^(m+1).

The first step is always good. Thus ALL k steps are good except on an
event with probability at most

    pbad=sum_(m=1)^(k-1) binom(k,m+1)(m/(L0k))^(m+1). PK6

This event depends only on the independently sampled group, not the
entry array. No independence among the ordered gaps is assumed.
At the last step m=1, the previous revealed element is the second
smallest selected index. Its being below the floor threshold requires
TWO selected elements in the initial segment; PK6's m+1 exponent remains
correct. The audit checks this boundary explicitly through full histories.

On a good history lemma M yields P(d|gap)<=1/d+P/h, and hence
lambda=1+2P works for every d<2h. For low odd denominators d<=D,
the reference law has w_T(d)>=1/d-2/T. Thus the sufficient comparison is

    D*P/H+2(1+epsilon)D/T<=epsilon.                  PK7

Under PK7, low Fourier mass is bounded by(1+epsilon) times the
reference mass from PK1. Current and reference boundary terms total
at most(4+2epsilon)hm<5hm when epsilon<1/2. Combining PK1/PK3,
m<=sqrt M, and Young's inequality gives, for h>=H>=T,

    E M_after <= rho_actual M+beta_binary h²,
    rho_actual=(1+epsilon)(1-delta)+a+eta,
    beta_binary=(1+epsilon)4delta*T^4/H²+kappa²/(4eta),
    kappa=128lambda+5.                               PK8

The fixed reference noise is divided by the actual minimum scale H²,
not silently treated as orderT². All reference passes fit the same
array because the actual group has2h<=N and T<=h.

## 4. Exact small-k constants

Use common constants

    D=2^20, T=2^26, H=2^30,
    epsilon=1/16, P=25, lambda=51, kappa=6533,
    delta=1/2-1/T, a=16*51*90/2^20.

Two choices are certified:

| k | L0 | eta | rho upper | beta_binary upper | permutation noise | A |
|---|---|---|---|---|---|---|
|4|3|1/64|5/8|2^46|2^47 N h²|2^54|
|3|4|1/512|121/200|2^46|2^47 N h²|2^57|

Both have2L0k+1=25. PK7's left side is59/1024<1/16. The true
rho_actual values are about0.616912858 and0.603240983 respectively,
and beta_binary values are below2^46. The exact bad probabilities are

    k4: pbad=443/6912;
    k3: pbad=11/432.

As in the original direction B, put V_j=rho^(-nu_j)Q_j, where nu_j
counts GOOD steps. On good steps the conditional increase of V is at
most rho^(-k)2^47 N h²; on bad steps V is nonincreasing. On the event
all steps are good, Q_out<=rho^k V_k. On its complement Q_out<=Q_in.
Nonnegativity and independence of the bad-event probability from the
entry imply

    E[Q_out|entry] <= (rho^k+pbad)Q_in+k*2^47 N h².  PK9

This proof never conditions the next-gap law on FUTURE goodness.
For the stated A, exact rational arithmetic gives

    k4: rho^4+pbad+4*2^47/A =0.247929325810...,
    k3: rho^3+pbad+3*2^47/A =0.249837775462...,

both strictly below(1/2-1/H)^2. Hence E Q_in<=A N h² propagates from
each h>=H to floor(h/2). Initially h0=floor((N-1)/2), Q<=N(N-1)²,
and the large A easily covers the at-most3 ratio(N-1)/h0. Binary
thresholds are summed on the SAME permutation and SAME gap word.

## 5. Run the practical small-k algorithm at EVERY scale

The executable algorithm does not use H as a switch to insertion sort.
For h=floor((N-1)/2),floor(h/2),..., while h>=2, uniformly sample
min(k,number_of_odd_gaps) distinct odd gaps in[h,2h), execute descending,
and finally execute1. All requested gaps are legal and globally strictly
decreasing. The whole random word is generated independently of input.

Only the scales h>=H use PK9. At the FIRST smaller h, regard ALL remaining
passes as one refinement of the final gap1. Every successful inverted
transposition decreases ordinary inversion count by at least one, and
the terminal1 sorts. Therefore the ENTIRE low-scale tail has

    W_tail(x)<=Inv(x_at_tail)<=2sqrt(N Q_at_tail).

The second inequality is the original footrule transfer at gap1. By the
energy invariant, E W_tail<=2sqrt(A) H N. Its additional scans are
<=kN*30, since there are at most29 scales h>=2 below2^30 and one final1,
and29k+1<=30k. This pays the practical tail without asserting
that its small-h intermediate states satisfy PK9. If h0<H initially,
W_total<=N(N-1)/2 and N<=2H; the same uniform final constant absorbs it.

The complete every-scale k4 law consequently satisfies the explicit
all-input WORD expectation bound

    sup_x E_word TOTAL <= 2^32 N ceil(log2 N)+2^60 N. PK10

For k3, using sqrt(2^57)<2^29, a safe bound is

    sup_x E_word TOTAL <= 2^33 N ceil(log2 N)+2^62 N. PK11

The low tail includes ALL moves, comparisons and scans: TOTAL<=2W+2B.
The head has E W_perpass<=2sqrt(A)N by the invariant and g>=h. No final
cleanup is free. These constants are deliberately rounded upward.

The law is genuinely practical to generate and run:3 or4 gaps per scale,
O(logN) stored gaps and no astronomical-cutoff fallback. The certified
numerical running-time constants remain enormous. This is a proven
small-k law under the stated lemma premises, NOT a useful numerical
performance guarantee at laboratory N and NOT a claim that every fixed
seed has meanO(NlogN).

With k2, this particular argument cannot cross the dyadic1/4 gate:
PK1 has delta<1/2, so PK8 has rho_actual>1/2 even before any bad-event
or noise allowance, and rho_actual²>1/4. This is a limitation of this
reference-drift argument, NOT an impossibility theorem for the k2 law.

The inherited proof of lemma A has a finite-boundary wording issue if
its overlap length B-c is negative. In that branch the paired window
is empty and contributes zero; use W=max(0,B-c). The nonempty-window
argument then applies unchanged. This note retains A as a premise and
does not silently overwrite the frozen source document.

## 6. WORD versus INPUT and a practical selection boundary

Finite Fubini gives a fixed word in this finite support with uniform
original-INPUT meanO(NlogN); choose the lexicographically first minimizer
if a canonical definition is required. That selector is not efficient.
Every support word hasOmega(NlogN) scans eventually, so the selected
INPUT mean isTheta(NlogN). This does not give a deterministic worst bound.

The practical generator can fix an externally supplied random seed before
input, and a benchmark can test that reproducible word. Such a word is
one member of the support; a benchmark does NOT prove that it is the
Fubini-selected mean-optimal word. A uniform random word has, by Markov,
probability at least1-1/L of having uniform-INPUT mean at most L times
PK10/PK11's bound. This is a distributional certificate, not verified
certification of a particular PRNG seed. Fresh independent randomness
per sort realizes the all-input WORD mean directly.

## 7. Correction to the user's k700 cost arithmetic

For A=2^83,2sqrt(A)=2^42.5, not2^42. Thus that intermediate equality
must be corrected. The user's wider head coefficient2^53 and final
linear coefficient2^114 still dominate the corrected costs. Their
contraction/noise inequalities are independently rechecked by the new
audit. No other claim is inferred from the absent named audit script.

## 8. Verification artifacts and remaining scope

`scratch-agent-oct28-dyadic-practical-small-k.py` generates uniform subsets
with Floyd's O(k)-space integer algorithm (also for huge N), records gap
words, and runs literal standard insertion with exact W/C/B accounting.
`verify_agent_oct28_dyadic_practical_small_k.py` independently audits the
constant fractions, conditional laws, good-event combinatorics, adjacent
pair drift, Fourier identities and whole practical tails. Its JSON gives
the exact finite scope; finite checks do not replace lemma A or the
classical large sieve. A separate C++ runner benchmarks fixed words with
operation counts and wall time. Empirical results remain empirical.

The original worst-case main goal is unaffected: sup_INPUT E_WORD is
not max_INPUT for one selected fixed word. The present result is a
conditional, fully paid small-k refinement of the secondary direction.
