# Spreading gaps to cell midpoints still admits a common grid resonance

2026-10-14. Root working alone. Analytic actual movement lower, not
Lean-verified. Standard lcm/binomial estimates are classical; no
priority claim. This rejects a whole deterministic spread architecture,
not every input-independent word or the final optimal complexity.

## The spread support and its cost model

For integers K>=8 and even J>=4 set R=2^K and N=R^J. At scale
h=R^k, k=1,...,J-2, divide the band[h,2h) into2k integer cells:

    lo_(k,r)=h+floor(rh/(2k)),
    hi_(k,r)=h+floor((r+1)h/(2k)), r=0,...,2k-1.

Take the integer midpoint

    g_(k,r)=floor((lo_(k,r)+hi_(k,r)-1)/2).              (1)

The support S consists of these gaps and1. Each cell is nonempty,
all its chosen gaps are distinct, different bands are disjoint, and
all gaps<=N/2. Thus |S|=1+(J-2)(J-1). A once-per-gap word has
deterministic scan baseline Theta(NJ^2). Complete legal words with
this support may execute it in ANY fixed order or repeat gaps.

Putting one gap in each cell spreads the support across the whole
band. This differs from the narrow clusters rejected in374, but still
has exploitable arithmetic structure. No all-input upper follows from
the even spread or from any small-instance observed costs.

## Exact rounding error and one shared denominator

Let j=J/2, d=R^j=sqrt(N). All support gaps>=d lie precisely in the
bands k>=j. At those bands define the ideal rational center

Here R^k>=8k for every k>=1, so even the first cell midpoint is
strictly larger than R^k. No larger supported gap has zero allowance.

    a_(k,r)=R^k [1+(2r+1)/(4k)].

Direct use of the two floor errors in(1) gives

    0 < a_(k,r)-g_(k,r) < 2.                           (2)

To see the strict upper, write both cell floors as their real values
minus errors in[0,1). Their sum minus1 is an integer, so dividing by2
and flooring incurs only0 or1/2 extra error. The total center error
is (e_1+e_2+1)/2 plus that extra error, strictly less than2.

Set

    t=4 lcm{j,j+1,...,J-2}.                            (3)

For EVERY larger gap's ideal center, t a_(k,r)/d is an integer:
R^k/d is integral and4k divides t. The SAME t consequently obeys

    ||t g_(k,r)/d|| <= t |g_(k,r)-a_(k,r)|/d < 2t/d.   (4)

The centers' common rational denominators survive the whole-band
spread, while rounding contributes a uniformly bounded phase error.
We have not selected different characters for different scales.

## Elementary lcm growth bound, with the small cases paid

Write M(n)=lcm(1,...,n). For n>=3 set m=ceil(n/2). The ratio
M(n)/M(m) is squarefree: an interval from m to n contains at most
one new power of any prime. If its prime p has new power q=p^a>m,
Legendre's valuation formula for binom(n,floor(n/2)) has a term
floor(n/q)-floor(m/q)-floor((n-m)/q)=1. All its other terms are
nonnegative. Therefore the entire ratio divides that binomial, and

    M(n)<=2^n M(ceil(n/2)).

Induction gives M(n)<=8^n. Indeed n+3ceil(n/2)<=3n for n>=3,
and n=1,2 are checked directly. This conservative classical estimate
is enough; no prime number theorem or unverified asymptotic is needed.

Formula(3) thus supplies

    t<=4 M(J-2)<=2^(3J-4),
    d/t>=2^[(K/2-3)J+4]>=2^(J+4)>=256.                 (5)

The orbit length d/gcd(t,d)>=d/t is at least16. Set

    T=floor(d/(2t)).                                    (6)

Then T>=32, T>=d/(4t), and dT<=N. Inequalities(4)-(6) ensure
T||tg/d||<1 at EVERY larger supported gap. Such a gap is>=d+1,
so its allowance c_g=floor((g-1)/d)>=1. The actual integer triangle
drop is <=ceil(T||tg/d||)<=1<=c_g.

## A literal finite source and actual whole-word lower

Use the one periodic integer triangle with character t:

    F_r=floor[T min(tr mod d,d-tr mod d)/d],
    v_r=dF_r-sum_s F_s, X_i=i+v_(i mod d), 0<=i<N.

All keys are distinct since their numeric residue map is a common
shift. Rank-compress ONCE. The resulting ordinary input x is initially
sorted at ALL gaps in E={g in S:g>=d}. Section370's DIRECT finite
pair count applies (orbit>=16, T>=32, dT<=N), independently of its
box-product method for finding a character, and gives Inv>=NdT/8192.

Classical preservation keeps all these larger orders held through
every complete pass. Large passes make zero successful shifts while
paying their comparisons; every active early/small/late shift has
gap<=d-1. Section372's same-input payment proves, for ANY fixed legal
ordering or repetitions of this support,

    W_Q(x)>=NdT/[8192(2d-3)]>NT/16384
           >=N^(3/2)/(65536t)
           >=N^(3/2-3/K)/4096.                         (7)

For K>=8 this is at least N^(9/8)/4096, excluding a uniform NlogN
movement bound across any family of such supports at growing lengths.
Adding arbitrary gaps<=d-1 leaves the proof valid. New larger gaps
may destroy the shared grid admission and must be included in E.

On the scan-critical subsequence K=2^s, s>=3, take J=R^2/K and
N=2^(R^2), so J=Theta(log N/log log N). Scans have the Poonen order
Theta(N(log N/log log N)^2), but the whole word has

    worst moves Omega(N^(3/2-o(1))).                   (8)

This excludes the midpoint architecture as a candidate for either
NlogN moves or the scan-order comparison upper. It does not reject
irregular choices inside those cells, where the uniformly bounded
rounding error relative to the rational centers is absent. Such a
support needs separate actual source and upper analysis.

## A reusable rational-grid admission test

For any ENTIRE support S, choose integers d,t>=1 with d>=16 and
orbit d/gcd(t,d)>=16, integer T>=32 with dT<=N. Suppose for EACH
g in S with g>=d+1 there is a rational ideal a_g such that

    t a_g/d is integral,
    |g-a_g|<=epsilon,
    T t epsilon<=d.                                   (9)

Then ceil(T||tg/d||)<=1<=floor((g-1)/d), so the same literal finite
triangle is sorted at ALL larger gaps. A supported g=d is exactly
phase zero. The actual word has the first lower in(7) regardless of
order and repetitions. This is an explicit-character application of
370/372, extending374's correlated-source test to rational grids.
It has no implied claim of exact triangle optimization or arbitrary
source maximality. Large denominators or large cell jitter may make
the conditions fail; failure supplies no actual cost upper.

## Bounded experiments and the secondary direction

The preceding unregistered spread-band laboratory ran126 literal
complete histories (21 words, six inputs each) through N=1048576.
It compares narrow clusters, exact cell midpoints and seeded integer
choices inside the same cells. Reported costs are exact for those
inputs, not maxima over all inputs or expectation estimates. A
separate character search covers finitely many periods<=2048 and
maximizes only its conservative Lipschitz admission; it is no global
cost oracle and no certificate that all other sources are absent.

The midpoint finite costs can look improved while the analytic shared
denominator proves huge asymptotic worst moves. Seeded-cell finite
diagnostics remain unproved, and no average theorem is drawn from one
seeded random input. These supports have super-NlogN deterministic
scans on the scan-critical subsequence, so they cannot answer the
secondary TOTAL average-time target. The bad source itself establishes
no average move lower. The first-pass expectation provides an additional
simple secondary check: for uniform input and first gap h,
E W_h = one half the sum of chain-pair counts, hence
E W_h >=N^2/(4h)-N/4. An average-time O(NlogN) construction must start
with h=Omega(N/logN). This elementary fact is already covered by the
fixed-pass expectation literature and Report30, not a novelty claim.

The laboratory's R=4,8,16 values lie BELOW the K>=8 theorem range.
Those observed costs are preliminary diagnostics, not literal giant
instances of(7). The theorem's parameter/phase checks use K>=8, while
the three materialized source histories verify the general grid
admission test(9) at tractable lengths. These scopes are kept separate.

## Independent verification scope

The independent verifier checks exact rational midpoint errors,
binomial/lcm divisibility and integer bounds, source phase admissions,
orbit lengths, literal finite rank-compressed arrays, inversion counts
and real nonmonotone sorting histories. Enormous parameters are checked
with exact exponent/phase arithmetic without giant materialized inputs.
It imports no old constructor, kernel, laboratory or frozen verifier.

Completed independent audit: 131200 exact rational rounding checks,
2046 binomial/lcm divisibility checks,155 large-parameter source cases
and158720 phase admissions. Three literal same-input finite histories
paid13226494 shifts and14579008 comparisons over27 passes, with15
permanently inert large passes and108 held-order checks. One uses the
full small support length R^J with its exact error1; two use N=dT
and are supplemental finite sources. Twenty-one exact first-pass
expectation identities were independently checked on all permutations
through N=7; these confirm an elementary known baseline, not the
secondary target or a new average theorem.
