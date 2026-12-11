# Actual higher passes cannot expose the ignored high parts of unprocessed digits

2026-10-28. An exact nonlinear information-structure lemma for NR's
low-subdigit source class. It generalizes WF5's additive lower-digit
factorization using an explicit physical runner symmetry. The symmetry
and sorting equivariance are standard; their application here identifies
precisely when previously ignored digit coordinates may first enter
the actual nonlinear height.

This is an endpoint structure theorem, not an entropy-to-fee inequality,
an all-input upper, or a repeated-stage hard-input lower.

## UA1. A blocked digit increment is a real bijection of the integer line

Let H=2^h, B=2^t, M|B, and let c_old be odd. In old coordinate
u(i)=c_old^(-1)i mod H, digit l has place d_l and radix b_l, with
q_l=min(M,b_l). Define pi_l by changing ONLY that digit:

    u_l -> (u_l+q_l) mod b_l.

Use the explicit integer lift

    pi_l(i)=i+delta_l(i),
    delta_l(i)=c_old q_l d_l                 if u_l<b_l-q_l,
                c_old(q_l-b_l)d_l           otherwise.       UA1

If q_l=b_l this is the identity. Otherwise it is a bijection with
affine period H, because it permutes the H residue classes by a blocked
cyclic digit shift and translates each residue class by an H-multiple.
Its inverse subtracts q_l in that digit with the corresponding lift.
Every other old digit is unchanged. The positive and negative pieces
have mean zero over one H-period, so sum_(i<H) delta_l(i)=0; the
affine-corrected action preserves the mean height as well.

For an affine-periodic raw array X(i)=i+V(i), define its affine-corrected
action by

    (P_l X)(i)=X(pi_l(i))-delta_l(i)=i+V(pi_l(i)). UA2

Thus P_l X=X exactly when the height ignores the high part of digit l
and depends on that digit only modulo q_l, holding all other old
digits fixed. No physical operation P_l is added to the executed word.

## UA2. The action commutes with every actual higher complete gap sort

Suppose an actual gap g is divisible by b_l d_l. Then its coordinate
increment c_old^(-1)g is also divisible by b_l d_l, and hence

    u_l(i+g)=u_l(i), delta_l(i+g)=delta_l(i),
    pi_l(i+g)=pi_l(i)+g.                         UA3

On each complete physical g-runner, pi_l is therefore a CONSTANT
physical translation to another g-runner, and the value correction
delta_l is constant too. Sorting runner endpoints commutes with both
runner index translation and uniform value translation. Consequently

    F_g(P_l X)=P_l(F_g X).                       UA4

This can be proved directly from the unique increasing zero-flux
periodic runner order statistics, or from stabilized finite interiors.
It does not assume a common adaptive insertion comparison trace or
charge any redundant comparisons. Stable carried original identities
do not change the raw endpoint equality.

If X initially satisfies P_l X=X, UA4 implies that every sequence of
such genuine higher passes retains this same invariant. Their actual
successful shifts, key comparisons and scans remain in the word.

There is also a quantitative carried approximate-invariance bank. For
ANY current bounded affine-periodic height V, define

    J_l(X)=sum_(i<H)|X(pi_l(i))-delta_l(i)-X(i)|
          =sum_(i<H)|V(pi_l(i))-V(i)|.             UA4a

Complete sorting is L1 nonexpansive on two arrays on the same actual
runner partition. Apply this standard order-statistic contraction to
X and P_l X, and use UA4. It gives, whenever g is divisible by b_l d_l,

    J_l(F_g X)<=J_l(X).                         UA4b

For the periodic statement, restrict both compared raw arrays to a
common long physical interval. Their bounded heights give an O(1)
dependency margin independent of interval length; the finite L1
contraction divided by the number of periods gives UA4b in the limit.
The same proof works for sum of ANY convex function of the difference,
using the standard sorted-matching convex-cost inequality. In particular
all fixed p-th-power banks p>=1 contract under these actual higher
passes. No input resampling or new frame is used in these banks.

UA4b is restricted to those higher-divisibility passes. It is not a
claim that all later lower passes contract J_l, or that its possible
new production is already paid by actual moves.

## UA3. Exact selective dependence during a rotated descending row

Initially let the height be ANY nonlinear function of the old low
subdigits z_l=u_l mod q_l, as in NR1. Execute current gaps in ANY new
odd frame c:

    g_j=H+(c B^j mod H),   j decreasing.

Every higher g_k with k>j is divisible by B^k, hence by b_l d_l for
every old digit l<=j. Therefore UA4 applies to every unprocessed l.
Immediately before the true current j-pass the raw height has the form

    V_j(i)=G_j(z_0,...,z_j,u_(j+1),...,u_top),    UA5

with arbitrary nonlinear G_j. The unprocessed old digits remain visible
ONLY through their original low subdigits. Ignored old high parts can
first be exposed only after a pass of that digit's valuation or lower.

The old and new frames need not agree, and G_j need not split into a
sum of a low function and a high function. In the additive WF/SD case,
the stronger cancellation argument gives their sum decomposition.
UA5 is the more general exact dependence statement for arbitrary
original interactions.

## UA4. What is still required for whole-history payment

At the end of a full descending row, every digit has been processed.
UA5 then imposes no restriction that the height remains a function of
low subdigits alone. Carry-created dependence on their high parts is
permitted and can be essential. The next row cannot be placed back
inside NR1 by renaming the same original coordinates.

UA5 supplies a chronological owner for the first possible appearance
of each ignored coordinate. It does not bound how much such dependence
is created, its entropy, its subsequent cost, or its reuse after another
unit rotation. Paying that actual new dependence is the remaining
quantitative gate. This lemma is not that payment.

The fresh independent audit checks 72 actual blocked physical
bijections, 96 higher-pass equivariance identities over 19,584 raw
endpoint values, and 288 contractive p-th-power moments for p=1,2,3.
Those complete passes pay 129,288 genuine shifts. Forty-eight arbitrary
nonlinear original fields then execute 120 real row passes with 33,913
shifts, verifying 41,856 exact unprocessed-subdigit invariances.
Different old and current odd frames and partial top digits are
included. Every check completed with exit code zero; the all-size
equivariance and contraction follow from UA1--UA4b.

## UA5. A small exact example creates an ignored coordinate in its own pass

Take affine PERIOD H=16, B=4, M=2 and identical old/current unit c=1.
Let the original height be the single nonlinear low-bit interaction

    V(i)=32*(i mod2)*(floor(i/4) mod2).

Execute the genuine row (16,20,17) on a sufficiently long real finite
restriction, or on its exact periodic bulk. H=16 is the source period;
it is not the finite input length. The anchor is inert. Each offset
performs exactly four successful shifts per original period. After gap
20 the height still ignores the old high part of digit zero, as UA3
requires. After the complete gap17 pass its exact periodic output is

    [3,12,0,12, 0,17,3,17, 3,12,0,12, 0,17,3,17].

Physical sites0 and2 have the SAME original low-subdigit vector (0,0),
but heights3 and0. Their blocked pi_0 action exchanges these sites.
Thus J_0, initially zero and still zero before gap17, becomes positive
after that actual pass. This shows that UA3's chronology is sharp and
that NR's original class is not preserved, even without changing frames.
It is not a large-cost family or a general bank-production lower.

The audit also restricts the one ORIGINAL integer-bijection source to
N=4,096 sites, ranks its distinct raw values once, executes the actual
passes16,20,17, and checks the raw endpoint at every site in a fixed
common bulk. In particular sites2,048 and2,050 have the asserted raw
heights3 and0. It then executes a real final gap-one pass and verifies
complete ordinary sorting, retaining that tail's moves, comparisons
and scans. No pass with gap exceeding the source period is omitted.
