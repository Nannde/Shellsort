# Weighted old-band spectra: a subpower-log universal move upper

Independent retree_61 note, extending the frozen single-band spectral-height
interface. No manuscript or registered verifier is edited. This constructs a
NEW jointly spectral-and-AL3 refinement; no spectral property is presumed for
the already chosen AL3-only words.

For N=2^A, the new descending words retain B=Theta(NA^2/ln A) and every local
scalar-drift obstruction, while every original input satisfies

    W,C = O(B exp(2 sqrt(ln ln N))).                         (W0)

This improves the single-band factor (ln N)^(1/7) to a factor smaller than any
positive power of ln N. It is not O(B), and does not prove a comparison upper
below Pratt's O(N ln^2 N). A matching-in-shape Dirichlet barrier applies to
this particular weighted spectral interface.

## 1. Deterministic weighted profile interface

Fix an old anchor m<N. In old bands

    [2^k m,2^(k+1)m), k=0,...,b,

choose lists of fitting old generators, with residue multisets A_k modulo m.
Let E_k(t)=average_{a in A_k} sin^2(pi t a/m), and put

    Z_b = sum_{k=0}^b 2^(-k)/(k+1)^2,  1<=Z_b<=2,
    w_k = 2^(-k)/((k+1)^2 Z_b),
    lambda_w = 2 min_{1<=t<m} sum_k w_k E_k(t).              (W1)

For an old-DAG order ideal, its m-residue chain heights ell satisfy

    ell_{r+a}-ell_r <= ceil(g/m) <= 2^(k+1)

for a generator g in band k. The finite-boundary proof is exactly the
predecessor proof in the single-band note: an occupied target more than this
many levels above the source height would have a present but unoccupied
predecessor. Summing each balanced residue translation gives

    sum_r|ell_{r+a}-ell_r| <= 2^(k+2)m.

Thus the weighted normalized edge-L1 obeys

    D1(ell) <= (4m/Z_b) sum_{k=0}^b 1/(k+1)^2 <= 8m.        (W2)

The last inequality follows from 1+integral_1^infty u^(-2)du=2.

The same indicator Rayleigh argument gives weighted conductance
h_w>=lambda_w/2. Coarea gives median-L1<=D1/(2h_w), hence

    sum_r|ell_r-mean(ell)| <= 16m/lambda_w.

Integrate natural-prefix threshold dirtiness to obtain, for every common
fixed permutation and arbitrary unaligned finite N,

    F(x) <= Nm(16/lambda_w+1),
    W_q(x) <= 2F(x)/q.

In particular for m/2<=q<m,

    Phi(P,q) <= 4N(16/lambda_w+1) <= 72N/lambda_w.           (W3)

The physical endpoint-displacement and global-footrule monotonicity proof is
already established in the frozen single-band note. No payment proportional
to the immediate footrule drop is assumed.

## 2. A finite old-band window with weighted gap exp(-2sqrt(lnlnm))

Write L=ln m and, for sufficiently large dyadic m, define

    t=2 sqrt(ln L),  delta=exp(-t),
    b=floor(t/(4 ln 2)).                                    (W4)

Require the b+1 old full bands in Section 1. In band k, sample

    r_k = ceil(max(128,16 ln(2^(k+1)m)/ln ln(2^(k+1)m)))

distinct uniform gaps, or use independent central-half-window jitter draws
as in the registered quasiuniform construction. Across bands the experiments
are independent. Since u/ln u is increasing eventually,

    r_k >= 16L/ln L.

If one character has sum_k w_k E_k(t_char)<delta, every k<=b must satisfy

    E_k(t_char) < delta/w_k
               <= 2 exp(-t) 2^k(k+1)^2 <= exp(-t/2).       (W5)

Indeed ln2+2ln(b+1)<=t/4 for t>=64, and k ln2<=t/4.

The character has order T=m/gcd(t_char,m). Split at T=exp(t/4).

For low orders, the first band's jitter windows eventually have length at
least 2T. Their individual mean sine-square is at least 1/4, and the uniform
band has mean 1/2. The bad weighted event forces first-band mean at most
2delta<1/8. Hoeffding gives exp(-r_0/32). There are at most
2exp(t/4) such characters for dyadic m, so their total failure is

    2 exp(t/4-r_0/32).                                      (W6)

For high orders, call a sample small when its sine-square is at most
16exp(-t/2). The complete physical band has length 2^k m, a multiple of every
character period T, so its small fraction is at most

    4 exp(-t/4)+1/T <= 5 exp(-t/4).

For jitter, disjoint windows of length at least physical_band_length/(3r_k)
give average small probability at most 15exp(-t/4). This uses only the
union's density in a complete band, not individual high-order mixing.

Condition (W5) forces at least ceil(15r_k/16) small samples in every band.
The without-replacement subset bound, or the independent-jitter elementary
symmetric-polynomial bound, gives

    Prob(band k bad for this character)
      <= 2^(r_k) [15 exp(-t/4)]^(15r_k/16)
      <= exp(-r_k t/8),                                    (W7)

where the last logarithmic inequality holds for t>=64.

Independence of the b+1 bands, and b+1>=t/(4ln2), now give for one character

    Prob(weighted bad)
      <= exp[-(t/8)(b+1)(16L/ln L)]
      <= exp[-t^2 L/(2 ln2 ln L)]
       = exp[-(2/ln2)L].

Union over at most m characters bounds the high-order failure by

    exp[-(2/ln2-1)L].                                       (W8)

Thus with failure probability bounded by (W6)+(W8),

    lambda_w >= 2delta,
    Phi(P,q) <= 36N exp(2sqrt(lnlnm))                       (W9)

at every q in [m/2,m) after those full old bands. The failure tail is summable
over dyadic m: r_0 is comparable to ln m/lnlnm, so (W6) is eventually at most
exp[-c j/ln j] at m=2^j, which is bounded by exp[-c sqrt(j)].

No ordered-walk estimate is used; the probability argument counts residue
characters and sample subsets only.

## 3. Finite-N joint selection; no infinite lexicographic construction

Choose a fixed sufficiently large dyadic cutoff m_* so that t>=64 and all
window conditions hold above it, and the total dyadic tails of

- weighted spectral failures (W6)+(W8);
- all-moduli drift failures AL3;
- optionally the registered single-band spectral failures,

sum to less than one. This is possible by summability. Below phase 2m_*,
fix any previously valid phase choices. For each finite N=2^A, independently
sample the remaining fitting phases. Impose AL3 on every sampled phase and
the weighted condition (W1) at every base m>=m_* whose entire b(m)+1-band
window fits below N. Only finitely many conditions occur. The union bound
gives a success probability bounded below by a positive constant uniformly
in N.

Select the lexicographically first finite tuple satisfying all these conditions.
Add the original triples {M/2,3M/4,M-1}, the small baseline, and descending
deduplication. The number of regular phase points and the quasiuniform
spacing, when jitter is used, remain unchanged. This proves existence of
the refined family without assuming an infinite lexicographic algorithm.
Each word has all the original drift obstructions and

    B=Theta(NA^2/ln A).

For q<N/2 use the smallest dyadic m strictly greater than q. All generators
in the controlled window are strictly larger than q, and old anchor m is
present. At q=m/2 this is the valid old anchor m=2q.

## 4. Missing old bands near the top do not spoil the upper

Let t_N=2sqrt(lnln N) and b_N=floor(t_N/(4ln2)).
Write m=N/2^u. Its complete old window fits precisely when

    2^(b(m)+1)m<=N, equivalently u>=b(m)+1.

If it does not fit, u<=b(m)<=b_N. A stage in [m/2,m) has the elementary
uniform upper

    W_q<=N^2/q<=2N 2^u.

There are O(A/ln A) actual gaps in each of these near-top numerical bands,
since u<=b_N=o(A). Their total uniform move upper is therefore

    O( N(A/ln A) sum_{u=1}^{b_N}2^u )
      = O( N(A/ln A) exp(t_N/4) ).                         (W10)

Top stages q>=N/2 satisfy W_q<=N-q and are covered by their mandatory budget.

Every controlled stage has (W9), and there are O(A^2/ln A) stages in total.
The finitely many uncontrolled small q<m_* cost O(N): choose the fixed
dyadic H=2m_*; once N>=2H, H and H-1 are both present and strictly earlier
than all these q. Their semigroup conductor (H-1)(H-2) bounds every such
stage's fitting hole count by a constant depending only on m_*.

Summing actual per-stage uniform bounds proves

    W_word(x) = O( NA^2/ln A * exp(2sqrt(lnln N)) )
              = O(B exp(2sqrt(lnln N)))                     (W11)

for every original input. Since C<=B+W, (W0) follows. The near-top term
(W10) is smaller and has not been charged a full controlled-stage bound.
No separate stage-optimal sources are added.

### 4.1 Arbitrary physical N, without stitching

For arbitrary sufficiently large N, put P=2^floor(log2 N) and use only the
complete dyadic phases M<=P. Make the same finite joint selection, requiring
weighted windows to fit below P. The deterministic height and footrule
interfaces already use the actual unaligned physical N.

Top gaps q in [P/2,P) have q>N/4 and every residue chain has at most four
positions. Hence their total pair capacity is at most (3/2)N per pass.
There are O(ln N/lnln N) such passes. For lower gaps, use the same old anchor
m and controlled window. The missing-window argument uses m=P/2^u; its
naive stage bound is now N^2/q<=4N2^u because N/P<2. The same geometric
sum applies. The fixed-conductor small-stage argument is unchanged.

The number of complete phases and their budget give

    B=Theta(N ln^2 N/lnln N),
    W,C=O(B exp(2sqrt(lnln N)))

for every physical N, with no copied-block or stitching loss.

The original all-local drift argument is retained as well. For each local
length l<=N, its largest dyadic M<=l is at most P, so the complete phase
G_M and the triple T_M are present. The prior AL3 condition covers d<=M/2.
For M/2<d<=l/2<M, the triple is usable above every cutoff beta<=l/4<M/2.
Its distance sum exceeds d/4. One direct conservative bound is obtained by
writing x=d/M: the distances of M/2 and 3M/4 are M(x-1/2) and
M|x-3/4|, and that of M-1 is at least
M min(1-x,2x-1)-1. On x in (1/2,1), their sum minus d/4 is at least
M/8-1>0 for the fitting large phases M>=256. The finite baseline cases
are the existing all-local argument.

## 5. Compatibility with the large static-capacity theorem

The phase selection above has success probability at least c_*>0 under the
original unconditioned independent band experiment. The previously registered
commutative coefficient-vector proof of high-phase semigroup holes is still
applied in that unconditioned experiment, conditioning only on other sample
labels for each target q. It is never applied after conditioning on the
weighted spectral or drift event.

Its capacity failure probability is o(1). Consequently joint success is at
least c_*-o(1)>0. One can include those finite high-gap hole constraints in the
finite tuple selection, or condition the random experiment on all the spectral
and drift conditions; the conditional capacity-failure probability is at most
o(1)/c_*. Thus there are refined valid words with

    U_total = Omega(NA^3/ln A),
    sum_q Phi(P_q,q) = O(NA^2/ln A * exp(2sqrt(lnln N))),
    U_total/sum_q Phi(P_q,q)
      = Omega(A exp[-2sqrt(lnln N)]) = A^(1-o(1)).           (W12)

This is another gap between raw static capacity and actual stage capacity.
It is not a common-input move lower. It does not claim that an arbitrary
lexicographic spectral-only selection also satisfies the static lower.

## 6. A matching-in-shape weighted Dirichlet barrier

This applies to the particular weighted residue graph (W1), using regular
generator lists with r_k~16L/ln L in the first O(sqrt(ln L)) bands. Adding a
bounded number of anchors per band does not change the estimate.

Suppose J bands are available. Put

    K_*=floor(sqrt(ln L/(8ln2))), K=min(J,K_*),
    R=sum_{k=0}^{K-1} r_k.

Uniformly in these first K bands, r_k<=17L/ln L eventually. Apply the
simultaneous character pigeonhole argument to their R residue coordinates:
with Q=floor(m^(1/R)/2), Q^R<m, so a nonzero character has every first-K
coordinate within 1/Q of an integer. Once m^(1/R)>=4,

    first-K weighted sine-energy <=16pi^2 exp(-2L/R).

The remaining weights, if any, sum to at most 2^(1-K). Therefore

    lambda_w <=32pi^2 exp(-2L/R)+2^(2-K).                  (W13)

If K=J the tail term is absent. If J>=K_*, the two exponents have comparable
order sqrt(ln L):

    2L/R >= 2 ln L/(17K_*),
    K_* ln2 ~ sqrt((ln2/8)ln L).

For example both exceed (1/4)sqrt(ln L) eventually. If J<K_* the first
exponent is still at least this large and there is no tail. Consequently

    lambda_w = O(exp[-(1/4)sqrt(lnlnm)]).                   (W14)

The lower selection (W9) and this deterministic upper have the same
exp[-Theta(sqrt(lnlnm))] shape in the controlled window. A constant weighted
spectral gap is impossible for these counts and weights. This limits the
chosen spectral interface, not all conceivable full-prefix bounds or actual
trajectory amortizations.

## 7. Independent audit

verify_agent_weighted_band_spectral_upper_61.py writes
scratch-agent-weighted-band-spectral-upper-audit-61.json. It passes:

- 12 exact rational weighted-conductance graphs and 1,805 finite prefix ideals,
  including unaligned cutoffs;
- 961 logarithmic checks of (W5), (W7), and the band-count exponent;
- 2,033 exact dyadic-exponent checks of missing-window classification and its
  geometric sum;
- 10 numerical weighted-spectrum diagnostics on frozen valid uniform/jitter
  phase data, without resampling or rerunning the registered single-band audit.
- 174,720 arbitrary-N top-chain capacity cases and 3,963 high-modulus triple
  checks, including the integer upper boundary d=M-1.

The finite trigonometric diagnostics do not establish the asymptotic theorem;
the analytic small-ball proof does. Previously passed whole verifications
were not rerun.
