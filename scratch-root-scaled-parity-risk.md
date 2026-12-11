# Fixed-order ensemble marginals can miss quadratic cost and exponential risk

2026-10-14. This scales the parity construction of §336 from adjacent key
pairs to blocks. It concerns the information retained by a compressed
**ensemble law**, not deterministic-array identification, and not the
optimal complexity over all fixed Shellsort words. The construction is
analytic for every fixed order and every positive integer block size.
The parity/moment argument is classical; no priority claim is made.
These results have not been checked in Lean.

Fix k>=1 and set t=max(k+1,3). For d>=1 take N=2dt. Partition the ranks
into t consecutive blocks of size2d. In block i either place the ranks in
increasing order (bit b_i=0), or exchange its low and high increasing
halves (bit b_i=1). Concatenate the blocks in increasing rank-block order.
Call the resulting genuine permutation x(b).

For a rank a=2di+u, 0<=u<2d, its physical position is

    p_a(x(b)) = 2di + u                     if b_i=0,
                2di + ((u+d) modulo 2d)     if b_i=1.

Let mu_high be uniform on bit parity t modulo2, and mu_low be uniform on
the other parity. The first support contains the all-ones word and the
second contains words with at most t-1 ones. Both laws have 2^(t-1)
equally likely states.

Any at most k labeled positions depend on at most k<t block bits. Uniform
even/odd parity induce the same law on any proper subset of bits. Thus
all physical-position joint laws on <=k ranks agree between mu_high and
mu_low. Since t>=3 their full two-rank position laws also agree, including
when k=1. All expected pair-lag inversion/correct orientations, all ordered
two-threshold tails, all their linear combinations, and rankwise expected
positions consequently agree. This is a statement about joint marginal
laws, not just means of those positions.

Every x(b) is sorted at every gap q>=2d: two positions that far apart are
in different consecutive rank blocks. A complete q=2d pass is therefore
the identity. Consider the actual fixed legal complete word (2d,1). In
the final unit insertion pass, each exchanged block contributes precisely
d² inversions between its high and low halves, and there are no cross-block
inversions. Therefore

    W_(2d,1)(x(b)) = d² sum_i b_i,
    E_mu_high W = E_mu_low W = t d²/2,
    max_support(mu_high) W = t d²,
    max_support(mu_low) W = (t-1)d².

The same low-order ensemble observations thus coexist with a d² difference
in actual **worst cost within the law's support**. For fixed k, t is fixed,
and d²=N²/(4t²). This is not a relaxation expected-cost gap: the means
agree. It is not the all-input worst-cost difference of two gap words:
there is one common word, with two differently supported original laws.

For theta>0 put s=exp(theta*d²)>1. Normalized whole-word exponential moments
can be evaluated exactly from the bit count:

    M_high = E_mu_high exp(theta W)
           = ((1+s)^t+(s-1)^t)/2^t,
    M_low  = E_mu_low exp(theta W)
           = ((1+s)^t-(s-1)^t)/2^t.

For every s>=1,

    M_high/M_low >= s/t,
    log M_high - log M_low >= theta*d²-log t.

An elementary polynomial proof of the first inequality expands the
numerator in even powers of the 1-term and the denominator in odd powers.
The coefficient of s^(t-2j) in t times the numerator is
2t*binom(t,2j), while in s times the denominator it is
2*binom(t,2j+1). The inequality
binom(t,2j+1)=(t-2j)/(2j+1)*binom(t,2j)<=t*binom(t,2j)
proves the claim coefficient by coefficient; absent final terms are zero.
There is no floating exponential estimate in this proof.

Any scalar estimate depending only on the specified order-k ensemble
position marginals and pair-tail expectations takes the same value on
these two laws. It consequently cannot recover both exact support worst
costs with error below d²/2. An upper envelope valid for both laws and
sharp on the higher one overestimates the lower support worst by at least
d². For log moments a simultaneous two-sided approximation error must be
at least max(0,(theta*d²-log t)/2). These are information-loss statements
for arbitrary-law compression, not a prohibition of useful valid upper
bounds on the full all-input problem.

For the actual standard comparison count, the inert first pass performs
N-2d comparisons. Unit insertion has N-1 nonroot scans and exactly b_0
nonroot prefix-minimum records: if the first block is half-rotated, the
first key of its low half is the sole new minimum; every subsequent rank
block is larger. Hence

    C_(2d,1)(x(b)) = d² sum_i b_i + 2N-2d-1-b_0.

The high-parity maximum is t d²+2N-2d-2. The low-parity maximum is
(t-1)d²+2N-2d-1, attained by making the first bit zero and all other bits
one. Their difference is d²-1, quadratic for fixed k and growing d.
The d=1 boundary permits ties and still satisfies this exact formula.

This strengthens §336's inert adjacent-pair ambiguity into an exact
whole-input weighted-risk ambiguity. It does not establish that the
actual risk measure generated from the uniform full input law by the
burst candidate equals one of these parity laws, and does not reject the
candidate. It does not yield an unrestricted Shellsort lower bound or
exclude potentials which use other nonlinear observables or which pay
a valid slack budget. It cautions against replacing §270's actual
cost-weighted pushforward by a fresh law matching a few rank marginals.

Independent integer/Fraction audit covers k=1,...,5, d=1,2,3,5: 460 bit
marginal identities, 3064 higher-order physical-position marginal checks
on smaller cases, 7179 complete pair-position laws, 512 literal whole-word
move/comparison checks, and 80 exact rational moment checks at
s=3/2,2,5,17. General formulas follow from the analytic block/parity
argument, not finite extrapolation.

The positive side remains open and is not contradicted by this example.
Beyond §336's N6 four-indicator potential, the same fixed word (5,3,2,1)
at N7 has a separately verified three-indicator potential with bound12.
Write

    R_3 = 1{(p_1 mod3,p_6 mod3)=(1,2)}
          -1{(p_2 mod3,p_3 mod3)=(2,0)},
    B_2 = 1{p_1 mod2=p_3 mod2=0}.

On the actual retained-gap state domains, the fees satisfy

    W_5<=2, W_3<=4+R_3, W_2<=4-R_3-B_2, W_1<=2+B_2.

Invariance of R_3 at gap3 and B_2 at gap2 gives explicit remaining potential
(12,10,6-R_3,2+B_2,0). The saved seven-term integer dual is independently
checked on all6491 state columns, and all5040 original inputs attain
maximum12 (three maximizers). This is a second finite certificate,
not a scaling theorem. It reinforces the distinction between exact
ensemble reconstruction and a sparse valid pointwise cost certificate.
