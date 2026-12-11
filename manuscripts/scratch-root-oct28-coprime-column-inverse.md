# Coprime column inverses on one original: a larger actual lower and a necessary retuning

2026-10-28, solo continuation. This replaces the restrictionB=1 modA
in the earlier inverse-column construction by a modular phase. It
credits `scratch-root-thinning-column-obstruction.md` for the existing
inverse-fiber/finite-locality strategy and its exact congruence-subcase
formula. The extension below supplies one compatible history for all
coprime jump ratios. It is not a sum of independently maximized passes.
No external novelty or Lean verification is claimed.

The resulting actual whole-word lower rules out CG5's particular
AB=Theta(logN) sparse candidate at its target scan-scale budget. It
does not rule out smaller bases or unrestricted Shellsort schedules.

## CI1. An exact inverse pass for every coprime jump

LetA>=2, q>=1, D>=2, gcd(A,Dq)=1, andQ=Dq. Put

    c=(D-1)(A-1)/2,
    s(i)=Q^(-1)i mod A in{0,...,A-1},
    T_(q,D)(i)=i+q[c-(D-1)s(i)].             CI1

The centerc is an integer: coprimality prevents bothA,D from being
even. The map commutes with translationA and preserves eachq-chain.
On a q-chain its index form has periodA with zero mean displacement.
Ifz is the chain index, its phase isD^(-1)z plus a constant. Reduction
moduloA shows the new index is that phase plus a constant; thus its
window residues form a permutation. It is a bijection on each entire
q-chain, with zero index flux.

Moreover the phase increases by one on a physicalQ-step. Consequently

    T(i+Q)-T(i) is eitherq orq[1+A(D-1)],     CI2

both positive multiples ofq.

LetY be a distinct affine-periodic array of periodA which holdsq-order.
ThenX=Y composed withT is sent EXACTLY back toY by one completeq-sort:
T permutes eachq-chain, andY is increasing along that chain. The zero
flux fixes the canonical output indices. Equivalently the finite
inversion-rank displacement of each token inT isT(i)-i, so each token
is restored to the required physical index. No intermediate state is
re-ranked. By CI2 the newX holdsQ-order; it also retainsA-order since
T(i+A)=T(i)+A andY(i+A)=Y(i)+A.

The phaseQ^(-1)i, rather thanq^(-1)i, is the essential correction for
generalD. WhenD=1 modA it reduces to the old construction.

## CI2. Each inverse has a large fee independent of the endpoint

Letell(A,D) be the number of outgoing inversions perA physical
positions of the normalized affine permutation

    sigma(z)=z+c-(D-1)(D^(-1)z mod A).

InX=Y composed withT, two positions in a q-chain are inverted exactly
when theirT images are reversed, becauseY holdsq-order. The phase
shift in different chains only permutes theA phases. Thus the actual
q-pass has exactlyell(A,D) moves perA physical positions, independent
ofq and of the particular admissible endpointY.

The sum of absolute displacements in one period ofsigma is

    F_period=(D-1)floor(A^2/4).

For a normalized affine integer bijection, a token's net displacement
equals its number of later smaller tokens minus its number of earlier
larger tokens. Summing absolute values givesF_period<=2ell. Hence

    ell(A,D)>=(D-1)floor(A^2/4)/2.            CI3

The standard retained semigroup<A,D> also gives
ell/A<=(A-1)(D-1)/2. Thus this inverse's fee density isTheta(AD),
with absolute constants, not a fresh worst input selected for a pass.
For evenA, the lower density in CI3 isA(D-1)/8.

## CI3. Compose all inverses before taking the original finite slice

Choose an integer chain

    1=q_0<q_1<...<q_L=P,
    D_j=q_(j+1)/q_j integer>=2,
    gcd(A,P)=1.                             CI4

StartY_0(i)=i, and construct, in increasingj,

    Y_(j+1)=Y_j composed withT_(q_j,D_j).

InductivelyY_j holdsq_j-order and has affine periodA with normalized
window sum. The initial sourceY_L holdsP-order andA-order. The actual
descending wordq_(L-1),...,q_0 restores these references in reverse
order, and every stage pays its ownell(A,D_j) on this SAME source.

The displacement is bounded before restricting the array:

    |Y_L(i)-i|
      <=sum_j q_j(D_j-1)(A-1)/2
      =(A-1)(P-1)/2.                        CI5

The sum telescopes. RestrictY_L to positions0,...,N-1 and rank those
original keys ONCE. They are distinct, and all comparisons and held
orders are unchanged. This is the ordinary original used below.

## CI4. Finite boundary loss also telescopes

AssumeN>=10AP. Before the actualq_j pass, both the finite and reference
arrays holdA andq_(j+1). Eachq_j-runner therefore holds normalized
ordersA,D_j. The two-generator conductor

    F_j=(A-1)(D_j-1)

implies that every inversion has chain lag less thanF_j. Thus a
token's inversion partners, and its net destination, are less than
F_j q_j physical positions away.

If the finite and reference inputs agree on an interval, their outputs
agree after trimming at most2F_j q_j at each end: the reference source
of a protected output is withinF_j q_j, and every possible inversion
partner of that source is within anotherF_j q_j. Both arrays' retained
orders exclude inversions with more distant positions. The finite
inversion-rank formula then gives the identical destination and key.

Beforeq_j, the accumulated agreement margin at either end is at most

    E_j=2 sum_(l>j)F_l q_l
       =2(A-1)(P-q_(j+1)).                  CI6

Outgoing inversion counts in the reference areA-periodic, with mean
ell(A,D_j)/A. Counting starts whose entire inversion span remains
inside the agreement interval, and discarding at most one period,
gives

    W_(q_j)>=ell(A,D_j)/A
       *[N-2E_j-F_jq_j-A]
      >=(N-5AP)ell(A,D_j)/A.                CI7

All of these fees belong to the actual successive finite states.
Summing and usingN>=10AP proves

    W >= N/(2A) sum_j ell(A,D_j)
      >= N floor(A^2/4)/(4A) sum_j(D_j-1).  CI8

Conversely, every finite input holdingA andP has the standard upper
N(A-1)/2 *sum_j(D_j-1) on this word. Thus the worst merger cost on
this retained-input class isTheta(N A sum_j(D_j-1)), uniformly under
the finite-size premise. Active scans areTheta(NL), and comparisons
lie between moves and moves plus scans. SinceD_j-1>=1, their worst
order on this active column is the same. Extra requests still have
their own actual scan/comparison costs.

## CI5. Arbitrary omissions, ordering and repetitions within the column alphabet

Fix coprimeA,B>=2. Consider ANY input-independent word containing1,
whose nonvacuous requests are either multiples ofA or powers ofB.
This includes every submask and every ordering of the coarse grid
{A^aB^b<N}. LetK>=1 satisfy10A B^K<=N and putP=B^K.

Extract the actual strictly decreasing record powers belowP, ending
in1, and appendP as a virtual initial boundary. Their ascending
exponents0=e_0<...<e_L=K give the chainq_j=B^e_j in CI4, with
D_j=B^(e_(j+1)-e_j). Construct the ONE original using that chain.

EveryA-multiple request is inert throughout becauseA-order is held
and preserved. EveryB-power at leastP is initially held and remains
held. Between two new record minima, every otherB-power is a multiple
of the last held record and is therefore inert. Thus the actual word
on this original has EXACTLY the effective descending history used
in CI7; no request order is silently changed.

Since B^d-1>=d(B-1),

    sum_j(D_j-1)>=K(B-1).

Consequently

    worst W >= N floor(A^2/4)/(4A) K(B-1).   CI9

For evenA this isN A(B-1)K/16. The input may depend on the word's
record chain; this is NOT a universal original for all orderings.
Every original is defined before the first request, and all inert
passes' actual comparisons/scans remain in the word.

TakeK=floor(log_B(N/(10A))) when positive. If ln(AB)=o(lnN), this
givesOmega(NAB lnN/lnB). The same word also lies in the alphabet of
B-multiples and powers ofA; using a separate legitimate original with
the roles reversed gives the uniform necessary lower

    worst W=Omega(NAB lnN/min(lnA,lnB)).      CI10

Here we take the larger of two worst-input lower bounds, never their
sum. In particular this lower survives arbitrary ordering, omissions
and repetitions of cells from the coarse grid.

## CI6. CG5 and the retuned full grid are excluded

CG5 in `scratch-root-oct28-coarse-grid-exact-ray.md` chose
A,B=Theta(sqrt(logN)), soAB=Theta(logN) and
lnA,lnB=Theta(loglogN). CI10 proves on actual whole ordinary histories

    worst W=Omega(N(logN)^2/loglogN).         CI11

This exceeds its proposed scan-scale budget
N(logN)^2/(loglogN)^2 by an unbounded factor. The same lower holds
for every submask/reordering of that coarse-grid alphabet containing1.
The failure is now an actual common-history lower, not the earlier
individual-pass upper-certificate barrier.

For balanced log-scale bases, CI10 shows that a putative scan-scale
worst upper requiresAB=O(logN/loglogN). This suggests the following
necessary retuning, NOT a claimed successful upper:

    h0=ceil(log_2 N),
    ell0=max(1,floor(log_2 h0)) forN>=2,
    q=max(3,floor(sqrt(floor(h0/ell0)))),
    A=largest power of2<=q,
    B=largest power of3<=q.                  CI12

Use the empty word forN1, and the full coarse grid for
N>=2 in any divisibility-linear-extension order. ThenAB=Theta(logN/loglogN), and the actual scan bill is still
Theta(N(logN)^2/(loglogN)^2).  The full-grid frontier/rectangle theorem in
`scratch-root-oct28-coarse-grid-frontier.md` and
`scratch-root-oct28-product-grid-rectangle-extraction.md` now excludes
CI12: choose an origin rectangle with (10A^mB^K\le N).  Every outside
grid request is a multiple of (A^m) or (B^K), so one actual input pays

    Omega(N A B (log N)^2/(log A log B))

which is Omega(N(logN)^3/(loglogN)^3) at the CI12 base scale.  The exact
ray-hole upper CG4 remains valid, but it is no longer the relevant boundary
for this full-grid family.

The general all-schedule moves optimum and matching comparison/TOTAL
objective remain open; arbitrary non-grid supports are not covered by this
correction.

## CI7. Independent finite and symbolic checks

`verify_root_oct28_coprime_column_inverse.py/.json` first checks176
periodic inverse histories with484 actual periodic passes, including
both even and oddA and ratios not congruent1 moduloA. It independently
computes periodic inversion counts and destinations, verifies exact
restoration, normalized bijections, entry orders and CI3.

It then executes16 complete ordinary coarse-grid histories at lengths
10AP and10AP+1, checking every inert request, each active fee and45386
protected ordinary-to-raw value identities. Thirty further histories
use arbitrary omissions, random/increasing order, repeats and1 first:
524 real passes and41061 protected value checks. These include actual
skipped-level ratios and verify the shared-original CI8--9 bounds.
All ordinary histories finish sorted, with literal W/C/scans recorded.

Twelve production-parameter cases, N=2^32,...,2^1024 for both CG5 and
CI12, execute the exact finite-period inverse and check integer size
premises only. They do NOT construct length-N arrays or claim giant
ordinary histories. The analytic boundary proof supplies that scope.
Final verification exits0. Registered/frozen sources are unchanged.
