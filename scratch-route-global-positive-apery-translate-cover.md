# A paid sparse binary node from an actual low-Apéry translate cover

2026-10-18. New positive all-parameter arithmetic reduction. The low-set
cover hypothesis below is not proved for an unbounded recursive family.
No global cost improvement is claimed; research continues at that hypothesis.

Let T be the genuine child output semigroup, with e in T, odd R in T,
conductor C, and exact Apéry entries a_s modulo e. The physical parent
checkpoint really holds S=<2T,R>, including all preceding child orders.
Its even and odd rays are exactly 2T and R+2T respectively.

Choose

    K=max(C,ceil((2C+R)/3)),
    A_t={s in Z/eZ : a_s<=t},                  t>=0.

Suppose U subset Z/eZ is a fixed translate cover:

    U+A_t=Z/eZ.                               (TC1)

For each u in U, let g_u be the unique odd integer in [K,K+2e) with
(g_u-1)/2 congruent to u modulo e. Compile and execute the g_u passes
in any predetermined order, skipping a candidate exactly when it is
already semigroup-held at that checkpoint. This is input independent.

THEOREM. This actual parent subword has at most |U| passes, every pass
has its genuinely held 2g,3g parents, and its output conductor satisfies

    c_parent<=R+K+2t.                         (TC2)

Indeed g>=C implies its even double belongs to 2T. Also 3g>=2C+R,
so its odd triple belongs to R+2T. These parents were held already at
the parent entry. Pair sums of any two supported odd gaps belong to
2T as well. All previous orders persist under complete insertion.

For any odd residue r=2v+1 modulo 2e, choose u in U and s in A_t
with v=u+s modulo e. The actually retained g_u+2a_s has that residue
and is at most K+2e-1+2t. Adding the genuinely retained odd R covers
every even residue with upper bound R+K+2e-1+2t. Thus all parent
Apéry entries are at most this last bound, and subtracting 2e-1
proves TC2. A skipped g_u is already retained, so needs no exception.
Entry multiplicity need not equal 2e, and the cover is not assumed
to consist only of initially missing candidates.

The window start improves the earlier sufficient max(C,R): its exact
parity eligibility only requires C and (2C+R)/3. This matters for the
small-child/large-R stages, although it alone supplies no fee gain.

## The precise recursive target

Suppose at every node of a q=2^J hierarchy, using one common original
R=q+1, the already acquired child admits TC1 with

    |U|<=O(J/log(J+2)),
    t<=((lambda-1)/2) C+O(R),
    1<lambda<2^(sqrt(2)-1).

Then K<=C+R/3+1, so TC2 gives c_parent<=lambda C+O(R).
Starting at T=N_0 gives c(q,R)=O(R lambda^J)=O(q^a) with
a=1+log_2 lambda<sqrt(2). The whole actual word has at most
O(J^2/log J) matching passes. Its ordinary move cost is at most
N/2 times that count; failed comparisons and scans are also paid
linearly per actual pass. The previously established slowly varying
bootstrap would then give a genuine all-N W,C upper

    O(N log^2 N/loglog N).

This is a sharpened constructive obligation, not an achieved family:
one must construct those covers for the successively acquired child
Apéry sets. No fresh checkpoint input is substituted. Uniform random
shifts or a low-set density alone do not prove TC1 with the stated
number of translates.

## A small explicit sufficient certificate, and its present limitation

If h in T is coprime to e and L=ceil(e/k), then the low set at
t=(L-1)h contains {0,h,...,(L-1)h} modulo e. Taking U to be the k
successive shifts 0,Lh,...,(k-1)Lh covers every residue. Therefore a
real k-pass parent word has the unconditional bound

    c_parent<=R+K+2(ceil(e/k)-1)h.             (TC3)

More generally, several genuinely held child generators can provide
a multidimensional low-cost residue box; an explicit tiling by its
translates gives the same TC2 certificate. The one-generator TC3
typically only yields q^2/polylog(q) conductor for the target sparse
budget, which is insufficient for the bootstrap's exponent threshold.
The useful missing positive step is a structured multidimensional
cover of the actual child low-Apéry set, with its acquisition all paid.
