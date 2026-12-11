# Multiplicatively dense records force super-N-log-N moves on the atom source

2026-10-11. Independent analytic continuation; all registered files and
shared manuscript unchanged. This proves an order-dependent asymptotic
lower for a specified source and specified record profiles, including
the descending Pratt 2^a 3^b profile. It does not prove a universal
super-N-log-N lower for arbitrary gap orderings or a particular log-squared
rate. No asymptotic claim is inferred from Counter computations.

## 1. Record mesh and exact source hypothesis

Let G={1=g_1<g_2<...} be an unbounded set of positive integer gaps.
Define its multiplicative tail mesh

    delta(T)=sup{p/q-1: q,p consecutive in G, q>=T}.

Assume delta(T)->0 as T->infinity. On N positions let H=floor(N/2)
and use the fixed source A_H=(1,3,...,2H-1,0,2,...,2H-2), with identity
padding. Consider any actual word whose strict running-minimum records
below H+1 are exactly G intersect [1,H] in decreasing order. Arbitrary
larger prefixes and nonrecord insertions are allowed. Descending G
intersect [1,N) is one such word.

**Dense-record theorem.** On this same source,

    W_Q(A_H)/(H ln H)->infinity.                 (DR1)

Consequently the worst successful-move count on this ordering family
is omega(N log N). The proof uses the closed atom fragmentation and
an entropy coefficient tending to zero; it does not mix inputs or
count failed comparisons.

## 2. A small entropy payment at every sufficiently large active atom

The exact prior fragmentation lemma says that an active atom A_h at
gap q, h=a*q+eta, becomes (a+1) A_eta atoms, a A_(q-eta-1) atoms,
and 2a singletons, at actual cost q*a*(a+1)/2. Every atom before a
record q has half-size h<=q_previous-1.

Fix T large enough that epsilon=delta(T)<=1/e. For record q>=T,
q_previous/q<=1+epsilon. The first effective record also satisfies
this: its previous artificial barrier H+1 is no larger than the next
G-element above the largest G-element at most H. Thus every active
atom satisfies

    q<=h<(1+epsilon)q,
    a=1, eta=h-q, u=eta/h<=epsilon.

Its actual descendants are two A_eta atoms, one A_(q-eta-1) atom,
and two singletons. Give an atom of physical size m potential m ln m,
and a singleton potential zero. The five normalized physical masses,
with zero-size pieces omitted, are

    u,u,v,1/(2h),1/(2h),
    v=(q-eta-1)/h=1-2u-1/h.

For 0<=u<=epsilon<=1/e, -u ln u<=epsilon ln(1/epsilon), and
-v ln v<=1-v=2u+1/h. Therefore

    DeltaPhi<=2h[2epsilon ln(1/epsilon)+2epsilon
                 +(1+ln(2h))/h].

The actual cost is q, and h/q<=1+epsilon. Since
(1+ln(2h))/h decreases for h>=1, every active atom at q>=T obeys

    DeltaPhi/W<=c(T):=2(1+delta(T))[
        2delta(T) ln(1/delta(T))+2delta(T)
        +(1+ln(2T))/T].                         (DR2)

Here 0 ln(1/0) is interpreted as zero. The crucial conclusion is
c(T)->0. This is stronger than the earlier constant 4 ln 5 payment.
Inactive atoms have zero cost and zero potential change; different
actual atoms use disjoint successful events, so the same coefficient
bounds the entire complete pass.

## 3. Keep the low-gap tail out of the estimate

Let P_T be the smallest element of G at least T. For H>=P_T, execute
the actual record prefix through gap P_T, including any intervening
nonrecords. Every record in that prefix is >=T, so DR2 applies.
After its last pass, every remaining atom has half-size<P_T. Their
physical masses still total 2H, including singletons, so their total
potential is at most

    2H ln(2P_T).

The original potential is 2H ln(2H). Hence the already-executed prefix
alone pays

    W_prefix>=2H[ln(2H)-ln(2P_T)]/c(T).          (DR3)

The arbitrary later passes can only add successful moves. For fixed
T, P_T is fixed independently of H, so

    liminf_(H->infinity) W_Q(A_H)/(H ln H)>=2/c(T).

Taking T arbitrarily large proves DR1 because c(T)->0. No bound on
atom Counter growth or finite-data fit is needed. This also shows why
one global maximum record decrease loses the effect: the large-atom
entropy has to be paid at many increasingly fine multiplicative steps.

## 4. The descending Pratt gap set has vanishing mesh

Take G={2^a 3^b:a,b nonnegative integers}. Let alpha=ln3/ln2,
which is irrational: a rational alpha would imply an equality of a
positive power of 3 and a positive power of 2.

For any eta>0 there is a finite B such that the points
{b*alpha mod 1:0<=b<=B} have maximum circular gap<eta. An elementary
construction is available: pigeonhole fractional parts gives k with
0<||k*alpha||<eta. Multiples j*k*alpha walk around the circle by a
step of that small absolute size (in either direction). Taking finitely
many of them gives circular gaps at most that step; all their indices
are nonnegative and bounded by some finite B.

Let t=log_2 R be sufficiently large that t>=B*alpha. Choose b<=B
whose fractional part lies immediately below t mod 1 in circular order,
with backward gap<eta. Set a=floor(t-b*alpha)>=0. Then

    t-eta<=a+b*alpha<=t,
    R/2^eta<=2^a 3^b<=R.

Thus every sufficiently large real R has a Pratt gap in the interval
[R/2^eta,R]. For consecutive large Pratt gaps p>q, apply this to R<p
and then let R approach p from below. It follows that p/q<=2^eta.
Since eta is arbitrary, delta(T)->0.

The records of the actual descending Pratt word G intersect [1,N)
are exactly its gaps. Its effective records below H+1 therefore meet
section 1, and the fixed atom input satisfies

    W_(descending Pratt)(A_floor(N/2))=omega(N log N). (DR4)

More generally the theorem tolerates arbitrary insertion of nonrecord
gaps into this record profile, because the closed atom source makes
those full passes inert. It does not apply to a permutation of Pratt
gaps which changes the strict record profile.

## 5. What the result does and does not quantify

The lower is a proved little-omega statement. The finite-net argument
supplies no claimed log-squared, log-log, or Diophantine convergence
rate. Earlier dyadic source schedules still attain O(N log N): their
record ratios stay near 2, so the mesh hypothesis fails. This is
consistent with the fixed source's optimum over all schedules being
Theta(N log N), while specified sufficiently dense descending record
families cost asymptotically more.

The exact AT fragmentation is required here. General two-color
interleavings need not preserve their color streams after a pass, and
an arbitrary original permutation is not assumed to follow this orbit.
All lower payments concern one original N-token permutation and its
actual complete insertion history.

## 6. Audit

The accompanying verifier checks the local DR2 entropy inequality on
actual atom transitions, actual finite descending Pratt trajectories,
the prefix potential bookkeeping, and the finite rotation-net covering
calculation. Its finite meshes are implementation checks, not proofs
of a limiting rate. The vanishing mesh and little-omega conclusions
follow from the analytic arguments above.
