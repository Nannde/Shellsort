# A scan-critical support can reject every large triangle resonance

2026-10-14. Root working alone. Probabilistic existence of a FIXED
support, not an all-input Shellsort cost upper, not Lean-verified.
The main all-word matching problem and secondary average-time question
remain open. Standard AM-GM, residue counts and union bounds are used.

## Construction and precise exclusion scope

Let integers R>=256, J>=4, N=R^J, T=256R^2. For k=1,...,J-2,
put h=R^k, m=4k. Include anchors h,h+1, and independently choose
one uniformly random integer in EACH of the m cells partitioning
[h,2h) by endpoints h+floor(rh/m). Include gap1. Choices are made
before inputs; a realized support is fixed and may be executed in
any order. There is no random choice based on an actual array.

All gaps are legal and<=N/2. Samples in different cells/bands are
distinct; anchors can duplicate at most two samples per band. Thus

    1+2(J-2)^2 <=|S|<=1+2J(J-2),

and once-per-gap scans are Theta(NJ^2). With probability at least
1-1/(R^2-1), the support has the following simultaneous property:

For EVERY integer16<=d<=N/T and EVERY t=1,...,d-1, there is some
g in S with g>=d whose necessary triangle admission fails:

    floor(T ||tg/d||)>floor((g-1)/d).                   (1)

Therefore some deterministic support with this property exists. It
excludes ALL finite common triangle sources of amplitude A>=T, period
d with dA<=N, and nonzero character t, initially sorted at the ENTIRE
larger support {g>=d}. This includes the exact floored triangles, not
only the conservative Lipschitz sufficient test used in the lab.
It does not exclude other source shapes, smaller amplitudes, different
success thresholds M, or actual large costs without an inert-large
source. It gives no actual all-input movement or comparison upper.

## Why actual triangle sortedness requires (1) to fail

For the integer triangle F_r=floor(A min(tr mod d,d-tr mod d)/d),
take the residue r=-g mod d. Then

    F_r-F_(r+g)=floor(A ||tg/d||).

Sorted raw keys X_i=i+dF_(i mod d)-sum F require each represented
gap arc's drop<=c_g=floor((g-1)/d). At the band used below, g<2h
and d<=h<=N/R^2; hence g+d<3N/R^2<N. Every residue arc is actually
represented inside the finite array. Thus finite held large-gap order
requires floor(A||tg/d||)<=c_g. Since A>=T, condition(1) rejects it.
This is a necessary exact drop test, not a source-finding heuristic.

## Two adjacent anchors force a long phase orbit

Fix any d in range. Choose the smallest positive j with h=R^j>=d.
Then j<=J-2 and h<=Rd. The chosen band has anchors h,h+1>=d.
Write D=d/gcd(t,d) and reduced phase numerator u coprime to D.
If either anchor violates the necessary floor admission, the support
already rejects this character, with probability1.

Otherwise T||th/d||<c_h+1 and T||t(h+1)/d||<c_(h+1)+1.
Both allowances are<=R. Circular triangle inequality gives

    1/D<=||t/d||< (2R+2)/T <=3R/T,
    D>T/(3R).                                         (2)

This pays the small-divisor escape. No assumption of prime d or a
coprime character is made; ALL divisor atoms are included.

## Exact density and stratified sampling bound

For a sampled g in[h,2h), c_g<2h/d<=2R. To pass its necessary floor
test, its phase must lie within eta=3R/T of an integer. Among the D
equally spaced phase residues, at most2 eta D+1 are in this arc.
Multiplication by u permutes residues mod D. A full integer band of
length h contains at most ceil(h/D) copies of each residue. Since
D<=d<=h and(2) holds, the fraction rho of accepted band integers is

    rho <=(2eta+1/D)(1+D/h)<18R/T.                     (3)

Cell lengths differ by at most1. Their common minimum is floor(h/m)
>=h/(2m), because h>=2m. If p_r is the accepted fraction within cell
r, summing accepted counts across the disjoint cells gives

    (sum_r p_r)/m <=2rho<36R/T<1/R.

The independent cell choices pass ALL their tests with probability

    product_r p_r <=[(sum_r p_r)/m]^m <=R^(-4j).        (4)

Stratification does not assert independent phase coordinates or fresh
random actual inputs. It is just independent sampling of fixed gaps;
the AM-GM count keeps all cell-size errors paid.

## Union over ALL periods and ALL characters

In the d interval assigned to band j there are fewer than h choices
of d and at most h choices of t. By(4), the probability that ANY
admissible pair survives this band's anchors and samples is at most

    h^2 R^(-4j)=R^(-2j).

Sum j=1,...,J-2. The sum is less than1/(R^2-1)<1. This proves the
claimed simultaneous existence and probability bound. The family is
finite for each N; a successful realization is ONE fixed support,
not a gap word selected separately for every input or threshold.

## Meaning for the full research goal

On K=2^s, s>=3, R=2^K, J=R^2/K, N=2^(R^2), T=256 log2 N.
The support/scans have the Poonen critical order, and all large
common triangle resonances in the stated range are rigorously absent.
This establishes that the triangle obstruction can genuinely be
escaped at the right inventory order; it is not universal proof of
super-NlogN moves. Midpoint arithmetic from375 is avoided by allowing
full cell choices and adding adjacent anchors to control short orbits.

No new candidate cost upper follows. Non-triangle lifts, other periods
with smaller source amplitude, M different from d-1, rank/traffic
incompatibilities, and accumulated actual fees remain unbounded. The
next meaningful issue is those actual histories, rather than proving
more absence of one selected source family.

For the secondary average TOTAL NlogN direction, this support already
has super-NlogN deterministic scanning on the critical subsequence.
Thus it is a main-direction move/comparison investigation, not an
average-time candidate. No random-input expectation is used here.

## Independent verification scope

The independent verifier enumerates modular arc counts and unequal
cells, checks AM-GM probability products with exact rationals, verifies
finite represented-residue necessity, and exhausts all characters at
selected large periods of bounded explicit supports. It distinguishes
selected finite character checks from the all-period analytic union
bound. It does not import old constructors, laboratories or verifiers,
and does not claim all-input sorting cost bounds.

Completed independent audit:339 modular-density cases and339 exact
stratified probability products;15584 represented finite residue
checks;124 support/probability parameter cases. At21 selected large
period cases,3145707 characters were exhausted; only12 passed their
two anchors and all were rejected by the sampled band. These finite
supports and selected periods are saved explicitly; no sampled support
is called an independently all-period certified realization. The
all-period existence result is supplied by the analytic union bound.
