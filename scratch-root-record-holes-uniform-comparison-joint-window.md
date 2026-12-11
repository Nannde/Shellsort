# Actual acquisition pays the whole comparison record boundary once

2026-10-15. Root alone. Extends442 from moves to comparisons and
SAME-input weighted joint objectives, using actual retained-semigroup
acquisition. Reuses196's exact comparison record identity,430's
record cutoff idea,431's pointwise canonical deletion and442's move
window. These ingredients and basic insertion/semigroup arguments
are credited; no priority claim. Not Lean-verified. This is a uniform
transfer theorem, not a solved matching asymptotic bound.

## Actual records, including roots and passes with g>=N

Let S be a cofinite positive additive semigroup, and x an ordinary
S-sorted N-input. Let Q=(g_1,...,g_t) be a finite word. Write S_0=S,
S_j=<S_(j-1),g_j>. We first require the algebraically reduced condition
g_j notin S_(j-1) for EVERY pass. Order is otherwise arbitrary. It
need not end1 or finish sorting. Preservation guarantees that the
actual entry to pass j holds ALL of S_(j-1).

R_j counts every strict prefix-MIN record of every nonempty g_j-chain
BEFORE that actual pass, including chain roots. Standard insertion
gives, exactly and pointwise,

    C_Q(x)=W_Q(x)+tN-R_Q(x),    R_Q=sum_j R_j.       (1)

For g>=N there are N singleton chains, R_j=N and W_j=C_j=0,
so(1) still holds. This R includes roots;196's boundary-reaching
moving insertions omit roots and use scan baseline sum(N-g)_+.
The conventions agree. R is not zero and C is not W plus scans.

## Charge records to genuinely newly held holes

At pass j let m_j>=2 be the LEAST positive integer with m_j*g_j
in S_(j-1), and put p_j=m_j*g_j. Cofiniteness guarantees existence;
m_j>=2 follows from reduction. Any position i>=p_j has a smaller
key at i-p_j in its SAME g_j-chain, by actual retained p_j-order.
It therefore cannot be a prefix-MIN record. Hence

    R_j<=min(N,p_j)<=p_j.                           (2)

Every k*g_j,1<=k<m_j, was a hole immediately before this pass and
is retained immediately afterward. Let A(T)=sum_(h notin T)h and
Delta_j=A(S_(j-1))-A(S_j). These newly acquired multiples give

    Delta_j>=g_j*m_j*(m_j-1)/2,
    p_j<=2 Delta_j.                                 (3)

The second inequality uses m_j>=2; it does not replace a minimum
return by an arbitrary generator or count initial holes repeatedly.
Across the SAME actual word the Delta_j telescope. Thus

    0<=R_Q(x)<=P_Q:=sum_j p_j
       <=2[A(S)-A(S_t)]<=2A(S),                     (4)
    W_Q+tN-P_Q<=C_Q<=W_Q+tN.

The coefficient2 in the coarse record bound cannot be lowered
uniformly: S=<2,3>,Q=(1),x=(1,0),N2 has A(S)=1,S_t allpositive,
and R_Q=2. This does not claim that the later spectral error3A is
sharp. It is actual PREFIX-record control, not a new bound on the
whole move occupation or the cost of acquiring the INITIAL S.

Retained passes must first be deleted. A repeated retained gap adds
records without releasing holes. For example Q=(1 repeated t) on
sorted inputs has R=t, and the raw comparison spectral deficit is
t. This explains442's raw-word counterexample; it is not a conflict
with(4). Canonical deletion leaves the actual output and moves
unchanged and removes the exact inert comparison scan, by196/431.

## Uniform finite windows for comparisons and SAME-input joint cost

For a fixed reduced Q, let rho_Q be430's move cycle price.442 proves
at EVERY n>=1, B_W,Q(n)<=n*rho_Q<=B_W,Q(n)+A(S).
Let alpha,beta>=0 and define

    B_(alpha,beta),Q(n)=max_(x in FixS,n)[alpha W_Q(x)+beta C_Q(x)],
    pi_(alpha,beta),Q=(alpha+beta)rho_Q+beta*t.

The finite maximum is of the JOINT cost on ONE input. It is not a
weighted sum of independently attained move/comparison maxima.
Using(1)/(4), the upper holds on every input; for the lower take a
finite move-maximizing input, which exists. Therefore

    B_(alpha,beta),Q(n)<=n*pi_(alpha,beta),Q
       <=B_(alpha,beta),Q(n)+(alpha+beta)A(S)+beta*P_Q
       <=B_(alpha,beta),Q(n)+(alpha+beta)A(S)
                                 +2beta[A(S)-A(S_t)].        (5)

No word-length, critical-period, rank-state-count or spatial core
margin appears in the final error. Comparisons alone give

    B_C,Q(n)<=n(rho_Q+t)<=B_C,Q(n)+3A(S).             (6)

Moves alone recover442. For W+C the uniform error is4A(S) and the
price is2rho_Q+t. Thus the actual comparison clock is now paid
without assuming that any output law is uniform on a retained image.
For ANY probability law on the retained entries, including an actual
law inherited from an original-input prefix, (1)/(4) also give
E W+tN-P_Q<=E C<=E W+tN. This expectation identity does NOT bound
E W, declare the initial prefix free or establish average TOTAL
NlogN. Cofinite S depending on N requires the displayed A(S) to be
paid; it cannot be hidden in asymptotic O(1).

If S contains1 the input is already sorted and the empty word gives
all objectives zero. Otherwise, for n>=2,431 reduces every finite conditional sorting word to an
algebraically reduced word ending1, valid on this entrance at ALL
lengths. For a nonnegative joint objective such deletion cannot
increase its pointwise cost. The finite canonical alphabet makes
both minima attained. The SAME error bound holds for every word,
so minimizing(5) proves

    OPT_(alpha,beta),S(n)<=n*min_Q pi_(alpha,beta),Q
       <=OPT_(alpha,beta),S(n)+(alpha+3beta)A(S).     (7)

Comparisons give OPT_C,S(n)<=n*nu_S<=OPT_C,S(n)+3A(S).
No nonuniform limit/min exchange is used. No actual finite maximum
is obtained by samples: the helper explicitly requires an ALL-entry
bound, and its lower price needs the true finite maximum or a witness.

## A scan-count-free original comparison reverse bridge

For S=<q,q+1>,q>=2, put c_q=q(q-1),
A_q=q(q-1)(q^2-1)/6 as in442 and choose

    n_q^C=3A_q+2c_q=Theta(q^4).

Restrict an ORIGINAL comparison-optimal word at that size to FixS,
then apply the pointwise canonical deletion ONLY on this class.
Its finite comparison maximum is <=T_C(n_q^C); it ends1 and is an
all-length conditional sorter. Apply(6) directly, with no separate
pass-count estimate, Pratt preliminary bound or free acquisition:

    T_C(q)/q<=nu(q)
       <=[T_C(n_q^C)+3A_q]/n_q^C
        <T_C(n_q^C)/n_q^C+1,  EVERY q>=2.           (8)

The lower is432's original q-block bridge. The matching forward
construction at original size q is441's vacuous q/q+1 entrance.
This strengthens442's factor3 comparison reverse to factor1 with a
different polynomial window. It does not estimate the still unknown
nu(q) or T_C. The weighted joint version uses error(alpha+3beta)A_q
and the SAME-source joint maximum, never separate worst sources.

## Research boundary

This closes a missing comparison-boundary transfer for the finite
actual whole-word interface. Hole mass pays record loss, not successful
move occupation; it does NOT supply the missing Green/Carleson
uniform price, whole-tail regeneration or a new optimal schedule.
The original worst-comparison NlogN branch remains excluded by164's
audited Poonen baseline. Matching worst moves/comparisons and the
secondary original-uniform-INPUT expected TOTAL question stay OPEN.
Sparse/full macro WORD randomness is separate. New diagnostic samples
tmp-root-full-macro-inputword-443.cpp/.exe concern independent uniform
INPUT and WORD, are unregistered and prove no asymptotic claim.

Independent new verifier:247 exact reduced-word arithmetic certificates,
958 disjoint acquisition steps,407902 complete small ordinary whole
histories,1890843 actual record-site cutoffs,180 larger explicitly
diagnostic histories,1296 finite SAME-path weighted spectral windows
on37274 independent raw rank-DP states,63 raw-DP versus complete ordinary
maxima checks,332 ALL-canonical-word reductions,60 ALL-word conditional
joint optimum windows,1001 parameter size checks and5 raw-repeat
counterchecks. All passed. The proof is the cutoff(2), disjoint actual
acquisition(3)/(4), and442's proven uniform move window; it does not
extrapolate the finite tests. No frozen earlier driver was run/modified.
