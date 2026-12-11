# A logarithmic simultaneous drop in the dyadic-minimum potential

2026-10-28. All-size method boundary on genuinely reachable matching
prefixes. This does NOT refute an Omega(N log^2 N) scan lower for arbitrary
universally matching words, and does NOT improve a sorting upper bound.
It rules out one natural constant-per-acquisition potential proof of that
lower. The main all-schedule optimum remains unresolved.

Old inputs reused: HC1--3's exact prefix image and universal matching
criterion, and MR's same-endpoint recursive2/3 compiler. No new claim is
made for either result or for numerical-semigroup terminology.

## DM1. Potential and exact endpoint scales

Let S be a numerical semigroup containing every integer at least N and
let J=ceil(log_2 N). For 0<=v<J define

    t_v(S)=min{q positive odd: 2^v q in S},
    Phi_N(S)=sum_(v=0)^(J-1) ln t_v(S).

Also set t_J=1. These are finite because all distances >=N are held.
Doubling gives t_(v+1)<=t_v. From the initial vacuous semigroup
S0={0} union [N,infinity), t_v is the least odd integer >=N/2^v.
Since N/2^v<=t_v<N/2^v+2, summing logarithms gives

    Phi_N(S0)=(ln N)^2/(2 ln2)+O(ln N).              DM1

When1 is acquired, every t_v=1 and Phi_N=0. Thus a constant upper on
each legal acquisition's potential drop would prove Omega(log^2 N)
passes. The following shows that such a constant does not exist.

## DM2. A true universal upper for one acquisition

Let g be fundamental: g notin S, while2g,3g belong to S. Then
T=S union(g+S). In particular2T and3T are subsets of S. Consequently

    t_j(T)<=t_j(S)<=3 t_j(T),
    t_j(T)>=t_(j+1)(S).                              DM2

The first upper inequality follows by tripling an odd minimizer in T;
the second follows by doubling it. Put v=nu_2(g), q=g/2^v. For j<v,
any new element g+s of valuation j has s of that same valuation and
g+s>s. It therefore cannot improve the old minimum: t_j(T)=t_j(S).
Telescoping the remaining ratios using DM2 yields

    0 <= Phi_N(S)-Phi_N(T)
      <= ln t_v(S) <= ln(3q),
    Phi_N(S)-Phi_N(T) <= (J-v)ln3.                  DM3

The last parent bound uses3g in S. For a complete universally matching
word, after removing inert requests, this supplies the valid aggregate
necessary condition

    sum_executed_g ln(3*oddpart(g)) >= Phi_N(S0).     DM4

This is a logarithmic odd-part budget, not a log-squared pass lower:
an individual summand can already be of order log N. The coarser bound
from DM3 is O(log N) per step; the next family shows that scale is sharp.

## DM3. Explicit all-size family with an Omega(log N) one-step drop

Fix integer k>=10 and put

    g=3^k, N=3*4^k+1,
    a_j=4^j3^(k-j), h_j=a_j-g,  2<=j<=k,
    S=<2g,3g,h_2,...,h_k> union [N,infinity).

All listed generators are positive. We have h_2=7g/9<g, whereas
h_3=37g/27>g and h_j increases with j. Thus the ONLY generator below g
is h_2; g is not its integer multiple. No sum with two copies of h_2
can equal g, and every other generator exceeds g. Hence g notin S.
Its parents2g,3g are explicitly held, so it is a genuine fundamental
acquisition. Let T=S+<g>. Each a_j=g+h_j belongs to T.

For EVERY j with8<=j<=k-2 we claim

    2^(2j)t_(2j)(S) >= (5/3)a_j,
    2^(2j)t_(2j)(T) <= a_j.                         DM5

The second inequality follows from a_j's exact valuation2j. For the
first, suppose a positive y in S has exact valuation2j and y<(5/3)a_j.
This y is below N. Since a_j/g=(4/3)^j>9 for j>=8,

    h_(j+2)=(16/9)a_j-g > (5/3)a_j.

All higher-index generators are larger still. They cannot occur in a
nonnegative representation of y. The remaining generators, including
2g and3g, are all divisible by3^(k-j-1). Therefore y has the form

    y=2^(2j)*3^(k-j-1)*d=(d/3)a_j

with d positive odd. The strict upper bound permits only d=1 or d=3.
Moreover h_(j+1)=(4/3)a_j-g>a_j, so it cannot occur in either case.
All remaining generators are now divisible by3^(k-j), excluding d=1.

For d=3, y=a_j. Reduce its proposed representation modulo3^(k-j+1).
All available generators except h_j are divisible by this modulus;
h_j and a_j have the same nonzero residue after division by3^(k-j).
Thus the coefficient of h_j is1 modulo3. Since h_j>a_j/2, that
coefficient must be exactly1. The remaining generators would represent
a_j-h_j=g, which was proved missing. This excludes d=3 and proves DM5.

There are k-9 distinct layers in DM5. All other minima can only decrease.
Thus, on this ONE reachable transition,

    Phi_N(S)-Phi_N(T) >= (k-9)ln(5/3)=Omega(log N).   DM6

For an arbitrary larger array length N, choose the largest k with
3*4^k+1<=N, use the same finite generators, and put the vacuous tail at
this actual N. All y considered in the proof are below3*4^k+1, so the
argument is unchanged. Since k=Theta(log N), DM6 holds with uniform
constants for every sufficiently large N.

Together DM3 and DM6 show that the supremum one-step drop over legal
states has order log N for all sufficiently large N.
In particular it cannot be charged to a uniform constant per actual
pass. The exact finite ratios observed below are stronger than DM6,
but no unproved closed formula for those ratios is used.

## DM4. The entry is actually acquired, and its fees remain paid

This is not a relaxed, unreachable semigroup. A direct construction is
to request the finite target list2g,3g,h_2,...,h_k, compiling each by
the existing recursive2/3 acquisition and skipping already held requests.
Every helper is a positive multiple of its target, so belongs to the
specified final S. Each macro ends with its target held; hence the final
closure is EXACTLY S. Since g notin S, no helper can have executed g.
Every prefix pass is truly matching on every original input by HC3.

This fixed prefix depends only on k,N. Let its computed gap word be P.
Its exact scan bill is B_P=sum_(h in P)(N-h), and for every original x,

    W(P,x)<=N|P|/2,
    B_P<=C(P,x)<=(3/2)B_P,
    TOTAL(P,x)<=3B_P.                               DM7

For a simple explicit size bound, each of the k+1 targets contributes
at most(1+log_2 N)(1+log_3 N) recursive smooth multiples. Therefore
|P|=O(k^3), B_P=O(Nk^3). This bound is deliberately coarse and does not
assert that the prefix is competitive. The target pass then pays its
additional N-g scans. If a complete sorting word is required, append a
recursive matching acquisition of1; its O(log^2 N) helpers are also paid.
No source-specific initialization, free ordering, or INPUT/WORD random
quantifier is used in the analytic construction.

DM6 therefore invalidates the proposed LOCAL charge even on actual
universal-matching histories. It does NOT invalidate an amortized proof
that charges this drop against the earlier acquisition of the h_j.
It also does not give a low-cost complete schedule or compare optimized
scan minima. That chronological acquisition credit is still the missing
part if this potential is to help settle the unrestricted problem.

## DM5. Executed independent audit

Run python verify_root_oct28_dyadic_minimum_drop.py.
The checker imports no frozen verifier. It checks exact rational versions
of DM2--3 on7397 transitions of1786 reachable states at N2..16. It builds
the family for k2..10, tests all dyadic minima by integer membership, and
compiles real fixed prefixes with exactly the stated closures. For k2..5,
12 ordinary/binary input histories execute213 actual matching passes;
all prefix and target moves, comparisons and scans are retained.

At k10,N3145729,g59049, the exact ratio exp(Phi(S)-Phi(T)) is5764801/2187.
The actual compiled prefix has59 passes and124231937 scans; the target
adds3086680 scans. At this largest size only exact arithmetic/prefix
generation was run, NOT a literal array history. The JSON distinguishes
the cases. All assertions report PASS.

The proof of unbounded drop is DM3--6, not an extrapolation from this
table. No Omega(Nlog^2 N) lower, improved upper, or completion of the
main research objective is claimed.

## DC1. The known simultaneous drop yields a growing actual completion saving

This is a new completion comparison using OLD DM3--6. The shared prefix
acquisition identities and O(Nlog^2N) bound are already proved in
`scratch-root-oct28-shared-companion-acquisition.md` (SC); they are not
claimed again as new here. The exact-prefix lower and tower counterexample
in `scratch-root-oct28-companion-mandatory-doubles.md` (MD) also remain inputs.

For any actual held semigroup S with vacuous tail, let t_v(S) be DM1's
least odd quotient at valuation v, and p_v=min{p:3^p>=t_v(S)}. There is
a fixed, genuinely matching completion with exact scan price

    Psi_N(S)=sum_(0<=v<ceil(log_2 N))
                  [p_v N-2^v(3^p_v-1)/2].             (DC1)

Explicitly process v from high to low and, at column v, execute
2^v3^(p_v-1),...,2^v3,2^v. Before that column, gap2^(v+1) is genuinely
held (or vacuous at the top), so every double parent is held. The first
triple2^v3^p_v follows from the original held2^v t_v by adding a
nonnegative multiple of2^(v+1); both odd quotients have the same parity.
Subsequent triples are preceding requests. Higher-valuation acquisitions
cannot lower a lower-valuation minimum: a new sum of that lower valuation
must already have a positive summand of that valuation, no larger than the
sum. Thus each column still has its original t_v when it begins. Every
listed gap is legal and active; p_v=0 means an empty column. The final gap1
sorts, and all real prefix and completion scans are counted.

DC1 is an attainable upper, NOT an optimality assertion for arbitrary S.
The held16 conditional saving found elsewhere already rules out such a
general optimality claim. Since enlargement of S can only decrease each
t_v, it can only delete top requests from each column, making Psi_N
monotone nonincreasing under acquisition.

Use the OLD DM family N=3*4^k+1, g=3^k, and its exact companion entry S.
Put T=S+<g>. For every8<=j<=k-2, DM5 proves

    t_(2j)(S)>3^(k-j),  t_(2j)(T)<=3^(k-j).

Hence the old column includes the REAL gap a_j=4^j3^(k-j), whereas the
new column omits it. Other columns cannot become more expensive. Since
a_j<4^k<N/3, each of these k-9 omissions saves more than2N/3 scans.
Executing g itself costs N-g. Therefore, for k>=10,

    Psi_N(S)-[(N-g)+Psi_N(T)]
       >=(2N/3)(k-9)-(N-g).                          (DC2)

For all sufficiently large k this is Omega(Nk)=Omega(NlogN). This is
a growing conditional scan saving of one actual matching intervention
followed by a real complete suffix, not merely a logarithmic potential
drop. The two full words P+columns(S) and P+g+columns(T) use the SAME
original-input-independent, genuinely executed prefix P. Its scans cancel
in their exact comparison but remain present in both complete bills.

Take P directly from OLD SC's existing generator, stopping at its recorded
prefix_end. SC proves its closure is exactly S, every parent is paid, and
its first seed already costs Theta(Nk^2). Both complete words remain at
that square-log scan scale. Thus DC2 does not improve Pratt's asymptotic
upper, or even claim a lower absolute bill than Pratt. It shows that
growing multi-valuation sharing can translate to a real suffix saving,
while the acquisition price is still the decisive unresolved term.

MD proves EVERY matching exact-S acquisition pays more than N(k-1) scans.
That unavoidable order is already comparable to DC2's saving. The known
optimal prefix cost remains between Omega(Nk) and O(Nk^2); neither the
old prefix construction nor this new suffix comparison closes that gap.

The updated verifier reuses SC's existing generator and independently
checks its actual closure before each compared suffix. It verifies the
new column prerequisites and exact scan prices, checks DC2 at the certified
levels, and executes BOTH fully paid sorting words on the same ordinary
inputs at small k. Large symbolic cases are labelled as arithmetic-only.
