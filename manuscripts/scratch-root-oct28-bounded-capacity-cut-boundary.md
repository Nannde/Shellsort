# Fixed insertion capacity does not remove the linear-cut obstruction

2026-10-28. Extension of FC/AB to ordinary complete insertion passes that
need not be matching. This is a method boundary, not a new unrestricted
Shellsort lower. Classical Poonen and OLD HC2--3 remain explicit inputs.

Fix N>=2 and integer K>=1. For a prefix semigroup S containing all
distances>=N, put

    kappa_S(g)=#{r>=1:rg<N and rg notin S},
    A_K(S)={1<=g<N:g notin S, kappa_S(g)<=K}.

OLD HC2--3 proves kappa is EXACTLY the maximum number of successful
exchanges made by ONE insertion key over all actual outputs of that
fixed prefix. Its attaining input is a topological rank assignment
fixed by the entire prefix. This is not the number of all moves of a
numeric key across future insertions, nor an independent-sum attainment.

## BK1. Exact support feasibility and the actual class

Consider fixed sorting words for which every insertion episode in every
pass, on EVERY original input, has at most K successful shifts. After
removing inert requests, these are exactly the acquisition words whose
request g belongs to A_K(S) at every actual prefix checkpoint.

Given a proposed support A, repeatedly execute any g in A intersect A_K(S)
and replace S by its FULL additive closure S+<g>. For K>1 the shortcut
S union(g+S) need not be closed and must NOT be used. If a request becomes
held, it is skipped. Otherwise kappa only decreases under enlargement
of S, so previously available requests remain available.

The same monotone induction as FC proves that terminal S_A is unique,
independent of choice order, and contains every reachable closure. If
it lacks1, A_K(S_A) is a nonempty failed cut disjoint from A. Nonemptiness
follows because the largest missing distance has capacity1.

Conversely every legal capacity-K sorting word must hit A_K(T) for every
proper semigroup T containing the vacuous tail: at its first request g
outside T, the actual preceding closure S is contained in T, so
kappa_T(g)<=kappa_S(g)<=K. Thus

    A is feasible iff A hits A_K(T) for EVERY such T.       BK1

The minimum scan bill I_(N,K) is EXACTLY the associated integer weighted
hitting-set optimum, with price N-g. Positivity and saturation give both
directions as in FC. This proves completeness of the support conditions
for this larger class, not for words of unbounded insertion capacity.

## BK2. The relaxed cost is still only logarithmic for every fixed K

Let L_(N,K) be the same program with fractional variables. Since
FG(S)=A_1(S) is contained in A_K(S), AB's harmonic weights

    z_g=min(1,24/g)

remain feasible for EVERY cut and every K, so L_(N,K)<=24N H_(N-1).

There is also a useful exact geometric lower. Set q=K+1 and, for each
integer j>=0 with q^(j+1)<=N, take T_j={0} union[q^(j+1),infinity).
At its entry, kappa_(T_j)(g)=floor((q^(j+1)-1)/g). Consequently

    A_K(T_j)={q^j,...,q^(j+1)-1}.

These cuts have disjoint supports. Giving the jth cut weight
N-q^(j+1)+1 respects every gap's scan price. With J=floor(log_q N),

    L_(N,K)>=J(N+1)-q(q^J-1)/(q-1).                   BK2

For each FIXED K this lower is Theta_K(NlogN), and hence

    L_(N,K)=Theta_K(NlogN).                           BK3

BK2 remains a valid formula when K grows with N, but BK3's uniformity
is NOT asserted in that regime. For example K>=N-1 permits direct gap1,
with integer and fractional optimum N-1.

## BK3. Actual cost and integer gap

In a capacity-K word, W(x)<=K B, since there are exactly B insertion
episodes. Standard complete insertion gives C(x)<=W(x)+B<=(K+1)B
and TOTAL(x)<=2(K+1)B on every same input. Applying the classical
unrestricted Poonen comparison lower to that word gives

    I_(N,K)>= c N(logN/loglogN)^2/(K+1)               BK4

for an absolute positive c and all sufficiently large N. This is the
OLD HC12 transfer, not a new lower theorem. Matching Pratt belongs to
every class K>=1 and supplies I_(N,K)=O(Nlog^2N).

For each fixed K, BK3--4 therefore imply a diverging integer gap:

    I_(N,K)/L_(N,K)
       >=Omega(logN/((K+1)(loglogN)^2)).              BK5

No nonnegative linear combination of these COMPLETE capacity cuts can
certify super-NlogN scan cost for fixed K. Merely increasing a universal
per-insertion cap from1 to another constant does not cure the relaxation.
This does not rule out nonlinear/chronological bounds, large K, or a
word whose rare long insertions have a small joint actual-input fee.

In particular, if a putative all-input constructor has scans O(NlogN)
and uses a universal bound K_N on every insertion, BK4 forces
K_N+1=Omega(logN/(loglogN)^2). This condition does not say that every
input or every pass realizes that capacity, and independent maxima
cannot be added as actual moves. Such joint utilization remains central
to the original objective.

## BK4. Executed scope

verify_root_oct28_bounded_capacity_cuts.py independently compares
saturation with full reachable-state enumeration for2040 allowed-support
cases, N2..9 and K1,2,3,5. It checks failure cuts and the harmonic cover,
computes32 exact finite integer scan optima, and verifies82 geometric
dual cuts at sizes through1024 and K up to9. The saved JSON is PASS.
No old verifier is imported. These finite checks validate the scope and
FULL closure update, not Poonen's asymptotic premise.

The primary task remains ACTIVE/OPEN. This result rules out a specific
linear-certificate escape and states where a construction would have
to leave uniform small-capacity accounting; it is not a substitute for
the requested all-word optimal moves/comparisons/scans theorem.
