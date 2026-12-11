# Terminal-redundant passes can change worst cost by a polynomial factor

Date: 2026-10-10. Independent audit / proof scratch. Shared main file unchanged.

## 1. Section 117 red-team findings

The sharp bounds (117.1), (117.2), the uniform large-D global extension,
(117.3), (117.4), and exact digit moments are correct with the following
small boundary qualifications.

1. The local-generation assertion `Q intersect [m,2g+m-1]` must assume
   `g>0`. If global genus `g=0`, then `m=1`, and the stated interval is
   `[1,0]`, which is empty and does not generate `N_0`. A unified safe
   interval is `[m,max{m,2g+m-1}]`; alternatively state `g=0` separately,
   in which case gap `1` alone generates the semigroup.
2. The statement "no truncated holes implies `1 in S`" assumes `D>=2`.
   For `D=1`, the interval `[1,D)` is empty even for `S={0}`. The
   preceding asymptotic global-extension claim already assumes large
   `D`, so this does not affect it; it matters only if the no-hole
   sentence is read as a universal finite assertion.
3. Apéry representatives require a numerical semigroup. In the near-linear
   gate application, the preceding large-D extension proves this. If the
   paragraph is used independently, its phrase "global genus g" supplies
   the needed finite-genus hypothesis. It must not be applied directly
   to a sparse truncated S of gcd greater than one.

No other error found. In particular, when `W<=KDL`, the estimates
`g<=2KL`, `f<=4KL-1` ensure `2f+1<D` for all sufficiently large `D`
uniformly for fixed `K`. Since there are no holes between `f+1` and `D-1`,
the full interval `[f+1,2f+1]` is then in S. Adding `f+1` inductively
extends it to all larger integers. Sparse-cutoff examples are thereby
excluded by proof, not an implicit conductor assumption.

## 2. A precise same-terminal-semigroup routing counterexample

The next result repackages the classical Hibbard upper bound and the
existing section 97 lower witness. The novelty claimed here is only its
use as a completely explicit warning against deleting passes that are
redundant **at the terminal semigroup**. No new sorting complexity bound
is claimed.

Let `D` tend to infinity and define the legal strictly decreasing prefix

    Q_D = (2^J-1, 2^(J-1)-1, ..., 7,3,2),
    J=floor(log_2 D).

Its top gap is legal even when `D` is a power of two. Its final gap is
`2`, so this is a prefix rather than a completed sort. It has `J=O(log D)`
passes and its terminal semigroup is exactly

    <Q_D> = <3,2> = {0,2,3,4,...}.

Every Hibbard gap at least `7` is therefore redundant in the **terminal**
semigroup; delete all of them and obtain

    R_D=(3,2),
    <R_D>=<Q_D>.

### Theorem 2.1 (polynomial cost separation at identical terminal image)

For all sufficiently large `D`,

    max_input M_(Q_D) = Theta(D^(3/2)),
    max_input C_(Q_D) = Theta(D^(3/2)),

whereas

    max_input M_(R_D) = Theta(D^2),
    max_input C_(R_D) = Theta(D^2).

The two prefixes have exactly the same terminal common fixed image and
exactly the same static weighted-hole inventory,

    W_D(<Q_D>)=W_D(<R_D>)=D-1.

Moreover their joint functionals also separate:

    J_D(Q_D)=Theta(D^(3/2)),
    J_D(R_D)=Theta(D^2).

### Proof: Hibbard prefix upper

For any gap h, the number of chain pairs is

    sum_{k>=1,kh<D}(D-kh) <= D^2/(2h),

so this is an unconditional move upper.

For a Hibbard target `h=2^k-1`, excluding the top two Hibbard gaps,
its completed prefix contains

    a=2h+1,
    b=4h+3=2a+1,
    gcd(a,b)=1.

The classical two-generator conductor formula gives

    c(<a,b>)=(a-1)(b-1)=8h^2+4h.

The complete target input is a,b-sorted by preservation, hence every
position difference at least c is sorted. A gap-h inversion can therefore
only occur at chain lag k with `kh<c`. There are at most `ceil(c/h)-1`
such lags and at most D candidate pairs for each. Thus

    kappa_h <= D(8h+3),
    kappa_h <= min{D(8h+3),D^2/(2h)}.                 (1)

The top two gaps are both `Omega(D)` and so cost `O(D)` each using the
unconditional pair bound.

For Hibbard h at most `sqrt D`, their geometric sum is `O(sqrt D)`;
summing the first bound in (1), including its additive `3D` term,
gives `O(D^(3/2))`. For h larger than `sqrt D`, reciprocals form a
geometrically decreasing sequence of total `O(D^(-1/2))`; the second
bound in (1) again sums to `O(D^(3/2))`.

Before the final gap 2, the word contains gaps 3 and 7. Their conductor
is `(3-1)(7-1)=12`, so a gap-2 inversion has lag below 6. Hence the
last pass costs at most `5D`. Total moves are `O(D^(3/2))`. Standard
comparisons differ from moves by at most `D|Q_D|=O(D log D)`, proving
the same upper for comparisons.

### Proof: Hibbard prefix lower

Choose the largest Hibbard gap `p<=sqrt D`, so `p=Theta(sqrt D)` and
`p^2<=D`. This target occurs before the final 2 pass, and its entire
completed prefix is exactly the pure Hibbard prefix in section 97.
That section's exact principal-Green witness gives

    kappa_p >= Dp/8192 = Omega(D^(3/2)).

The initial witness used there is a legitimate input to the whole Q_D;
appending later passes cannot subtract already incurred moves. Thus it
is a same-input worst-case lower, not a sum of independent maxima.
Comparisons are at least moves, giving the claimed tight orders.

### Proof: deletion makes the prefix quadratic

For the reverse permutation, the **first** gap-3 pass in R_D has exact
reverse-chain cost and in particular

    M_3(reverse) >= (D^2/3-D)/2.

Therefore R_D costs `Omega(D^2)` moves on one input. Two fixed passes
have at most `O(D^2)` chain inversions and only `O(D)` extra comparisons,
so both worst costs are `Theta(D^2)`.

Both semigroups have only hole 1, whence W is D-1. Section 117 gives

    M_Q^* <= J_D(Q) <= M_Q^*+W_D(<Q>),

so the same polynomial separation holds for the joint functional. QED.

## 3. The semantic conclusion and its boundary

The redundant large passes above are not online no-ops. In a descending
word they occur **before** gaps 3 and 2, so they are not yet consequences
of the completed prefix closure. They become redundant only when
computing the final semigroup/image.

Terminal semigroup equality determines the set of possible outputs,
not the input-to-output retraction, path cost, or token comparison history.
The theorem gives a strict asymptotic worst-cost witness for that
statement with final multiplicity 2, global genus 1, and O(log D) passes.
No appeal to the trivial final gap-1 zero element is needed.

If full sorts are desired, append gap 1 to both words. After either
prefix every output is 2- and 3-sorted, so every distance at least 2 is
already ordered. The gap-1 pass then has at most D-1 moves and at most
2(D-1) comparisons. The same Theta(D^(3/2)) versus Theta(D^2) separation
persists, now with identical terminal semigroup N_0.

This counterexample does **not** show that O(log D) prefixes with
J=O(D log D) are impossible. Q_D itself still has a middle-scale
D^(3/2) obstruction. Its role is to show that terminal genus alone is
an inadequate complexity invariant and that deleting terminal-redundant
early passes is not a safe worst-cost reduction.
