# Low subdigits force a large actual row on the full P8 prefix image

2026-10-28. A word-dependent ONE-row hard source for P8's new fixed-R,
rho=2^r-1 rotating architecture. This uses root's MD one-sided conserved
defect transfer, DM's positive-path carry-moment method, and XS's exact
lower-digit preservation through higher real passes. The new source
uses separated LOW binary subdigits of each base-B digit. Its whole-row
fee is Omega(NmR^2), overcoming the earlier R^2/B source scale.

This disproves an O(Nm) bound uniform over one row's exact full prefix
image in this parameter regime. It does NOT refute P8's whole-word
amortized candidate or add hard inputs chosen independently at different
rows. The actual output and its further evolution remain to analyze.

## SD1. Parameters and one original source

Let B=2^t, H=2^h>=B, m=ceil(h/t), with a possible smaller top digit
radix. Let R>=256 be dyadic and assume

    B>=2L=R^2/2048,    m<=16B^4,
    rho=2^r-1>=2R+3,    rho<B.

Set

    M=R/64,    a=RH/4,    L=M^2=aM/(16H).        SD1

M is a power of two at least four and divides both B and rho+1.
The actual old/new units obey c_old=(rho-B)c modulo H. Write the
new-frame mixed-radix digits u_j of c^(-1)i mod H, and define

    T(u)=sum_j (u_j mod M),
    X(i)=i+a T(c^(-1)i mod H).                   SD2

If the top radix is smaller than M, its summand is just u_j. This is
one fixed original affine-periodic raw array. Ties are refined by
ORIGINAL physical index before rank-standardizing a finite restriction
once; every subsequent pass uses those same ordinary keys.

## SD2. The full last table is held, and higher passes preserve every lower summand

At a genuine last-table gap G_j=RH+(c_oldB^j mod RH), the new digit
coordinate adds (rho-B)B^j. Its current low-M subdigit changes by -1
modulo M, so its contribution to T decreases by at most one. If the
base-B digit borrows from the higher encoded integer, decrementing that
higher integer by one decreases T by at most one: each trailing zero
full digit resets from low subdigit zero to M-1, helping T; the first
nonzero digit decreases its low subdigit by at most one. Top wrap only
helps. The smaller top radix obeys the same argument because all these
radices and M are powers of two.

Thus T loses at most two and

    X(i+G_j)-X(i)>=RH-2a=RH/2>0.                SD3

Every old place B^j>=H and the old anchor are H-multiples and are held
directly. The current real H-pass is inert as well.

Execute the proposed current offsets g_j=H+(c B^j mod H) in descending
j. Before the j-pass the SAME actual raw height has the form

    a sum_(l<=j)(u_l mod M)+F_j(u_(j+1),...).    SD4

Indeed each higher pass changes the digit coordinate by a multiple of
B^(j+1). All lower summands cancel in every runner comparison. Its
actual inversion counts, destination map and height update depend only
on the higher coordinates. It leaves the lower digits unchanged and
updates only F_j. This proves SD4 through the real complete insertion
passes; it does not assume the full field remains additive.

The same induction includes original-index tie breaking: before every
higher pass the original identity at physical i has form i+Q(higher
coordinates). Its difference along that runner also depends only on the
higher coordinates. Thus equal first raw values do not introduce an
unrecorded lower-digit dependence into the actual inversion counts.

## SD3. Many robust ordinary entry inversions at EVERY full digit pass

For a full current digit choose all runner distances

    1<=ell<L,    ell mod M in [M/4,M/2-1].

There are exactly L/4 such distances. Choose all physical phases with

    u_j mod M>=3M/4,    u_j<B-L.

Because B and L are M-multiples, these phases occupy exactly
(B-L)/(4B)>=1/8 of the H phases. Adding ell cannot carry out of this
BASE-B digit; every higher coordinate and F_j remain unchanged. Its
low-M subdigit DOES wrap, and decreases by at least M/4. Therefore the
ACTUAL raw comparison at this pass entry has margin

    X_t(i)-X_t(i+ell*g_j)
       >=aM/4-ell*g_j
       >aM/4-2HL=aM/8=2HL.                     SD5

The same original X therefore supplies at least H L/32 selected real
runner inversions at each of the m-1 FULL digit passes. The actual
partial-top pass is executed but need not be counted. Each left site
has at most L selected partners. Complete insertion counts each of
these entry inversions once as a genuine successful shift.

This is a whole-row lower on one evolving baseline input, with a
uniform positive margin. No fresh intermediate state is substituted.

## SD4. Every odd-depth old generator is already held

Consider the ENTIRE actual prior prefix, with fixed physical ratio R
and fixed lambda=rho-B<0. At depth k its anchor is R^kH and its odd
unit is lambda^k c modulo H. Gaps at old places at least H have zero
coordinate shift. Anchors are H-multiples.

For a general positive coordinate beta with w nonzero base-B digits,
subtract it one nonzero digit term at a time. Each such subtraction
decreases the current low-M contribution by at most M-1; its possible
higher borrow decrements the higher encoded integer by one, losing
at most one more. Thus, uniformly over original phases,

    T(u)-T(u-beta mod H)<=M w.                   SD6

At odd depth k>=3, -lambda^k<B^k, so its coordinate shift is negative
with at most k nonzero digits. Its adverse height loss is at most
aMk=(RH/4)(R/64)k=R^2H k/256, whereas its true physical gap is at
least R^kH. The latter is larger for every k>=3. Depth one is held
by the sharper SD3. Thus X itself holds ALL odd-depth generators.

As in DM, removing from a min-plus envelope any subsemigroup already
held by X leaves the envelope unchanged. The actual old comparisons
and scans remain executed. The patch calculation needs ONLY the
even-depth old offsets with nonzero coordinate shifts.

## SD5. A carry moment controls all even-depth positive paths

For a fixed positive coordinate beta modulo H with w nonzero base-B
digits, group each nonzero beta digit with its following zero block.
At its nonzero digit, the loss of T is at most M-1. In the following
zero block a full base-B carry continues only across original digits
equal to B-1, probability 1/B each. These reset low subdigits and can
lose at most M-1 apiece. At the first stopping digit, there can be ONE
additional low-M wrap even though the full base-B carry stops; include
another loss at most M-1. This final-stop term is essential.

If C_0 counts those full carry continuations through zero beta digits,

    T(u)-T(u+beta mod H)<=M(2w+C_0+1).           SD7

The final +1 harmlessly covers a partial top digit, whose smaller radix
need not continue with probability 1/B. Conditional zero-block moments
are bounded by (1-1/B)/(1-z/B), exactly as DM3. At z=sqrt(B),

    E_u z^[(T(u)-T(u+beta))/M]
       <=sqrt(B) (2B)^w <=B(2B)^w.              SD8

Uniform u always denotes the phases of ONE deterministic original
periodic source. No independently refreshed sample law appears.

An even-depth generator has positive coordinate lambda^k B^j, with
at most k nonzero base-B digits, and TRUE physical cost at least R^kH.
For any nonnegative coefficient vector n_(k,j), digit-support
subadditivity gives w<=sum k n_(k,j). The path can lower X only when
its digit-T loss exceeds its physical cost divided by a. By SD8 its
improving-phase probability is at most

    B product_(k,j) q_k^n_(k,j),
    q_k=(2B)^k B^[-2R^(k-1)/M].                 SD9

Set q=q_2=4B^[2-2R/M]=4B^(-126). Since
R^(k-2)>=k/2, q_k<=q^(k/2). At most m generator types occur at each
even depth. Summing ALL nonzero unordered positive coefficient vectors,
with their true physical costs retained, bounds the fraction of phases
changed by the full-prefix lower envelope by

    B[product_(even k>=2)(1-q_k)^(-m)-1]
       <=8B m q,                               SD10

using q<=1/2 and 4mq<=1. Different paths reaching the same element
only overcount and are harmless.

## SD6. The one original full-prefix patch has negligible conserved mass

Let S_old contain ALL actually earlier gaps and the current H anchor,
and define Y(i)=inf_(s in S_old) X(i+s). Then Y<=X, it holds the
entire true prefix, and both raw heights lie in [0,D], where

    D=a sum_j(min(M,b_j)-1)<=a mM=16H mL.

By SD10, its original one-period defect mass satisfies

    E=sum_(i<H)(X(i)-Y(i))
      <=8B H D m q
      <=128B H^2 m^2 L q <=H^2 L/32.             SD11

The last inequality follows from m<=16B^4 and q=4B^(-126):
4096B m^2q<=2^22 B^(-117)<1. Thus every stated production parameter
has a sufficient mass bound; a finite experiment is not used to infer it.

Under the SAME complete current row, MD preserves X_t>=Y_t and exactly
the same E. At each selected pass SD5 has margin tau=2HL and at most
L selected partners per left site. Its lost selected inversions are
at most L E/tau=E/(2H)<=H L/64. Together with SD5,

    W_Y(row)>=(m-1)H L/64
             =(m-1)H R^2/262144.                SD12

This is one ORIGINAL fully prefix-compatible source through the entire
actual current row. The higher old frames excluded the unpatched
constant negative coarse-digit source, but they do not eliminate this
different low-subdigit source after its quantitatively small patch.

## SD7. Ordinary finite production and the precise limitation

Restrict the original Y to N consecutive physical sites and refine ties
by original position before rank-standardizing once. Every old order is
genuinely held, so the whole earlier prefix is inert while retaining its
real comparisons and scans. The common X/Y envelope D bounds physical
dependency of each actual current complete pass. At

    N>=64[D(T+1)+HL+H],                           SD13

with T the real current request count, a fixed fraction of complete
H-periods and all their SD5 partners remain in the true finite bulk.
MD on these periods retains a constant fraction of SD12, hence

    W_row(N)>=c N(m-1)R^2                        SD14

for an absolute c>0. The remaining actual word, including final gap one,
still sorts the same ordinary input and has nonnegative cost.

For P8's fixed subpolynomial R and polynomial B, eventually R>=256,
B>=R^2 (stronger than the displayed B>=2L premise), M divides rho+1,
and m<=16B^4 for the theta=1/4 choice.
At every sufficiently large checkpoint with h in [h_0/4,h_0/2], its
actual N satisfies SD13. Thus a uniform O(Nm) row estimate fails even
on the EXACT full preceding image, with a growing factor R^2.

The current row may release a large part of this source's actual stock.
No claim that its next row has the same fee is made. SD14 remains
smaller than P8's entire scan budget in its stated subpolynomial-R
regime. Proving a global regeneration lower or paying the actual full
history still requires new work; this note does not close that problem.

The fresh independent audit checks 1,120 exact rational weighted carry
moments, 182,784 pointwise weighted-loss inequalities, and 18,000
negative-shift digit-support bounds. Four periodic histories reconstruct
all real entry inversion partners and named-key destinations through six
complete current passes, with 2,120,192 genuine successful shifts.
They check 199,680 old-table phase orders, 199,680 actual checkpoint
lower-function identities and 49,264 selected robust entry inversions.
Exact large-integer calculations check 453 mass-threshold parameter
choices. All checks completed with exit code zero.

The two exact M=R/64 audit cases have one full digit, which SD3 can
count as well because their top radix is full. Two wider two-digit
component cases use a different R/M ratio to test actual higher-pass
preservation and a partial top digit at manageable literal period;
their metadata explicitly distinguishes them from the stated asymptotic
parameter family. They are not substituted for SD9--SD11's all-parameter
mass estimate or for the ordinary finite locality argument.
