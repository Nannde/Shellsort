# Original-uniform energy through a fixed prefix: exact covariance and bit response

2026-10-28. Positive analytic interface for the user's strictly decreasing
average-case upgrade. All prefixes below are actual complete insertion
words, fixed before the input; the formulas allow any order, hence include
strictly decreasing words. No optimal-average descending construction is
claimed. The cumulative bound SA1 in the preceding strict-descending note
is still unproved. Existing518--519 remains a nonmonotone baseline.

## BC1. Exact conversion from Bernoulli originals to uniform rank originals

Generate N independent uniform real keys U_i. Their ordering is a uniform
rank permutation X, independent of their ordered values. Execute a fixed
prefix P. For p in[0,1], let Z_i(p) be the indicator that the actual key at
position i is <=p. Thresholding commutes with every complete runner sort.
Thus Z(p) is obtained by executing P on INDEPENDENT original Bernoulli(p)
low indicators. The current Z_i need not be independent.

For a binary state with T low indicators define its moment

    M(Z)=sum_i i Z_i - T(T-1)/2.

It is the displacement of the low set from its packed prefix. For any
ranked permutation x, Q(x)=sum_i(x_i-i)^2=2sum_(t=1)^(N-1) M_t(x).
Conditional on the original rank ordering, every spacing between
successive ordered uniform keys has mean1/(N+1). Prefix comparisons depend
only on ranks. Consequently, for EVERY fixed prefix,

    E_(X uniform) Q(PX)=2(N+1) integral_0^1 E M(Z(p)) dp.       (BC1)

This averages the original law, not uniform measure on a retained image.
The same identity holds conditional on any independently presampled word,
and then under the joint word/input average. No threshold law is reset.

## BC2. Mean profile and covariance contrast for the NEXT actual pass

Fix its gap g. At the actual prefix entry set

    L_r=sum_(i congruent r mod g) Z_i, mu_r=E L_r,
    Sigma_ij=Cov(Z_i,Z_j), b_r=r+g mu_r, bar_b=(sum b_r)/g,
    A_(P,g)(p)=sum_r(b_r-bar_b)^2/(2g),
    D_(P,g)(p)=g sum_r Var(L_r)-Var(T).

The actual next pass packs precisely L_r low entries on each runner. Its
position sum is sum_r[r L_r+g L_r(L_r-1)/2]. Since the total count is
preserved and T~Binomial(N,p), expansion gives the EXACT identity

    E M(F_g Z)= A_(P,g)(p)+D_(P,g)(p)/2-(g²-1)/24.          (BC2)

For example, expanding A yields
g/2 sum mu_r²-(Np)²/2+sum[r-(g-1)/2]mu_r+(g²-1)/24.
The endpoint constant is necessary; dropping it changes the identity.
Combining BC1 and BC2,

    E Q(F_g PX)=2(N+1) integral A dp
                 +(N+1) integral D dp-(N+1)(g²-1)/12.       (BC3)

Both A and D are nonnegative. Indeed
D=g sum_r Var(L_r-T/g). The deterministic mean term BEFORE completing
the square need not be nonnegative; do not treat its signed part as an
independently positive budget.

## BC3. Covariance is an exact sum of conditional bit-response squares

Execute P on original independent Bernoulli(p) variables B_0,...,B_(N-1).
Every output Z_i is a coordinatewise nondecreasing Boolean function of B:
one runner output is the indicator that its low count exceeds a fixed
position, and compositions preserve this property. Also sum Z_i=sum B_i.

Reveal the original bits in index order. For a fixed realized history
H_v=(B_0,...,B_(v-1)), define the conditional response

    a_(v,i)(H_v)=E[Z_i|H_v,B_v=1]-E[Z_i|H_v,B_v=0].

The remaining bits have their original product law in BOTH expectations.
Monotonicity and conservation imply

    a_(v,i)>=0, sum_i a_(v,i)=1.                            (BC4)

Thus each a_v is a probability vector on output positions. It is a
conditional mean response, not a claim that every original key follows
that probability vector independently. For any full configuration of
the other bits, flipping B_v actually changes exactly one output bit;
BC4 averages these genuine locations over the unexposed original bits.

The vector Doob martingale increment at reveal v is(B_v-p)*a_v(H_v).
Different increments are orthogonal in expectation. Hence

    Sigma_ij=p(1-p) sum_v E_H[a_(v,i)a_(v,j)].              (BC5)

This proves nonnegative covariance directly, without invoking a separate
association theorem, and gives sum_(i,j)Sigma_ij=Np(1-p).
Write A_(v,r)=sum_(i congruent r mod g)a_(v,i). Then

    D_(P,g)(p)=p(1-p) sum_v E_H[g sum_r A_(v,r)^2-1]
              =p(1-p) sum_v E_H sum_(s=1)^(g-1)
                |sum_j a_(v,j)exp(2pi sqrt(-1) s j/g)|².   (BC6)

The equality is finite Parseval on residue classes.
All terms come from the SAME prefix and original product measure.

Since a_v is a probability vector, its residue squared sum is between
1/g and1. Thus, uniformly in every prefix and every finite N,

    0<=D_(P,g)(p)<=(g-1)Np(1-p).                          (BC7)

The upper is the initial unsorted value, but this DOES NOT establish
monotonicity between arbitrary successive prefixes. BC6 identifies the
actual quantitative task: dispersion of conditional original-bit
responses among residues, rather than independence of current positions.

## BC4. A complete single-pass response calculation, including gcd atoms

Let the acquired prefix consist of exactly one h-pass. Its runner lengths
are ell_r=1+floor((N-1-r)/h),0<=r<h (with empty runners omitted if needed).
For original site v=r+kh, the unexposed sites of this runner number
u=ell_r-k-1. Conditional on earlier original bits, the changed low entry
lands at runner index t+Binomial(u,p), where t is the already exposed low
count in that runner. Its conditional response is a translated binomial
probability distribution on sites spaced h apart. In BC6 the translation
has modulus1 and therefore cancels. This gives

    D_(h,g)(p)=p(1-p) sum_(s=1)^(g-1) sum_(r=0)^(h-1)
                   sum_(u=0)^(ell_r-1)
       [1-4p(1-p)sin²(pi*s*h/g)]^u.                      (BC8)

All finite endpoints are retained. The base belongs to[0,1], and0^0=1.
For0<p<1 let d=gcd(h,g),q=g/d. There are exactly d-1 nonzero frequencies
with g dividing sh; these contribute(d-1)Np(1-p) without decay. Every
other frequency is a q-frequency repeated d times. Geometric summation
and sum_(s=1)^(q-1)csc²(pi*s/q)=(q²-1)/3 give

    (d-1)Np(1-p) <= D_(h,g)(p)
       <= (d-1)Np(1-p)+h*(g²/d-d)/12.                    (BC9)

The endpoint p=0 or1 has D=0 separately. The trigonometric sum follows
by twice differentiating the finite product formula for sin(qx) and
taking x->0, or the equivalent cotangent identity; it is not an empirical
spectral estimate.

For coprime h,g the covariance contrast is bounded by h(g²-1)/12,
independently of N. If g divides h, the opposite extreme is exact:
D=(g-1)Np(1-p), because the h-pass never transports low mass between
g-residues. This explicitly retains the divisor atoms that a generic
mixing heuristic would omit. BC8 concerns a real acquired h-pass, whose
cost must still be paid in a complete construction.

For an empty prefix, covariance is diagonal. If g divides N, all mu_r
equalNp/g, A=(g²-1)/24, and BC3 gives the useful calibration

    E_(uniform original) Q(F_gX)=N(N+1)(g-1)/6.           (BC10)

It demonstrates why a generic O(Ng) binary variance cap is too loose for
the desired multiscale O(Ng²) ranked-energy budget: after integration
there is another factor of order N. Both mean-profile evolution A and
response dispersion D must be controlled along the descending history.
In particular target g=1 has D=0 identically; that alone says nothing
about the WORK required for the final1 pass, which depends on its entry.

## BC5. Connection to the active descending construction

For each actual selected gap g in SA2, BC3 computes the unconditional
uniform-original energy at that precise output. It remains valid after
conditioning on the entire presampled descending word. The next band's
entry is this output; no reorder comparison or uniform-image replacement
is needed. To prove SA1 it would suffice to control the scale-weighted
integrals of A and D at these actual checkpoints, including the positive
endpoint allowance O(g²) when discarding the subtraction in BC3.

BC5/6 do not assert that response vectors evolve by an independent Markov
kernel when another pass is appended. The low-count threshold determining
the changed output location depends on the SAME unrevealed original bits.
Replacing that dependence by independent random residues would discard
exactly the issue the representation preserves. No such replacement or
closure under single-pass binomial response is made here.

Current result: an exact positive covariance representation and a fully
computed one-pass gcd-sensitive case, available for the strictly decreasing
average route. Missing result: a cumulative response/mean-profile estimate
for the full descending blocks that proves SA1. Main worst-case optimality
and this classical average upgrade both remain active.

## BC6. Independent exact audit

`verify_root_oct28_bernoulli_covariance.py` checks33 cases including strict
descending prefixes, a nonmonotone control, gcd-resonant and coprime pairs,
and final gap1. It uses all binary originals, exact beta integrals of
their Bernoulli weights, and independent enumeration of372806 original
rank permutations. It checks4017 pair covariance inequalities and3747
conditional probability response vectors, reconstructs the full covariance
matrix from their outer products, checks BC2/3 and the single-pass formula
by rational binomial residue counts, and verifies BC9/10 where applicable.
PASS is recorded in its JSON. The general identities follow from the
proofs above, not from extrapolating these finite cases.
