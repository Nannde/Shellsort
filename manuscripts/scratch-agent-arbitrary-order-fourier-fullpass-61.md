# Arbitrary-order complete insertion words admit a Fourier move certificate

2026-10-10. Independent research note; shared manuscript unchanged.
This proves a finite per-input move inequality, unlike the chronological
high-before-low argument. It applies to standard complete chain insertion
passes in any fixed order, including long words and repetitions. Costs
are successful unit chain-displacement moves, not comparisons. It does
not yet prove a universal super-N-log-N move lower over all words.

The complex potential itself comes from Zang's preprint arXiv:2607.08997v2.
The new argument here uses the spectral size of a completed pass and a
cost-sensitive bound on the pass's change to remove its descending-order
hypothesis. This is not a priority claim about all Fourier approaches.

## 1. Definitions and the finite theorem

Ranks and positions are 1,...,N. Let Q be any word of positive gaps,
acting by complete increasing chain insertion passes and ending in the
identity on the input sigma. Gaps >=N are inert and can be omitted.
Write W_Q(sigma) for its total unit insertion displacement cost. Let

    p(sigma,z)=sum_(i=1)^N sigma(i) z^i,  |z|=1,
    P=|p(sigma,z)-p(id,z)|,
    delta_h=|1-z^h|,
    x>0,
    d=max_{h used in Q, h>x} delta_h,

with d=0 if the set is empty. Multiplicity in this maximum is irrelevant.

**Theorem AF1 (per-input, arbitrary word-order certificate).**

    W_Q(sigma) >= sup_(epsilon>=d, epsilon>0)
           [P/(N epsilon)-5x/epsilon^2]_+.             (AF1)

If P>0 set epsilon_*=10Nx/P. Then

    d<=epsilon_*  => W_Q(sigma)>=P^2/(20N^2x),
    d> epsilon_*  => W_Q(sigma)>=P/(2Nd).              (AF2)

The second inequality can be strict in its unsimplified form. If P=0
use the zero lower. No comparison or pass-count overhead is involved.

## 2. A fully sorted h-output has small Fourier amplitude

**Lemma AF-L1 (complete-pass output bound).** If y is h-ordered and
0<h<N, delta_h>0, then

    |p(y,z)|<=2Nh/delta_h,
    |p(y,z)-p(id,z)|<=4Nh/delta_h.                      (AF3)

Proof. For one physical residue chain its values v_0<=...<=v_(ell-1)
are positive and at most N. Put t=z^h. Exact Abel telescoping gives

    (1-t)sum_(j=0)^(ell-1) v_j t^j
      =v_0+sum_(j=1)^(ell-1)(v_j-v_(j-1))t^j
             -v_(ell-1)t^ell.

The right side's modulus is at most 2v_(ell-1)<=2N. The chain's starting
phase has modulus one. Sum over at most h nonempty chains. The identity
is also h-ordered, proving the second bound. QED.

This lemma requires the actual output to be a completed sort. It is
false for an arbitrary partially performed pass or transposition path.

## 3. The pass's Fourier change is paid by its insertion inversions

**Lemma AF-L2 (cost-sensitive change).** Let y be the complete h-sort
of input v, with insertion cost w. Then for every unit z,

    |p(v,z)-p(y,z)|<=2N sqrt(h w).                      (AF4)

Proof. For each rank threshold m=2,...,N and each h-chain, project the
values onto high bits 1_{value>=m}. Its sorted output is zeros followed
by ones. Let k_(m,r) be the number of high bits occupying output-zero
positions at input. Equally many low bits occupy output-one positions,
so there are exactly 2k mismatched positions. Every one of those k early
high bits precedes every one of the k late low bits. The input binary
inversion count I_(m,r) therefore satisfies

    k_(m,r)^2<=I_(m,r).

Since value=1+sum_(m=2)^N 1_{value>=m}, the constant cancels and the
triangle inequality across cuts bounds the Fourier change by 2sum k.
There are at most (N-1)h<=Nh cut-chain cells. Furthermore,

    sum_(m,r) I_(m,r)
      =sum_{inverted same-chain input pairs (a,b)}(a-b)
      <=N * #{inverted same-chain input pairs}=Nw.

Complete insertion cost w is exactly the chain-input inversion count.
Cauchy-Schwarz now gives

    2sum k<=2 sqrt(Nh * sum k^2)<=2N sqrt(hw).

No randomization, rank-cut maximization, or monotone potential assumption
is used. The same input supplies all counts. QED.

## 4. First nonresonant complete pass removes chronology

Fix epsilon>=d, epsilon>0. If no used gap has delta_h>epsilon, every
successful gap swap changes p by at most N epsilon. Telescoping directly
gives P<=N epsilon W, stronger than AF1.

Otherwise select the chronologically first complete pass whose gap h
has delta_h>epsilon. Necessarily h<=x by the definition of d. Let u be
the cost of all preceding passes and w the cost of this selected pass.
Let v,y be its input and output. Every preceding successful swap has
phase difference <=epsilon, so

    |p(sigma,z)-p(v,z)|<=N epsilon u.

By AF3 and AF4,

    P<=N epsilon u+2N sqrt(hw)+4Nh/delta_h
      <=N epsilon (W-w)+2N sqrt(hw)+4Nx/epsilon.

The remaining later-pass cost is nonnegative and can be dropped here.
Complete the square:

    -epsilon w+2sqrt(hw)
       <=h/epsilon<=x/epsilon.

Thus P<=N epsilon W+5Nx/epsilon, proving AF1. The unrestricted scalar
maximum occurs at epsilon_*=10Nx/P. If d<=epsilon_* it gives the first
AF2 value. If d>epsilon_*, taking epsilon=d gives
5x/d^2<P/(2Nd), proving the second AF2 case. QED.

Only the selected nonresonant pass needs the completed-sort property
for this proof; all actual standard passes already have it. The argument
also works when earlier swap distances interleave freely, because the
choice is chronological in phase defect rather than physical gap size.
The arbitrary-transposition parity construction from the earlier v2
audit does not satisfy the completed-output requirement.

## 5. A single spectral witness gives a worst-input lower

For z=exp(2pi i r) with ||r||>=1/N, there exists a permutation sigma with

    |p(sigma,z)-p(id,z)|>=c N^2,   c=3/32.              (AF5)

An independent proof is already in the v2 audit: |sum z^i|<=N/2, so a
real or imaginary projection has squared variation at least 3N/8;
ascending versus descending rank assignment separates projected
potentials by at least 3N^2/16. One of them differs from the identity
by at least half that amount. This chooses one total input and one mode.

Combining AF2 and AF5 gives, for any arbitrary-order complete word
sorting all permutations,

    max_sigma W_Q(sigma)
       >=min(c^2 N^2/(20x), cN/(2d)).                 (AF6)

The d=0 second term is interpreted as infinity. In particular, if all
used gaps h>x satisfy ||hr||<=alpha, then d<=2pi alpha and

    max W_Q >=min(c^2 N^2/(20x), cN/(4pi alpha))
            >=c^2 N^2/(20x+4pi c alpha N).             (AF7)

Thus the same N^2/(x+alpha N) scale as the descending Fourier cutoff
lower is now independently proved for actual full insertion words in
**arbitrary order**. Constants are deliberately conservative.

This does not rely on the minimum arbitrary-transposition path claim
from the preprint, whose order-free form is false. It uses the extra
structure that actual Shellsort complete passes provide.

## 6. Concrete order-free consequences and the remaining gate

**Resonant gap-set criterion.** If a family's actual set of used gaps
admits parameters x_N=o(N/log N), alpha_N=o(1/log N), and a phase
||r_N||>=1/N with ||h r_N||<=alpha_N for every h>x_N, then AF7 gives

    max W_Q=omega(N log N)

for every ordering, regardless of the number of passes.

For example, if every used gap greater than x is divisible by a fixed
q>=2, use r=1/q and alpha=0. AF7 proves Omega(N^2/x) moves in every
ordering. Small gaps may interleave with the multiples. This example
has a gcd flavor and is not claimed as a new nonclassical increment
family obstruction; the general finite criterion is broader.

**Gap-set large-density criterion.** List the distinct used gaps in
numerical descending order g_1>...>g_k=1, irrespective of their
chronological positions or repetitions. Apply the v2 pigeonhole lemma
to the first s gap values. It gives a mode ||r||>1/(4sqrt N)>=1/N
for large N, with alpha<2N^(-1/(2s)). Take x=g_(s+1). AF7 supplies

    max W_Q >=c' N^2/
       min_(1<=s<k)[g_(s+1)+N^(1-1/(2s))].            (AF8)

The mode is selected for one minimizing s, and then one input is chosen;
there is no sum of incompatible witnesses. The k=1 word containing
only gap 1 has the elementary quadratic lower and is handled separately.

Consequently O(N(log N)^mu) worst moves for any such ordering require
Omega(log N/log log N) **distinct gap values** of size
Omega(N/(log N)^mu). The density proof uses the same index argument as
the audited v2 Theorem 6. This is an order-free necessary condition on
the gap set, not its chronology. It does not establish that every
possible dense gap set violates an N-log-N move budget.

The universal move-only question still needs a lower mechanism for
sets having enough large values with no common small phase defect.
AF8 alone can be merely linear when g_(s+1) remains a large fraction
of N at the useful s. Neither gap repetitions nor comparison overhead
are used to claim otherwise.

## 7. Small audit checkpoint

Run `python verify_agent_arbitrary_order_fourier_fullpass_61.py`.
The script uses actual full insertion passes and checks the Abel output
bound, the cost-sensitive pass-change bound, the complete-square scalar
certificate, arbitrary-order whole-word inequality, and the identity
of insertion cost with input chain inversions. It enumerates only small
permutations and gap words; the proofs establish the general statements.
