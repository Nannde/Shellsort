# A real divisor event limits whole-word moments and pays for slow cooling

2026-10-28. All-size lower for the CURRENT random word law and, more
generally, laws retaining a common divisor with positive conditional
probability. This is not a lower for all fixed Shellsort schedules and
does not complete the deterministic matching objective. It leaves the
proved first-moment and fixed-average results intact.

## DR1. One explicit original permutation survives the entire event

Let N=3m, m>=2, and use zero-based ranks and positions. Define

    x_(3j+r)=r*m+j, 0<=j<m, 0<=r<3.                  (DR1)

This is a permutation, sorted along each residue modulo3. Therefore EVERY
pass whose gap is divisible by3 fixes the array exactly, including after
any number, order or repetition of such passes. Its original inversion
count and squared displacement energy are exactly

    Inv(x)=3m(m-1)/2=N(N-3)/6 >=N²/12,
    Q(x)=m(m-1)(3m-1)=Theta(N³).                     (DR2)

For the inversion formula, each of the three pairs of residue colors
contributes binom(m,2). For the energy, sum
[r(m-1)-2j]² over the displayed rectangle. There is no maximization of
separate ranks or resampling of a current input.

Consider a random word of L prefix passes followed by the actual gap1.
Let E be the event that EVERY prefix gap is divisible by3. On E, the
whole paid prefix leaves this SAME original x unchanged. The real final
insertion then pays precisely Inv(x) successful shifts. Consequently,
for every real p>=1 and TOTAL=W+C+scans,

    ||TOTAL(w,x)||_p >= (N²/12) Pr(E)^(1/p).           (DR3)

All comparisons and prior scans are additional nonnegative costs. They
are not replaced by an imagined free acquisition phase.

## DR2. Sharp polynomial event probability for the strict narrow law

Use exactly the existing SN production constants K=2^16,H=2^272 and
h_next=floor(beta*h), beta=K/(K+1), with odd gaps uniform in
[h,h+floor(h/K)). The number L of high passes is deterministic.

Let M_h be the number of odd candidates and D_h the number divisible by3.
Divisibility repeats with period3 in the ordered odd list, so

    |3D_h-M_h|<=2, M_h>=h/(4K),
    1-12K/h <= 3D_h/M_h <= 1+12K/h.                 (DR4)

Every h>=H makes 12K/h<1/2. The gaps are independent under the actual
SN law, hence Pr(E)=product_j D_(h_j)/M_(h_j). The exact cooling inequality
h_(j+1)<=beta h_j and last entry h_(L-1)>=H imply

    sum_(j<L) 1/h_j <= (K+1)/H.

Using log(1-z)>=-2z for0<=z<=1/2 and log(1+z)<=z gives

    exp(-24K(K+1)/H) 3^(-L) <= Pr(E)
        <= exp(12K(K+1)/H) 3^(-L).                  (DR5)

This retains the actual narrow counts; replacing the weights by an exact
1/3 at every finite stage would be incorrect.

Integer floors do not alter the exponent. Iteration of
beta*h-1 <= h_next <= beta*h yields, when h0>=H,

    log((h0+K+1)/(H+K+1))/a < L <= log(h0/H)/a+1,
    a=log(1+1/K), h0=floor((N-1)/2).                (DR6)

Thus L=log N/a+O(1), where the constants depend only on the fixed SN
parameters. Along N divisible by3,

    Pr(E)=Theta(N^(-gamma)),
    gamma=log3/log(1+1/K)=71999.2042549006... .        (DR7)

The exact inequalities (K+1)^71999<3K^71999 and
(K+1)^72000>3K^72000 certify71999<gamma<72000 without floating-point
rounding deciding the integer boundary.

## DR3. Certain stronger moment conclusions are false for this SAME law

DR3/7 imply, for each fixed p>=1 on the explicitly specified originals,

    E_WORD TOTAL(w,x)^p >= c_p N^(2p-gamma).          (DR8)

For every fixed p>gamma this is NOT O((N log N)^p). In particular the
72000th TOTAL moment cannot have the NlogN scale for the unchanged SN
law. This is the first integer order excluded by THIS event, not a claim
that all lower orders satisfy such a bound or that it is the true sharp
moment threshold.

Likewise at the checkpoint immediately before final1, E preserves Q(x),
so E Q_exit^s >= c_s N^(3s-gamma). For fixed s>gamma/2 it is impossible
to maintain E Q_exit^s <= C_s N^s H^(2s). In particular s36000 is excluded
for the unchanged law. The established small-order bounds (and the
different fixed word selected for INPUT14th moments) are unaffected.

This is a WORD-risk assertion on one fixed original per N. It does not
transfer to uniform-INPUT moments of an offline selected word, and does
not prove every word in the support is bad. A fixed word can avoid E.

## DR4. General moment/scan tradeoff for persistent-divisor laws

More generally suppose an input-independent distribution has a fixed
number L of prefix passes followed by gap1, and on every history within
E its next-gap conditional probability of divisibility by3 is at least
0<rho<1. Independence is unnecessary: the chain rule gives Pr(E)>=rho^L.
Let lambda=log(1/rho)>0. Then

    ||TOTAL(w,x)||_p >= (N²/12) exp(-lambda L/p).      (DR9)

Suppose also E scans>=a N L for an absolute a>0. This holds pointwise
if every prefix gap<= (1-a)N; the narrow SN law allows a=1/3. The weaker
mean scan condition is sufficient. Since Lp dominates the mean,

    ||TOTAL(w,x)||_p
       >= max{a N L, (N²/12) exp(-lambda L/p)}.      (DR10)

Optimizing this lower over EVERY L>=0 yields

    ||TOTAL(w,x)||_p >= c_(a,rho) N p log(1+N/p),
        N divisible by3, p>=1.                      (DR11)

Here is an elementary proof avoiding a continuous-optimization assumption.
Put u=N/p,t=L/p and divide DR10 by Np. For u>=1, if
t>=log(1+u)/(2lambda), the scan term suffices. Otherwise the second term
is at least u/[12sqrt(1+u)], which is at least a positive absolute multiple
of log(1+u). For0<u<1, split at t=u: either the scan term is at least au,
or the second is at least u exp(-lambda)/12. Use log(1+u)<=u.
These two cases prove DR11 with a constant depending only on a,rho.

Equivalently, a putative bound ||TOTAL||_p<=C N log N requires

    L >= (p/lambda) log(N/(12 C log N))              (DR12)

whenever the logarithm is positive. In ranges p<=N^(1-epsilon), DR11 is
Omega_epsilon(p N log N). Thus the extra order-p risk payment is real
for this broad class of laws; it cannot universally be removed just by
improving the scalar moment induction or retuning its constant A.

The hypothesis is substantive. A law imposing a guaranteed gap coprime
to3 can destroy E and evade this theorem. The theorem neither excludes
such a construction nor establishes that it controls every OTHER divisor
atom, actual prefix cost or rank/residue interaction. No unrestricted
deterministic lower follows from DR11 alone.

## DR5. Verification and next proof obligation

The independent verifier executes595 literal divisible-gap passes and36
complete ordinary histories, checks1253 exact candidate-count identities
and12 rational product laws, and checks624837 production-temperature
steps at actual H and K. It also verifies the exact integer inequalities
bracketing gamma. All pass. The production checks manipulate schedules
and counts only; no astronomical input arrays are claimed to be executed.

The asymptotic probability, moment obstruction and scan tradeoff are
analytic consequences DR1--12, not extrapolations from these tests.
The previous high-order construction already changes its cooling law
and pays for its additional passes; it is not contradicted here.

The next global construction must either control retained-divisor events
by a new input-independent choice rule while paying its complete history,
or use a proof that does not require uniformly high WORD moments of this
law. The all-schedule deterministic matching goal remains unresolved.
