# A fixed denominator-clearing frame restores the whole-word dense-lift obstruction

2026-10-28. This extends the existing GI whole-word construction to the
specific consecutive-geometric dense lift DL1. It does not apply to all
Shellsort schedules. The unrestricted optimality goal remains open.

## DC1. The real word stays fixed

Use the original N-dependent DL/P87 word, with h0=ceil(log2 N),
B=h0^(1/4+o(1)), R=h0^(1/100+o(1)), rho=h0^(1/20+o(1)), and
K=floor(rho/8). The integer unit update at every anchor transition is

    Lambda=rho-sum_(a=1)^K B^a.

All actual anchors, offsets, old acquisitions, and the final gap one
remain those of that same word. Only the coordinates used to define a
hard original input will change. The DL positive parent and entry-stock
identities remain valid.

Fix the even ABSOLUTE constant A=200. Define

    D=(B-1)^A,
    Z=(B-1)Lambda=-B^(K+1)+(rho+1)B-rho,
    C_A=(A+1)*binom(A+2,2)*(4A+1).

At a selected row of anchor H and actual unit c, use the odd reference
unit c_ref=c*D^(-1) modulo H. It is an analytical coordinate, not a new
executed gap table. Let M be the largest power of two at most
R/(64 C_A). For sufficiently large N, M>=4 and M divides B. In particular
M=Theta(R), where its small implicit constant is independent of N.

## DC2. All recent old translations have bounded digit complexity in this frame

An actual older offset of depth k and place B^j translates the reference
coordinate by

    D Lambda^k B^j modulo H.

For 1<=k<=A the EXACT integer identity is

    D Lambda^k=(B-1)^(A-k) Z^k.                 (DC1)

Expand the binomial and trinomial on the right without collecting terms.
There are at most (A+1)binom(A+2,2) signed monomials in B. Each coefficient
has absolute value at most 6^A B^A, since rho+1<=B. Because 6<2^3<=B^3,
each coefficient has at most 4A+1 ordinary base-B digits. Thus DC1 has a
representation as a sum of at most C_A SIGNED nonzero digit terms
epsilon*b*B^l, 1<=b<B. Positions can be extremely high and different
terms can cancel; neither affects the upper bound. No claim that its
canonical digit expansion is sparse is required.

Multiplying by B^j and reducing modulo the dyadic H preserves the same
term bound: powers above the top vanish, and a coefficient at the
possible partial top reduces to at most one smaller digit. Negative
terms remain signed terms. This bound is independent of K and the
number m=ceil(log_B H) of physical digit positions.

## DC3. An exact expensive inverse of every block endpoint holds the whole old prefix

Use RF6's arbitrary-reference inverse theorem, selecting every full
base-B digit. The actual g_j=H+(c B^j mod H) has leading reference unit
D mod M=1, since M divides B and A is even. Its runner phase is therefore

    z_j(i)=floor((c_ref^(-1)i mod H)/B^j) mod M.

The permutation p fixes 0 and M-1 and reverses 1,...,M-2. Set

    pi_j(i)=i+g_j[p(z_j(i))-z_j(i)].

These maps need not commute. Their ordered composition applies the
higher maps first, so lower phases stay unchanged until their own map.
Consequently its exact displacement is nevertheless

    Pi(i)=i+tau(u(i)),
    tau(u)=sum_j g_j[p(u_j mod M)-(u_j mod M)]. (DC2)

For ANY rank-separated repetition Y of ANY ordinary H-permutation y,
X=Y composed with Pi is an integer bijection of the line. The actual
descending row sends X exactly to Y and pays

    W_row_per_H=H |J| Inv(p)/M >= H(m-1)M/16.  (DC3)

This follows by reconstructing the actual row backwards: lower inverse
fields commute with each higher physical gap translation. No change of
the executed row or substitution of a different intermediate input is
involved. The source has |X(i)-i|<=H(1+2mM), uniformly in y.

Every full-digit summand of tau is zero at that digit's two outer
endpoints 0 and B-1. Adding or subtracting one digit term changes its
own summand and at most one stopping summand; all intervening carry or
borrow resets contribute zero. Its change is at most 8HM. Applying this
bound successively to the signed terms of DC1 gives, for k<=A,

    |tau(u+D Lambda^k B^j)-tau(u)|<=8HM C_A<=RH/8.

The genuine physical old gap G is at least R^k H>=RH. Hence
Pi(i+G)-Pi(i)>=7G/8>=H. This statement is uniform in all phases and y.

For k>A no digit representation is needed. The total displacement
range gives |tau(u')-tau(u)|<=4HmM. Since m<=h0 and M<=R/(64 C_A),

    4mM<=h0 R/(16 C_A),
    G/H>=R^(A+1).

Here R^A=h0^(2+o(1)), so eventually 4mM<=R^(A+1)/2. Thus again
Pi(i+G)-Pi(i)>=G/2>=H. Old anchors and offsets whose places are at
least H have zero reference shift and satisfy this directly.

Since Y orders every pair separated by at least H, X holds EVERY actual
older gap. In particular the entire old prefix is inert on this same
original source. All its scans and comparisons still take place.
This establishes the uniform endpoint-dependent fiber required by GI;
it is stronger than merely finding a coordinate with sparse recent shifts.

## DC4. The existing finite export and fixed-word recursion now apply

GI3's proof uses the exact current endpoint, the uniform original raw
envelope, the row length T<=m+1, and old-prefix inertness. All four are
proved above. It does not require the individual inverse maps to commute
or the reference unit to be the actual row unit. Therefore a finite
original restriction of length L, ranked once, has globally separated
retained H-blocks of the prescribed endpoint y and loses a fraction at
most

    epsilon<=70 H m^2 M/L.

Every later real numeric gap acts inside each such block exactly as on
the isolated child y. Boundaries remain in the array; their additional
work is nonnegative. The same protected periods pay the current fee
DC3. These are the hypotheses and conclusions of GI3--4, with no new
boundary argument suppressed.

Use GI5's ORIGINAL global anchor calendar in [h0/4,h0/2], spaced by at
least 8 log2 h0 in exponent. There are Omega(h0/log h0) selected rows;
each has m=Omega(h0/log h0), and M<=h0. The first anchor is at most
2^(h0/2), and each child/parent ratio is at most h0^-8. Total retained
mass is at least one half for sufficiently large N.

Define child endpoints from the bottom up using the same N-dependent
word and the uniform fiber DC3. This defines ONE ordinary original
permutation x_N. GI's compatible recurrence yields

    W_word(N,x_N)=Omega(N M h0^2/(log h0)^2)
                 =Omega(N R h0^2/(log h0)^2).  (DC4)

Actual comparisons and TOTAL inherit this bound because C>=W. Thus
this consecutive-geometric dense-lift P87 word also exceeds its proposed
O(N h0^2/(log h0)^2) total budget by an unbounded factor. Its physical
old-to-new digit coupling really is dense, and DL4 correctly refutes
the old-coordinate source; the new fixed reference frame produces a
different compatible source.

## DC5. Scope of DC1--4

The proof above covers the specified fixed Lambda and fixed polynomial R.
It does not automatically cover arbitrary changing dense polynomials,
helpers, different valuation rows, or all fixed Shellsort schedules.
DC7 below separately extends the joint bound to varying physical ratios
with one fixed geometric Lambda. The choice A=200 deliberately uses
R=h0^(1/100+o(1)); it is not a uniform theorem for every R>=2.

More generally the same method can be tested when a fixed odd
denominator clears a bounded number of recent historical transitions
into bounded signed-digit complexity and genuinely older physical
gaps pay the full displacement envelope. No such general condition is
asserted for arbitrary schedules. In particular a failure to find a
clearing denominator would not itself prove a positive cost bound.

The main matching worst-case problem remains OPEN. DC4 is a whole-word
counter to one proposed architecture, not its resolution.

## DC6. Fresh checks and proof review

Root's `verify_root_oct28_dense_reframe_calendar.py/.json` completed with
exit zero. It verifies 672 exact uncollected polynomial expansions,
60,096 signed-digit terms, and 6,048 modular shift identities including
partial top digits. Eight separate production-parameter calendar cases
check the exact constant C_A=3,268,481,301, dyadic M selection, true
parent guard, recent/deep history inequalities, original-N selected
anchors, retained-mass bound, and positive normalized lower coefficient.
The first symbolic case uses log2(h0)=4096 and M=4. Those enormous
arrays are not materialized or claimed executed; this is an exact
integer audit of the all-parameter proof.

The algebra lane independently read DC1--5 and accepted its signed
expansion, partial-top reduction, ordered inverse, and fixed-word finite
recursion arguments. This is internal independent checking, not an
external review or formal proof-assistant verification. The existing
GI/RF literal finite audits establish their stated mechanism cases.

The new local proof is `scratch-agent-oct28-lower-dense-lift-reframed-fiber.md`.
Root read its sibling Python checker and independently reran it with
exit zero. It checks 109,568 actual old-gap phase separations, 55 old
reference identities, 3,072 ordered-composition and arbitrary-endpoint
values, and seven periodic real passes paying 1,536 moves. One example
has genuinely noncommuting inverse maps, so the ordered-sum distinction
is exercised rather than assumed away.

Its ONE once-ranked ordinary N=262,144 input executes the actual dense
word from its vacuous top to real gap one. Eighteen older-prefix passes
are inert. At the selected H=1024 row, the actual envelope is 3164 and
Gamma=46,344; 164 complete H-blocks have the exact prescribed raw AND
ordinary endpoint and are globally rank-separated from all outside
keys. The same child is tracked through all eleven actual future
passes, giving 1,847,296 exact ordinary value matches and 1,559,476
protected moves =164*9509. The whole 32-pass word sorts, paying
2,565,044 moves, 9,060,742 comparisons and 6,496,839 scans. These small
parameters are explicitly outside the production constant guard; every
required old order is instead checked exactly. They validate the
physical/finite mechanism, not its asymptotic parameter threshold.

## DC7. A larger clearing depth excludes the target throughout the variable-ratio geometric-lift architecture

The recent-depth algebra is pointwise in A. It does not require A to
be an absolute constant; that restriction in DC1 was used to retain
M=Theta(R) for the sharper P87 move lower. This permits a broader
joint-cost result using a DIFFERENT A chosen from the ORIGINAL N.

Fix one B=h0^(theta+o(1)), 0<theta<1, and one odd geometric lift
Lambda=rho-sum_(a=1)^K B^a with 0<rho<B for the whole word. Allow ANY
predetermined dyadic physical ratios 2<=R_s<B/2. Each row is still its
real anchor H_s followed by all current offsets in descending valuation,
and the units satisfy c_(s-1)=Lambda*c_s modulo H_s. This includes the
subset with DL's positive-parent guard at every row; that guard is not
needed for the lower. B, rho, K, every ratio and every actual gap are
fixed from original N before execution.

Put L0=ceil(log2 h0), A=2L0, D=(B-1)^A and use the same formula for
C_A. For L0>=1,

    C_A<=1024 L0^4,       2^A>=h0^2.            (DC5)

At a row with sufficiently large immediate R_s, choose M_s as the
largest dyadic power <=R_s/(64 C_A). Assume M_s>=4; it divides B,
since M_s<=R_s<B/2 and both M_s and B are powers of two. Use the
reference c_ref=c_s/D and the same ordered inverse as DC3.

At old depth k the TRUE physical gap now satisfies

    G>=R_s*2^(k-1)*H.

For k<=A its reference-coordinate shift remains D Lambda^k B^j.
The signed expansion has at most C_A terms, so its error is at most
8HM_s C_A<=R_sH/8<=G/8. For k>A no sparse expansion is used:

    G>=R_s 2^A H>=R_s h0^2 H,
    |Delta tau|<=4HmM_s<=R_s h0 H/(16 C_A)<=G/2.

Thus the uniform arbitrary-block-endpoint fiber and the finite export
hold at EVERY selected sufficiently-large-ratio row, regardless of the
intervening smaller ratios. A and D are never recalculated from a child
block size. No new gap pass is executed.

Apply the exact ending-bin dichotomy of GI9, with t=log2 B=Theta(L0).
If there are at least h0/(1024 log2 L0) rows ending in [h0/4,h0/2],
their actual scans and comparisons already give

    C,TOTAL >= c N h0^2/(t log2 L0).            (DC6)

Otherwise, a positive fraction of complete bins of width 32L0 are
good: their ending-row jumps sum to at least 31L0 and their number
of ending rows is at most L0/log2 L0. Each good bin has an actual row
with R_s>=L0^31. Select one parity of the ORIGINAL bin indices.
This gives Omega(h0/L0) checkpoints separated by at least 32L0 in
exponent, all with m_s=Omega(h0/t), and

    M_s>R_s/(128 C_A)>=L0^27/131072.            (DC7)

In particular M_s>=4 eventually. Since m_s<=h0 and M_s<=h0, the same
finite retained-mass argument applies uniformly. Define all children
bottom up with the unchanged global word. The ONE original input
obtained by this compatible recursion has

    W >= c' N (h0/L0)(h0/t)L0^27,

which is stronger than DC6. Combining the actual-scan branch and this
same-input move branch yields

    worst C, worst TOTAL
      =Omega(N h0^2/[log h0 * loglog h0]).      (DC8)

Therefore even arbitrary preselected changes of physical ratios cannot
reach the proposed N h0^2/(log h0)^2 joint budget in this FIXED geometric
dense-lift architecture. No matching upper or moves-only version of
the dense-scan branch is asserted.

The fixed-Lambda hypothesis is essential to this argument: it allows
the trinomial power Z^k to have polynomially many collected monomial
choices before digit expansion. A product of unrelated sparse Z_s can
have exponentially many such choices. DC8 consequently does not cover
arbitrary changing dense lifts, arbitrary helpers, or all schedules.
The separate DL5 counting result also prevents treating sparse clearing
as a universal property of positive far polynomials.

The algebra lane independently accepted DC7's varying-price/deep-history
argument and calendar quantifiers. Root's same fresh calendar checker
now also includes four N-dependent-clearing-depth symbolic cases. They
check C_A<=1024 L0^4, the dyadic M_s guard, four genuinely older depths
per case under only ratio>=2, the selected-bin ratio threshold, retained
mass, and that the sparse branch exceeds the stated joint target. All
checks completed with exit zero. These giant symbolic cases do not
claim literal array executions.

## DC8. The same joint obstruction for every uniformly sparse rational lift

The geometric identity is one instance of a more general sufficient
condition. Fix positive integers p,q and a nonnegative integer e,
independent of N. At each original N let B be the same polynomial
radix as DC7, and let Lambda be ONE odd integer lift for the whole word.
Suppose there are integer polynomials P_N(X),Q_N(X) with at most p
and q nonzero monomials respectively, nonnegative integer exponents,
and coefficients of magnitude at most B^e, such that

    P_N(B)=Q_N(B)*Lambda,       Q_N(B) odd.       (DC9)

Exponents, coefficients, and Lambda may depend on original N; their
magnitudes and degrees need not be bounded. Only p,q,e are uniform.
This is an arithmetic hypothesis on the actual unit recurrence, not
permission to change the word. Assume B>=pq, which holds eventually.

For A=2ceil(log2 h0), choose D=Q_N(B)^A and reference c_ref=c_s/D.
For every recent old depth k<=A the exact shift factor is

    D Lambda^k=Q_N(B)^(A-k) P_N(B)^k.            (DC10)

The multinomial expansions have at most

    (A+1)^(q-1)*(A+1)^(p-1)

raw monomial choices. Indeed a weak composition of an integer at most A
into s parts is determined by its first s-1 entries, each in [0,A].
The coefficient of each such choice is at most
q^(A-k) p^k B^(eA)<=B^((e+1)A).
Every coefficient thus needs at most (e+1)A+1 base-B digits. Therefore
DC10 has at most

    C=((e+1)A+1)(A+1)^(p+q-2)                  (DC11)

SIGNED digit terms. Partial-top reduction and signed cancellations
are handled exactly as in DC2. In particular, if d=p+q-1,

    C<=c_(p,q,e) L0^d,     L0=ceil(log2 h0).

The leading current reference unit is now v=D mod M, an arbitrary
odd residue, rather than necessarily 1. Use the FULL RF6 construction:

    z_j(i)=v^(-1)*floor((c_ref^(-1)i mod H)/B^j) mod M.

Choose p_v to fix residues 0 and -v^(-1) mod M and reverse the ordered
list of all other M-2 residues. Its inversion count is at least
binom(M-2,2), because every pair of those remaining positions is
reversed. Its displacement is zero at full-digit endpoints 0,B-1.
The actual runner phase still increases by one, and higher-first
composition still has an exact sum of the original digit fields.
Thus the arbitrary-endpoint inverse, row fee >=H(m-1)M/16, and
8HM-per-signed-digit carry bound all hold without v=1.

For a selected row choose M as the largest dyadic power <=R_s/(64C).
Recent old errors are <=R_sH/8. For k>A the full-range bound is paid
by G>=R_s2^A H exactly as in DC7. The uniform full-prefix fiber and
the finite same-input export therefore hold whenever M>=4.

For completeness, adjust the fixed bin constants so this proof works
for ANY fixed p,q,e, rather than only DC7's degree four. Set
beta=d+10 and partition the interior exponent band into full bins of
width beta L0. There are at least h0/(8 beta L0) complete bins for
sufficiently large h0. If the number of ending rows in the band is at
least h0/(64 beta log2 L0), actual scans give

    C_actual,TOTAL>=c_(p,q,e,theta) N h0^2/(t log2 L0).

Otherwise fewer than h0/(64 beta L0) bins have more than
L0/log2 L0 ending rows. In each remaining good bin the sum of the
ending jumps is at least (beta-1)L0, since t<=L0. Hence some ending
row has R_s>=L0^(beta-1)=L0^(d+9). At that row

    M>R_s/(128C)>=c'_(p,q,e) L0^9.

Selecting one parity of the ORIGINAL bin indices leaves Omega(h0/L0)
checkpoints separated by at least beta L0>=11L0 in exponent. The same
uniform retained-mass argument and bottom-up ordinary input construction
give actual moves >=c'' N(h0/L0)(h0/t)L0^9, more than the dense-branch
target. Consequently the joint lower (DC8) holds under (DC9) as well.
All implicit constants may depend on the FIXED p,q,e,theta; none depends
on original N, polynomial exponents, the chosen child, or the ratios.

This includes supports that are a union of a bounded number L of
integer intervals: for Lambda=rho-sum_(a in S)B^a, multiplication by
B-1 leaves at most 2L+2 monomials, regardless of interval lengths or
locations. Take Q(X)=X-1, P(X)=(X-1)rho minus the telescoped interval
terms; their coefficients are bounded by B^e for a fixed e eventually.
It also includes any fixed sparse polynomial lift directly with Q=1.

The hypothesis does not cover all irregular supports or stage-varying
lifts. DL5 proves that a universal bounded-complexity reference for
arbitrary positive far polynomials cannot simply be assumed. No positive
coarse-fee upper, unrestricted lower, or matching optimality claim follows
from this extension.

## DC9. Arbitrary chronological switching within a bounded rational alphabet

The obstruction also permits predetermined stage changes among a FIXED
NUMBER s of lift types. For each type a=1,...,s assume an odd integer
Lambda_a=P_a(B)/Q_a(B), Q_a(B) odd, at most p_a,q_a monomials and
coefficient magnitudes <=B^e. The integers s,p_a,q_a,e are fixed
independently of N. The polynomials, their exponents, and the entire
sequence of chosen types may depend on original N. Every row may choose
any type from this alphabet, with arbitrary repetitions and ordering.

Use the ONE original-N analytical multiplier

    D=product_(a=1)^s Q_a(B)^A,   A=2ceil(log2 h0).

For a depth k<=A history let k_a be the count of type a among the
actual k preceding transitions. Scalar unit multiplication gives

    alpha_k=product_a Lambda_a^k_a,
    D alpha_k=product_a Q_a(B)^(A-k_a) P_a(B)^k_a. (DC12)

This counts the actual chronology's scalar factors; it does not reorder
any physical pass or assume inverse maps commute. Since each k_a<=A,
all exponents in DC12 are nonnegative. There are sA total polynomial
factors and at most (A+1)^sum_a(p_a+q_a-2) raw multinomial choices.
Assuming B>=max_a(p_a q_a), every coefficient is at most
B^((e+1)sA). Thus a uniform recent signed-digit bound is

    C=((e+1)sA+1)(A+1)^sum_a(p_a+q_a-2).       (DC13)

Its degree in L0 is the fixed integer d=1+sum_a(p_a+q_a-2).
With c_ref=c_s/D, the full arbitrary-v RF6 inverse of DC8 applies.
Recent history is paid using M_s<=R_s/(64C); deeper history is paid
by the genuine R_s2^A H physical distance. The beta=d+10 ending-bin
dichotomy, retained mass, and SAME original-input recursion then prove
the identical joint lower (DC8) for this alphabet-switching family.

In particular, alternating or otherwise switching among a bounded
number of interval-support geometric constructions does not escape
the lower, even with arbitrary allowed physical ratios. A number of
types, polynomial terms, or coefficient exponents growing with N is
outside this theorem. The unrestricted all-schedules objective remains
open.

Lower independently checked DC8's multinomial certificate and the
arbitrary-leading-unit RF6 interface, then DC12--13 and the absence of
physical reordering. The root checker additionally verifies 162 exact
sparse rational expansion cases and 4,524 raw monomial terms. These
checks also include 1,638 exact two-type chronological histories at
varying old physical moduli. All checks completed with exit zero. They
supplement the proof and do not infer a universal property for
unbounded rational complexity.
