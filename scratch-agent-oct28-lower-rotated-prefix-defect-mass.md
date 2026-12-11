# A small full-prefix patch preserves the signed source's entire current-row lower

2026-10-28. A word-dependent hard-input construction for ONE row of the
new rotating sparse schedule. It completes the defect-mass obligation
in root's `scratch-root-oct28-monotone-defect-history-transfer.md` (MD),
using root's whole-row signed digit-sum source (XS). The one-sided
coupling and robust entry-inversion transfer are credited to MD, and
the same-input row inversion supply to
`scratch-root-oct28-rotated-signed-one-frame-row.md`. NF's two-frame obstruction
is retained: the patch is generally nonzero.

This disproves a uniform linear-in-the-number-of-requests bound for one
row on the exact full prefix image. It does NOT disprove a whole-word
amortized bound and does not add different rows' hard inputs.

## DM1. One genuine full-prefix envelope

Fix H=2^h, B=2^t, m=ceil(h/t), and current odd frame c modulo H. The
actual digits have radix B except for a possible smaller top radix.
Let R>=64 be the
immediately previous cooling ratio and put

    a=RH/B,
    X(i)=i+a S(c^(-1)i mod H),                   DM1

where S is the sum of those m actual digits. Assume B>=4R+6 and H>=B.
This a is an
integer, but ties in X are allowed and are stably refined by original
physical index only once when making a finite ordinary input.

At depth k in the actual preceding chronology, let the anchor be
Q_k H, where Q_k is the product of its k actual dyadic ratios. These
ratios are at least R, so Q_k>=R^k. Their units satisfy

    c_k=alpha_k c modulo H,
    alpha_k=product_(l=1..k)(rho_l-B),
    1<rho_l<B, rho_l odd.                        DM2

This includes the original rho_l=2R_l+3 and the P8 choice
rho_l=2^r-1>=2R_l+3. The last condition holds throughout the displayed
constant-B production for sufficiently large initial parameters. Only genuinely executed prior
generators are used; formal globally vacuous older generators may be
included because the finite prefix already holds them.

Every old generator at depth k has actual physical value G>=Q_k H.
For a place d_j=B^j<H its new-coordinate shift is alpha_k d_j modulo H.
Old places d_j>=H have zero shift and are already ordered. Include the
current H anchor as well, and let S_old be the positive semigroup of
the ENTIRE actual prior prefix plus that anchor. Define

    Y(i)=inf_(s in S_old) X(i+s),
    E=sum_(i=0)^(H-1)(X(i)-Y(i)).                 DM3

The infimum is attained, Y<=X, both have affine period H and slope one,
and Y holds EVERY genuine prior order. This is one original patched
source, not a separately patched state for each current pass.

## DM2. All odd-depth generators can be removed from the patch calculation

At depth one, the negative coordinate increment (rho_1-B)d_j has
digit-sum loss at most B-rho_1, as in NF1. Hence

    X(i+G)-X(i)>=RH-a(B-rho_1)>0.

For any odd depth k>=3, alpha_k<0 and |alpha_k|<B^k. Modular digit-sum
subadditivity gives, for every phase u,

    S(u)-S(u-|alpha_k|d_j mod H)
      <= S(|alpha_k|d_j mod H)<=k(B-1).

Therefore the possible adverse height loss is at most

    a k(B-1)<RH k<=R^k H<=G,

using R^(k-1)>=k. Thus X itself holds ALL odd-depth generators, the
current H anchor, and zero-coordinate-shift older places.

If X holds a subsemigroup T and S_old=T+U, then its envelope over
S_old equals its envelope over U:

    X(i+s+t)>=X(i+s),  s in U,t in T.

Consequently DM3 can be calculated using ONLY the even-depth old
generators. This does not remove their actual old-prefix comparisons or
scans; it is an exact simplification of the original-source envelope.

## DM3. A uniform carry moment bound at any fixed positive coordinate shift

For a nonnegative integer beta modulo H let w be its number of nonzero
mixed-radix digits. Add beta to a UNIFORM original phase u modulo H and
let C_beta(u) count the carry outputs at all m digit positions, including
the top wrap. Then

    S(u)-S(u+beta mod H)<=B C_beta(u).             DM4

If the top radix is also B, then for every 1<z<B,

    E_u z^C_beta(u)
       <=[z(1-1/B)/(1-z/B)]^w.                  DM5

To prove this, group the digits into each nonzero beta digit followed
by the consecutive zero beta digits before the next nonzero digit.
A nonzero digit produces at most one carry and costs at most a factor
z. In its following zero block, a carry continues only when the fresh
uniform u-digit equals B-1. Conditional on every lower digit and on
whether a carry enters that block, its carry-run moment is at most
(1-1/B)/(1-z/B). Truncating at a finite block boundary or at the top
can only decrease this moment. Successive conditioning over these
disjoint blocks multiplies the bounds. Zeros before the lowest nonzero
beta digit cannot carry. This proves DM5 without independent carry
events or an arbitrary-shift variance assertion.

With a smaller top radix, its single top carry contributes at most one
extra factor z; all lower zero-block continuations still have probability
1/B. Thus for B>=4 and z=sqrt(B), in BOTH cases,

    E_u z^C_beta(u)<=sqrt(B)(2sqrt(B))^w.         DM6

The nonzero-digit count is subadditive under addition, including modulo
H. One direct proof adds one nonzero digit b B^j at a time: a carry
chain can increase the total nonzero count by at most one. Existing
nonzero digits reset or remain nonzero before the final carry endpoint;
the endpoint adds at most one. This also covers the final smaller top
radix. Likewise digit-SUM subadditivity in DM2 holds: each internal
carry decreases the sum by its radix minus one, while top overflow
decreases it by the top radix. Thus if beta is a sum of terms each
having at most k_l nonzero digits, w<=sum_l k_l.

## DM4. Sum ALL improving positive paths with their true physical costs

Index even-depth generator types by (k,j), with at most m types at each
even depth k>=2. Any envelope path has an unordered nonnegative integer
coefficient vector n_(k,j). Its physical cost and coordinate increment
satisfy

    s>=H sum_(k,j) n_(k,j) R^k,
    beta=sum_(k,j) n_(k,j) alpha_k B^j mod H,
    w(beta)<=sum_(k,j) k n_(k,j),                DM7

because alpha_k>0 and alpha_k<B^k. Carries while summing these terms
are retained through the subadditive support bound in DM7.

For this path to lower X at phase u, its digit-sum loss must exceed
s/a. By DM4 and a=RH/B, this requires

    C_beta(u)>sum_(k,j) n_(k,j) R^(k-1).

Markov's inequality and DM6 therefore bound its improving-phase fraction
by

    sqrt(B) product_(k,j) q_k^n_(k,j),
    q_k=(2sqrt(B))^k B^(-R^(k-1)/2).             DM8

Put q=q_2=4 B^(1-R/2). Since R^(k-2)>=k/2 for k>=2,
q_k<=q^(k/2). Sum over ALL nonzero coefficient vectors; repeated paths
leading to the same semigroup element only overcount and are harmless.
For q<=1/2 and 4mq<=1, the union of improving phases has measure at most

    sqrt(B)[product_(even k>=2)(1-q_k)^(-m)-1]
       <=sqrt(B)[exp(4mq)-1]<=8sqrt(B)mq.        DM9

This is a finite-history union bound dominated by a convergent infinite
product. The physical cost lower bound is essential: using only residue
representatives would erase the factor R^(k-1) in DM8.

The total possible height defect at one phase is at most the original
height range D=a sum_j(b_j-1)<=a m(B-1)<RHm. Combining this with DM9 gives

    E<=8sqrt(B) H D m q
      <=32 R H^2 m^2 B^(3/2-R/2).               DM10

This bounds the one ORIGINAL full-prefix patch mass. It does not assume
its support remains fixed under subsequent passes.

## DM5. The mass is below MD's whole-row survival threshold

In the stated constant-B production, current m<=h_0<16B^4. For
B>=8 and R>=64, q<=1/2 and 4mq<=1. With L=floor(R/16), the elementary
bound m^2<256B^8 gives

    32m^2 B^(3/2-R/2)
       <8192 B^(19/2-R/2)
       <=(L+1)/(16B).                           DM11

For example at the smallest R=64, its sufficient inequality is
131072 B^(-43/2)<=5, already true for B>=2; larger R only helps.
Thus DM10 supplies precisely MD5:

    E<=R H^2 (L+1)/(16B).

MD's conserved one-sided mass and robust selected-inversion transfer
therefore prove on the SAME original Y, through its entire actual row,

    W_Y(row)>=(m-1) H L(L+1)/(4B)
             =Omega(H m R^2/B), m>=2.          DM12

Here only the m-1 FULL current digits are selected in XS/MD. The actual
partial-top pass remains executed in its real place and preserves both
XS's carried translation inequality and MD's one-sided conserved mass.
For a full top radix one may also count that digit, recovering m in
place of m-1.

The preceding full prefix is genuinely inert on Y, with all comparisons
and scans retained. The different rows of a schedule have NOT been
assigned independently attaining inputs in DM12.

## DM6. Production scope and the remaining whole-word problem

At an upper production checkpoint h=Theta(h_0), the actual dyadic R is
Theta(sqrt(m)/B). Partial top digits are covered explicitly by DM6 and
the m-1 full-digit choice in DM12. In particular every sufficiently
large production has checkpoints in h in [h_0/4,h_0/2], so H<=sqrt(N)
at actual original length N, up to harmless rounding.

Throughout that production, m<=h_0<16B^4. Also R_l< B/2 follows from
R_l<=sqrt(m_l)/(8B) and m_l<=h_0<16B^4. Since R_l is a power of two,
R_l<=B/4. For B>=8, rho_l=2R_l+3<B, verifying DM2 throughout the
earlier actual unit history. For t>=8, the sharper
m_l<=ceil(h_0/t)<2B^4+1 implies R_l<B/4, hence R_l<=B/8 by dyadic
rounding. This verifies B>=4R+6 in particular. The upper checkpoint's
R tends to infinity, so R>=64 eventually holds.

The original X and Y both have raw heights in [0,D], with
D=a sum_j(b_j-1)<RHm. The finite once-ranked original Y restriction
holds every actual prior generator, so that preceding prefix is inert
and consumes no bulk dependency radius. For T actual current row passes,
FD's locality argument gives the same raw entry as the periodic orbit
away from a margin 4D(T+1). The selected inversion partners have span
at most 2HL, so add that partner margin and one H-period of rounding.
For a sufficiently large fixed constant, e.g.

    N>=64[D(T+1)+HL+H],                           DM13

more than N/2 physical starts lie in complete common bulk periods with
every selected partner. The defect-mass estimate and MD's margin
argument restricted to those whole periods retain a constant fraction
of DM12, so W_row>=c N(m-1)R^2/B for an absolute c>0. The actual N
in the displayed upper range satisfies DM13, since D and T are H times
and at most a polynomial in h_0. No artificial enlargement of an already
specified production input is used. All later actual passes, including
the real final gap one, remain in the sorting word and have nonnegative
cost.

Thus a bound W_row<=C N m on the EXACT FULL prefix image is false
when R^2/B tends to infinity. This is stronger than a last-table-only
counterexample, and it respects the older even-frame obstructions in NF.

The single-row lower is still smaller than the proposed entire-word
budget. Nothing here adds different checkpoint maximizers, proves a
global regeneration law for Y, or refutes the new rotating word's total
matching-rate candidate. Those joint whole-history obligations remain
open, as does unrestricted optimal Shellsort complexity.

For P8's newer fixed subpolynomial R and polynomial B, the same mass
construction applies because its rho still lies in (1,B). Its resulting
row lower has R^2/B tending to zero, so it DOES NOT exclude P8's proposed
O(Nm) row resource scale. The theorem retains its literal dependence on
R and B instead of advertising an obstruction in that different regime.

The fresh independent audit checks 1,632 exact rational carry moments,
156,928 carry-loss inequalities, 21,000 mixed-radix digit-support and
digit-sum subadditivity instances, and 1,027,584 genuinely held old
generator phase inequalities. Four independently computed all-prefix
shortest-path envelopes agree exactly with their even-depth-only
reductions, across 74,240 phases; 172 phases require a nonzero patch,
with total defect mass 6,226,578. Exact large-integer calculations check
275 production mass thresholds. All checks completed with exit code
zero. The finite envelope examples use small R to exercise a nonzero
patch; they are not substituted for the theorem's R>=64 hypothesis.
