# Conditional extremal rank cycles have explicit spatial periodic witnesses

2026-10-15. Root alone. Reuses430's exact conditional rank graph and
cycle duality,332/348's general affine-window representation, and307's
whole-original-input adjacent-numeric-label Lipschitz bound. New work:
an explicit cycle-to-spatial-period dictionary, finite boundary transfer
by bounded rank permutations (not telescoping infinite restrictions),
and a strict obstruction to limiting test periods to the gap lcm.
No priority claim for periodic words, affine permutations or cycle means.
Not Lean-verified; unrestricted Shellsort matching remains OPEN.

## A closed rank walk determines a concrete affine spatial bijection

Fix cofinite retained S=<A>, q=min A, and a whole fixed suffix Q. Use
430's normalized q-count graph with actual SMALLER-endpoint fees G_Q.
Let Gamma be ANY nonempty closed legal rank walk of length p, with
starting normalized counts a and color word r_0,...,r_(p-1).
Every color occurs h=p/q times, since the raw final counts are a+h*1.
Write k_(r,s) for the step index of the s-th occurrence of color r,
with0<=s<h. For EVERY integer j write j-a_r=ht+s, and set

    X_(r+qj)=p*t+k_(r,s)+A0, A0=sum_r a_r.        (1)

All integers on both sides are allowed, including negative j,t. This
is a bijection Z->Z: each step index0,...,p-1 occurs once and all its
p-translates fill one numeric residue. Its spatial rule is

    X_(i+p)=X_i+p.

The mean displacement on a p-window is0. Indeed the unshifted p rank
events k=0,...,p-1 occur at physical sites r+q(a_r+s); their site sum
is p(p-1)/2+p*A0, while their unshifted key sum is p(p-1)/2. Adding
A0 gives exactly zero mean displacement. This centering does not
alter any comparison or cost.

At threshold A0+pt+k, the q-chain cutoffs are exactly
a+ht*1 plus the occurrence counts in the first k colors. Their
normalizations are the states on Gamma, including across its seam.
They satisfy EVERY retained ideal inequality. Thus X is genuinely
S-sorted at ALL integer sites, not merely along the sampled cycle
positions. Formula(1) gives the full numerical residue permutation;
it need not be a common residue shift or an affine-linear character.

Let T=max a. Directly at the defining event sites,

    |X_i-i|<=p+qT+A0<=p+2qT,

and periodicity gives a uniform bounded displacement everywhere.
The safe module computes the actual smaller bound from its window.
Its primitive spatial period may be a PROPER divisor of p and need
not be a multiple of the old modulus q. The common old-q rank period
is the lcm of this spatial period and q, which can be longer.

## Whole-word density agrees with the complete cycle fee

For one rank event, its smaller keys form the corresponding infinite
q-chain ideal. Removing a common LOW prefix gives the SAME normalized
marked configuration used to define G_Q; actual moves are invariant
under this prefix translation, as306/430/434 prove. Therefore the
total marked charge of p consecutive ranks is exactly

    C_Gamma=sum_(e in Gamma)G_Q(e),
    lambda_Gamma=C_Gamma/p.                      (2)

This is a whole actual Q-history on one X. Each successful move is
assigned once to its smaller rank. Its cost per spatial period p is
also C_Gamma by the same rank/position periodicity. Individual
checkpoints keep a GENERAL affine residue permutation, as332/348
require; holding it fixed to the initial residue map would be wrong.
The implementation independently sorts each infinite residue cycle
and counts its affine inversion pairs to crosscheck(2), not assuming
the symbolic rank-cycle fee as an output value.

## A finite-N transfer with explicit bounded rank permutations

Let x_N be rank compression of X_0,...,X_(N-1). For N>=qT, put

    t=floor((N-qT)/p), s=N-qT-tp, 0<=s<p.

Construct the actual finite rank-path input z_N: assign the first A0
ranks to B(a) in increasing physical-site order; repeat Gamma t times;
then fill every remaining hole below N by increasing larger ranks.
This is430's legal finite input, now tied explicitly to(1).

On the middle tp cycle sites, x_N and z_N are EXACTLY equal: both
carry consecutive ranks A0,...,A0+tp-1 in the order prescribed by Gamma.
All earlier B(a) sites have raw X values below A0; all remaining sites
have raw X values at least A0+tp. Their finite rank compression is
therefore confined to the bottom A0 and top qT+s-A0 rank intervals.
Hence x_N and z_N differ only by permutations within those TWO bounded
rank intervals. No raw infinite output is substituted for a finite pass.

By307, adjacent numeric LABEL swaps change the actual move cost of
ANY fixed whole Q by at most1. Thus

 |W_Q(x_N)-W_Q(z_N)|
    <=binom(A0,2)+binom(qT+s-A0,2).               (3)

This is a same-N finite-input statement, independent of Q's number
of passes. The z_N prefix and final-hole fee depend only on s, not t,
by common LOW-prefix translation. They equal the whole actual Q fee
on the corresponding zero-cycle input of length qT+s, and are bounded
by binom(qT+s,2) using ordinary inversion descent. Consequently

    W_Q(x_N)=lambda_Gamma*N+O_(q,T,p,Q)(1),
 |W_Q(x_N)-lambda_Gamma*N|
    <=2 binom(qT+p,2)+lambda_Gamma*(qT+p).        (4)

The displayed loose bound covers N<qT too by W<=binom(N,2). It is
explicit, independent of N, and MUST NOT be treated as uniform when
the cycle/old constraints grow with the original input length.
For comparisons, old q-order is held at every actual finite stage,
so430's sum of record counts is at most D_Q=sum_g lcm(q,g). Therefore

    C_Q(x_N)=(lambda_Gamma+|Q|)N+O(1),
 |C_Q(x_N)-(lambda_Gamma+|Q|)N|
    <=the bound in(4)+D_Q.                       (5)

Vacuous passes and arbitrary N residues are included. These are
actual finite insertion costs, not just periodic inversion inventories.

## Complete periodic witnesses for a fixed cofinite conditional problem

Choose a maximum-mean simple cycle of430. It has p<=|V_S(q)| and
lambda_Gamma=rho_(S,Q). Formula(1) and(4) prove that one explicit
spatially periodic affine source attains the full conditional leading
worst-input price, including for arbitrary finite truncation lengths.
Conversely ANY S-sorted affine periodic bijection with period P gives
a closed normalized rank walk after lcm(P,q) ranks. Its actual density
cannot exceed rho. Thus

 rho_(S,Q)=max{density on S-sorted affine periodic sources of period
                    P<=|V_S(q)|},                (6)

where choosing the constructed common period p suffices; a primitive
period may be smaller. This is a conditional completeness statement
with a finite but potentially exponential parameter bound. It does
not say a small fixed period suffices uniformly across scales or for
the original unconstrained-entry problem. In particular all previous
finite capacity and acquisition restrictions remain essential.

## Old-modulus and gap-lcm period restrictions can both miss the maximum

For S=<4,5>, Q=(3,2,1),430's critical20-edge rank cycle becomes the
primitive FIVE-period source

    X_0,...,X_4=(2,5,-2,1,4), X_(i+5)=X_i+5.

Its actual periodic outputs on gaps3,2,1 are respectively

    (1,3,0,2,4), (0,2,1,3,4), (0,1,2,3,4),

with moves per5 sites4,2,1: complete density7/5. The critical rank
period is lcm(5,4)=20, explaining why ALL4-edge loops only reached
5/4 in430. A period4 affine source is not a complete test class.

More significantly, use the same entry S=<4,5> and fixed
Q=(7,6,3,1). An all-edge rational dual and a critical36-edge rank
cycle certify rho=13/9. The corresponding primitive NINE-period source is

    (5,1,-3,2,7,8,3,4,9), X_(i+9)=X_i+9.         (7)

It is truly4- and5-sorted, and its periodic whole-word fees are
2,2,3,6, totaling13 per9 sites. The gap lcm is

    L=lcm(4,5,7,6,3,1)=420,

which does NOT contain this period's factor3^2. Every affine source
whose spatial period divides L is also L-periodic. Its period move
count is an integer, so its density is an integer multiple of1/L.
The universal conditional upper rho=13/9 therefore forces

    density_(period divides420)
         <=floor(420*13/9)/420=101/70
          <13/9, with gap1/630.                 (8)

This is a rigorous STRICT loss of that entire test class, not just
failure to locate the correct lift in a numerical search. Even an
arbitrary numerical residue permutation with period dividing420
cannot attain the real price. Its finite boundaries cannot repair
the asymptotic gap, by the actual finite transfer(4).

An endpoint Fourier/Green analysis may choose a larger common period
that includes9, such as1260; the result does NOT invalidate such an
enlarged lattice. It shows only that taking the lcm of the executed/
retained gap values is NOT automatically a complete source period.
All-divisor atoms of that insufficient period would still miss the
additional period if the analysis FIRST restricts input fields to that
periodic source class. This does not rule out a general all-input
potential merely because it uses some L-residue observables: such a
potential could retain nonperiodic heights or larger history variables.
The strict loss concerns the stated source-period restriction itself.
The denominator obstruction uses exact prices;
it does not prove a new lower against every possible Shellsort word.

## Independent verification

The new standalone verifier remeasures4282 graph edge prices by literal
numeric insertion before certifying the critical cycles. It constructs
52 explicit spatial sources, including39 rotated noncritical closed
walks, checks3790 retained spatial sites and140 independent periodic
physical pair counts,6880 literal finite raw protected checkpoint
sites,721 all-length periodic restrictions and675 EXACT finite
cycle-plus-boundary identities. The24 divisors of420 all satisfy the
strict quantization upper, and an explicit finite-length limit returns
UNKNOWN without a fabricated input. All checks pass. Earlier frozen
verifier drivers are not imported or modified. The all-size proof is
the explicit rank-slot dictionary plus307's bounded-label-permutation
transfer, not a numerical density extrapolation.

## Remaining main obligation

430 already supplied finite rank-cycle witnesses. The new advance is
their explicit SPACE-period representation, its finite-input boundary
dictionary, and the strict source-period limitation relevant to actual
Fourier/Green tests. The graph/cycle completeness still retains the
hard growing-parameter optimization. A matching global result needs
uniform occupation control for all relevant periods, actual paid
prefix acquisition and whole-tail dual regeneration, plus all-N scans/
comparison transfer. No such final budget is established here.
The secondary uniform-random-INPUT expected TOTAL question also remains
OPEN: these extremal periodic inputs are not a uniform input law.
