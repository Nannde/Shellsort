# One-sided residue profiles give a universal spectral stage upper

Independent retree_61 note. Manuscript and registered verifiers are unchanged.
The deterministic interface in Sections 1--4 is valid for every fitting
finite cutoff, including N not divisible by m. Sections 5--7 prove an eventual
random/central-jitter selection result. The result is a genuine all-input
upper, not a sum of different lower-bound witnesses.

## 1. Deterministic interface and normalization

Let m<N be an old gap. Suppose the old prefix also includes gaps m+a_j<N,
where 0<=a_j<m, j=1,...,r. Repeated residues and a_j=0 are harmless; use their
listed multiplicities. Consider the symmetric residue walk on Z/mZ that chooses
one of the 2r translations +a_j,-a_j uniformly. Its normalized Laplacian gap is

    lambda = 2 min_{1<=t<m} (1/r) sum_j sin^2(pi t a_j/m).

Assume lambda>0. For every permutation x fixed by the entire old prefix, its
global rank footrule satisfies

    F(x) = sum_i |i-x_i| <= N m (8/lambda+1).                  (D1)

For any current fitting gap q,

    W_q(x) <= 2F(x)/q
            <= (2Nm/q)(8/lambda+1).                         (D2)

These bounds hold on every actual prefix output and hence bound the exact
stage functional Phi. If m/2<=q<m, then

    Phi(P,q) <= 4N(8/lambda+1) <= 40N/lambda,                (D3)

using lambda<=2. There is no assumption that N is a multiple of m or that the
old random gaps occur in symmetric pairs.

## 2. Finite-cutoff ideal heights: a one-sided bound is sufficient

For an old-DAG order ideal I, the old m-gap forces an initial segment on each
residue chain. Let ell_r be its number of occupied positions r+km.

The old gap m+a takes residue r at level k to residue s=r+a mod m at level
k+c, where c=1+1_{r+a>=m} is either 1 or 2. Therefore

    ell_{r+a} <= ell_r+c <= ell_r+2.                         (D4)

This includes finite top boundaries. If ell_{r+a}>ell_r+c, the occupied target
at level ell_{r+a}-1 has a nonnegative-level predecessor at
ell_{r+a}-1-c>=ell_r. That predecessor lies physically before the target,
hence is still below N, contradicting the ideal property. If the target has
level below c, the inequality already holds.

For each residue translation, sum_r(ell_{r+a}-ell_r)=0. Its positive
increments are individually at most 2. Consequently

    sum_r |ell_{r+a}-ell_r| <= 4m.                          (D5)

This balanced one-sided estimate replaces the stronger symmetric-generator
pointwise absolute bound used in the earlier expander--Apery construction.

## 3. Conductance and coarea, proved directly

For S contained in Z/mZ with 0<|S|<=m/2, let b_j(S) count residues in S whose
translate by a_j lies outside S. Define

    h = min_S [sum_j b_j(S)/(r|S|)].

For a real vector z, Fourier diagonalization gives

    (1/(2r)) sum_{j,u}(z_{u+a_j}-z_u)^2
        >= lambda sum_u(z_u-mean(z))^2.

Apply this to 1_S. The left side is sum_j b_j(S)/r, and the variance is
|S|(1-|S|/m)>=|S|/2. Thus lambda<=2h. This is the only spectral-to-conductance
direction needed; it has just been proved rather than assumed.

Let c be a median of z. All strict positive and negative level sets of z-c
have size at most m/2. Integrating their boundary counts (the elementary
discrete coarea identity) gives

    (1/r) sum_{j,u}|z_{u+a_j}-z_u|
        >= 2h sum_u |z_u-c|.

For z=ell, the left side is at most 4m by (D5). Hence

    sum_u|ell_u-c| <= 2m/h <= 4m/lambda,
    sum_u|ell_u-mean(ell)| <= 2 sum_u|ell_u-c|
                           <= 8m/lambda.                   (D6)

For a rank threshold t, I_t={i:x_i<=t} is such an ideal with t+1 vertices.
The natural physical prefix J_t={0,...,t} has residue counts u_r, each within
1 of their common mean (t+1)/m. As both ideals are chain initial segments,

    2 E_t = |I_t symmetric-difference J_t|
          = sum_r|ell_r-u_r| <= 8m/lambda+m.

The exact global identity F(x)=2 sum_{t=0}^{N-2} E_t proves (D1).
None of these steps aligns the finite cutoff with a residue period.

## 4. From global footrule to actual insertion moves

Let y be the result of the complete q-pass. Every inverted transposition of
two positions i<j with keys a>b satisfies

    |i-a|+|j-b| >= |i-b|+|j-a|.

Thus F(y)<=F(x), even when individual exchanges have zero footrule drop.

On each q-chain, let pi be the relative-rank permutation before sorting.
Its inversion count K is at most its relative footrule sum |pi_i-i|. One
elementary proof partitions inversions (i,j) by whether pi_i>=j:
the first type contributes at most (pi_i-i)_+ for each i; for the other type,
the distinct values pi_i satisfy pi_j<pi_i<j, contributing at most
(j-pi_j)_+ for each j. Summing gives K<=footrule.

Therefore q W_q is at most the physical displacement D(x,y) from initial
to final positions within the chains. This is endpoint displacement, not the
accumulated swap-path length. For each numerical rank v, the triangle
inequality gives

    D(x,y) <= F(x)+F(y) <= 2F(x).

This proves (D2). Unlike a proposed direct amortization by immediate footrule
drop, it remains valid for exchanges whose immediate global drop is zero.

## 5. Sparse random and central-jitter bands have a polylogarithmic gap

Put L=ln m and let

    r = ceil(max(128,16 ln(2m)/ln ln(2m))),
    epsilon = (1/64) L^(-1/7).

For all sufficiently large dyadic m, either of the following experiments
satisfies min_t (1/r) sum_j sin^2(pi t a_j/m)>=epsilon with probability 1-o(1):

1. Choose r distinct a_j uniformly without replacement from {0,...,m-1}.
2. Partition [m,2m) into r consecutive integer cells, choose one gap uniformly
   from the central half-window of each cell, independently, and put a_j=g_j-m.

This is a statement about commutative residue characters. It uses no p^k
ordered-walk estimate for semigroup reachability.

Here is a complete small-ball proof. A nonzero character has order

    T=m/gcd(t,m).

Split characters at T=L^(1/14).

For low-order characters, every sufficiently large jitter window has length
at least 2T. A complete physical period T has average sine-square 1/2, so
the mean in every jitter window is at least 1/4. Uniform full-band sampling
has mean exactly 1/2. Since epsilon<1/8, independent Hoeffding, or its
without-replacement version, bounds the failure for one low-order character
by exp(-r/32). For dyadic m, the number of characters of order at most
L^(1/14) is at most 2 L^(1/14). Hence their total failure is at most

    2 L^(1/14) exp(-r/32).                                  (R1)

For a high-order character, call a residue small if

    sin^2(pi t a/m) <= 16 epsilon = (1/4)L^(-1/7).

Since sin(pi z)>=2 dist(z,Z), at most

    (1/2)L^(-1/14)T+1

of the T residue values are small. Thus the full-band small proportion is

    p <= (1/2)L^(-1/14)+1/T <= (3/2)L^(-1/14).               (R2)

For jitter draws, all central windows have length at least m/(3r) eventually,
and they are disjoint. Their average small probability is therefore at most
3p <=(9/2)L^(-1/14). This density argument does not require a single jitter
window to mix a high-order character.

If the sample mean sine-square is below epsilon, at least ceil(15r/16)
draws must be small. For distinct uniform draws, a prescribed subset of s
draws is small with probability at most p^s. For independent jitter draws,
the sum of products over all s-coordinate subsets is at most
binom(r,s) times the s-th power of their average small probability.
This elementary symmetric-polynomial inequality follows by replacing any
two unequal probabilities by their average, which increases each relevant
coefficient at fixed total.

Union over coordinate subsets and then all at most m characters therefore
bounds high-order failure by

    m 2^r [ (9/2)L^(-1/14) ]^(15r/16).                     (R3)

Once the logarithmic bracket is negative, use r>=16L/ln L. The log of (R3)
divided by L is at most

    1 - 15/14 + [16 ln 2+15 ln(9/2)]/ln L.

It is eventually at most -1/28. For example ln L>=1024 is a very conservative
explicit cutoff. The window conditions above also hold there: exp(ln L)
dominates all powers of ln L, while r=O(L/ln L).

Thus (R1)+(R3) tends to zero, with a tail summable over dyadic band exponents.
On the successful event lambda>=2 epsilon. The deterministic interface gives
for every stage q in [m/2,m) whose old prefix contains this full band,

    Phi(P,q) <= 20N/epsilon
              = 1280 N (ln m)^(1/7).                      (R4)

The same argument works with any fixed exponent gamma>1/8: use
epsilon=c (ln m)^(-gamma), a sufficiently small exceptional fraction of draws,
and the corresponding low-character cutoff. The stated 1/7 theorem fixes all
fractions and constants for an independently checkable version.

## 6. Joint selection with the actual drift-killer word

For sufficiently large bands M=2m, add the spectral event of Section 5 to the
already proved all-moduli drift event AL3. The probability of either failure
tends to zero, so a tuple satisfying both exists. For central jitter, the
spacing guarantees remain unchanged. Choose, for example, the lexicographically
first tuple satisfying both conditions. Below the fixed eventual cutoff, use
any previously valid phase choices. Keep all existing exceptional triples
{M/2,3M/4,M-1}, the finite baseline, and descending deduplication.

This gives a new refinement of the §206 family. It is not a claim that every
previously registered quasiuniform tuple, including §215's particular
lexicographic AL3-only choice, has the spectral property.

For N=2^A, a current q<N/2 uses the smallest dyadic m strictly greater than q.
Then m/2<=q<m, the old anchor m is present, and the complete phase [m,2m)
has already run. Therefore (R4) applies at every controlled stage. Top stages
q>=N/2 satisfy W_q<=N-q. The finitely many uncontrolled small stages cost
O(N): one fixed old coprime anchor pair H,H-1 gives a fixed conductor, so their
fitting hole counts are bounded independently of N.

The number of passes is O(A^2/ln A), and the mandatory budget remains
B=Theta(NA^2/ln A). Summing genuine per-stage uniform uppers along any actual
common-input trajectory proves

    W_word(x) = O(N A^(15/7)/ln A) = O(B A^(1/7)),
    C_word(x) <= B+W_word(x) = O(B A^(1/7))                 (R5)

for every original input x. This improves the earlier N^(3/2)-scale upper
to a polylogarithmic one for the new refinement. It is not O(B), and it does
not yet establish a comparison upper below Pratt's O(N ln^2 N).

For the uniform random version, first fix every lower band to a jointly
spectral-and-AL3 valid choice (arbitrary valid choices below the fixed cutoff
are allowed), then randomize the high phases M>=sqrt(N). Their spectral and
AL3 failure probabilities sum to o(1). The previous commutative coefficient
count proving all 1,...,K multiples are holes, K=floor(A/100), is unaffected
by these low-phase choices. Consequently the same words have, jointly with
probability 1-o(1),

    U_total = Omega(N A^3/ln A),
    sum_q Phi(P_q,q) = O(N A^(15/7)/ln A),
    U_total / sum_q Phi(P_q,q) = Omega(A^(6/7)).             (R6)

So even the optimized immutable-prefix feedback functional discards a growing
factor of the raw hole capacity on these words. This conclusion precedes any
additional common-orbit cancellation. No actual lower of size U is inferred.

## 7. Why the single-band spectral route does not yield a constant gap

For any listed r residues, a pigeonhole argument supplies a nonzero character
simultaneously close to 1 on all of them. Choose

    Q=floor(m^(1/r)/2).

For sufficiently large m, Q>=m^(1/r)/4 and Q^r<m. Partition the r-dimensional
unit cube into Q^r cells and map t=0,...,m-1 to
(t a_1/m,...,t a_r/m) mod 1. Two points share a cell. Their nonzero difference
has every coordinate within 1/Q of an integer. Therefore

    lambda <= 2 pi^2/Q^2 <= 32 pi^2 m^(-2/r)
             = O((ln m)^(-1/8+o(1)))                     (R7)

for r~16 ln m/ln ln m. A constant single-band normalized spectral gap is thus
impossible. This does not exclude a better full-prefix or actual-orbit upper;
it identifies the limit of this particular residue-spectrum interface.

## 8. Exact low-lag compatibility interface

Suppose q,2q,...,Kq are semigroup holes of the old prefix. Any directed cycle
using reverse q-chain edges with lags k_1,...,k_s must have

    (k_1+...+k_s)q in S(P),

because its positive old steps sum to the same physical displacement.
Hence every such cycle has total backward lag greater than K. Edges with
individual lag at most floor(K/2) have no two-edge conflict.

Pairwise compatibility still does not imply simultaneous compatibility.
For N=7, old descending prefix (5,4), q=3, the fitting multiples 3 and 6
are holes, but the three lag-one reverse edges

    3->0, 4->1, 6->3

form the directed cycle

    3 -> 0 ->[old 4] 4 -> 1 ->[old 5] 6 -> 3.

Each pair is compatible. The cycle's total backward lag is 3>K=2.
One backward star does attain the exact single-key hole capacity already
proved in §211; multiplying it by N requires an additional simultaneous-
compatibility theorem, and adding different stage optima requires a common
trajectory. The universal upper above avoids both unproved steps.

## 9. Independent verifier

verify_agent_spectral_stage_upper_61.py writes
scratch-agent-spectral-stage-upper-audit-61.json. It checks:

- 20 exact rational-conductance residue graphs and 10,132 old-prefix ideals,
  including unaligned cutoffs;
- the one-sided increment, balanced edge-L1, exact coarea, centered profile,
  and threshold-dirtiness interfaces;
- 34,406 complete numerical q-passes from every permutation through N=7,
  including endpoint-displacement and global-footrule monotonicity;
- 1,025 large logarithmic parameter checks of the asymptotic union bound;
- 14 bounded finite uniform/jitter phase sets, each satisfying every AL3
  modulus and the numerical sine-energy condition.

Finite trigonometric checks are diagnostics only. The asymptotic spectral
claim rests on the analytic small-ball argument, not those numerical values.
