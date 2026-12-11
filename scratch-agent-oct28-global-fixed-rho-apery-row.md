# Even fixed R=2 and rho=7 admit a growing one-digit full-prefix row

2026-10-28. This is a one-row obstruction, not a whole-word lower bound.
It rules out an O(Nm) row estimate uniform in B even for fixed physical
ratio R=2 and fixed rho=7. Its single late-row fee is compatible with
the proposed whole-word budget. No earlier frozen project file is changed.

## AR1. The exact old semigroup and its original source

Take B=2^t>7 and a current physical H=B, so m=1. Let c be ANY odd
current unit, with the true older units satisfying the rotating relation
c_old=(7-B)c modulo each smaller physical modulus. At physical depth
a>=1 every useful old nonzero residue generator has the form

    G_a=2^a H+(c_a mod 2^a H),
    c^(-1) G_a ==7^a modulo H,
    2^a H <=G_a<2^(a+1)H.                      AR1

Every old place B^j with j>=1, and every old anchor, is an H-multiple.
Include H itself, which is the actual current anchor. Extend the old
units consistently above the finite starting boundary if necessary;
those hypothetical gaps are larger than N and are automatically held.
Let S be the additive semigroup of H and all G_a. Define its Apéry
cost in CURRENT UNIT coordinates by

    A(r)=min{s in S:c^(-1)s==r modulo H}.         AR2

The minimum exists because G_1 has odd residue. In particular A(0)=0.
The original affine-periodic raw array

    X(i)=i+A(-c^(-1)i modulo H)                 AR3

holds every s in S. Indeed subadditivity gives

    A(r)<=s+A(r-c^(-1)s),

which is exactly X(i)<=X(i+s). Thus the ENTIRE actual prior prefix and
the current H-anchor are inert on this one original source. Ties are
refined by original index when restricting to a finite array and
rank-standardizing once.

## AR2. A uniform two-class Apéry price separation

Put alpha=log_7(2), so 0<alpha<1 and 7^alpha=2.
Any representation of a residue r not divisible by 7 uses nonzero
old coefficients n_a satisfying

    Z=sum_(a>=1) n_a 7^a ==r modulo B.

Z is a positive multiple of 7. Since r itself is not, Z=r+qB for an
integer q>=1. Therefore Z>=B. Concavity gives the rigorous price lower

    A(r)>=H sum n_a 2^a
         =H sum n_a (7^a)^alpha
         >=H (sum n_a 7^a)^alpha
         >=H B^alpha.                          AR4

Adding H-generators does not change the residue or weaken this bound.
For a positive r divisible by 7, its ordinary base-7 expansion has no
units digit. If its highest nonzero place is k, the true prices AR1 give

    A(r)<2H sum_(a=1)^k d_a2^a
         <=12H sum_(a=1)^k 2^a
         <24H 2^k<=24H r^alpha.                 AR5

A(0)=0 satisfies the same non-strict upper estimate. Consequently, for

    C=floor(B/7^8),

every 0<=r<=C divisible by 7 has A(r)<=3HB^alpha/32, hence at most
HB^alpha/8. In contrast every r not divisible by 7 has the AR4 lower.

For completeness EVERY residue has A(r)<=48H B^alpha: choose q in
{0,...,6} such that r+qB is divisible by 7 and apply AR5 to that integer
below 7B. This proves that only finitely many actual old depths can
affect AR2. Every older gap exceeding 48H B^alpha is too costly to
improve any residue. Infinite extensions are therefore harmless.

## AR3. Many actual inversions at the only current offset

The actual current offset is g=H+c with 0<c<H, hence H<g<2H, and its
coordinate increment is one. Assume B is sufficiently large that

    C>=56,    L=floor(B^alpha/8)>=14,    L<=C/4.

For each phase whose negative unit coordinate r belongs to [C/2,C]
and is not divisible by 7, choose every distance

    1<=ell<=L,    ell==r modulo 7.

Then r-ell belongs to [0,C] and is divisible by 7, without a modulo-B
wrap. Equations AR4--5 give the ACTUAL raw entry margin

    X(i)-X(i+ell g)
       =A(r)-A(r-ell)-ell g
       >=HB^alpha-HB^alpha/8-HB^alpha/4
       >=5HB^alpha/8.                          AR6

There are at least C/4 such original phases and at least L/14 distances
per phase. For sufficiently large B, C>=B/(2*7^8) and L>=B^alpha/16.
One original period therefore supplies at least

    B^(1+alpha)/(1792*7^8)                     AR7

genuine g-runner entry inversions. Complete ordinary insertion at g
counts every entry inversion as one successful shift. There are no
earlier current offset passes because m=1. Thus the same input gives
Omega(N B^alpha) actual moves at this actual row after its FULL prefix.

Finite production is direct here: restrict AR3 to N consecutive sites,
refine ties by original index, and rank-standardize once. Every actual
old pass remains inert; AR6 is strict. Choose N large enough to retain
a constant fraction of complete H-periods and all selected partners,
for instance N>=8H+4Lg. No periodic-sort surrogate or repeated choice of
an intermediate source is used. The later real word, including gap one,
still sorts this same ordinary input and has nonnegative cost.

## AR4. Exact scope and finite probe

This disproves a row bound C_(R,rho) Nm independent of B, even with
R=2, rho=7 and m=1. It does NOT show that the large-m production rows
have this fee, nor permit adding independently chosen hard checkpoints.
Here H=B is a late checkpoint. Its Omega(N B^alpha) fee is below the
available polynomial-B fine/anchor allowance and below the candidate
whole-word scan budget.

The separate exact Dijkstra probe
`scratch-agent-oct28-global-apery-prefix-probe.py` includes all real
old depths through t+3 and verifies that every next omitted physical
gap exceeds the maximum resulting Apéry price. It uses the legal
canonical lifts c_a=(7-B)^a modulo 2^aH and c=1. For B from 8 through
16384, all old-order checks pass. Actual current inversion fees grow
from 2.375 to 66.44256591796875 moves per key. Those finite numbers are
supporting probes only; AR4--7 prove the asymptotic statement independently.

## AR5. The same one-low-digit source at arbitrary physical H

The one-digit obstruction is not restricted to the late H=B checkpoint.
Let H be ANY dyadic multiple of B, with arbitrary odd current unit c,
and use the SAME true full older prefix at physical scales 2^aH. Define

    A_B(r)=min{s in S_old:c^(-1)s==r modulo B}.

Every old anchor and every old place B^j with j>=1 is a multiple of B.
Only the old j=0 generators affect this residue; their coordinate is
7^a modulo B, with true physical price in [2^aH,2^(a+1)H). Thus AR4--5
and the uniform maximum A_B<=48HB^alpha hold without change.

Use the ONE original physical array

    X(i)=i+A_B(-c^(-1)i modulo B).

It holds every old generator by exactly the AR3 subadditivity argument.
Its height has physical period B, so the actual H-anchor and every
current descending offset j>=1 are inert: their gaps are B-multiples.
The final j=0 current target g=H+(c modH) has H<g<2H and coordinate
one modulo B. Therefore AR6--7 apply unchanged to its actual entry.
The same strict inversions survive finite restriction and one original
rank-standardization, for N>=8B+4Lg.

Consequently every sufficiently large full-prefix checkpoint with
H divisible by B AND N>=8B+4Lg admits some ONE original source with
Omega(NB^alpha) actual row moves. In particular the statement applies
in the upper interior H<=sqrt(N) when B is a fixed power of log(N).
It does not assert this lower fee at top checkpoints H comparable to N.
This is still only a one-low-digit source. It supplies
no factor m, does not establish a compatible source across two rows,
and does not permit summing these separately maximizing checkpoints.
Its relation to the complete proposed word remains the same open
amortization issue.

## AR6. Following one source does not reproduce the row maximum

The independent diagnostic
`scratch-agent-oct28-global-apery-full-history-probe.py` follows ONE
AR5 original through every subsequent actual rotated row while H>=B.
It computes complete entry inversions and the real destination
i+g(R_i-L_i), retains carried ORIGINAL tie identities, and checks each
acquired order, zero mean raw-height change and zero original-ID flux.
Its rows do not use fresh Apéry maximizers after the original source.

Eight completed periodic histories use B=8,...,1024 and initial H=B^4.
For B=1024 the first two rows pay 19.3271484375 and 4.8427734375 moves
per key. The remaining 29 rows each pay between 0.447265625 and
1.5361328125, giving total 51.6875 per key. The raw height range divided
by current H falls from 173.9401 to 30.9497 to 9.1443, and subsequently
stays near eight or nine. These are exact finite trajectories, not a
uniform asymptotic contraction or an all-input upper bound.

A separate literal N=262144 once-ranked original with B=16,H=1024
executes ALL 40 real prior-prefix requests from a genuinely vacuous top
row, with zero prefix moves. It then executes three real current rows.
The same periodic predictor matches raw values AND carried original
IDs at 1048576 common-bulk endpoints. The actual finite history pays
1223695 shifts,11133716 comparisons and9912872 scans; all checks exit0.
No final-tail claim is needed for this endpoint verification; it is a
prefix of the ordinary fixed word, not a periodic simulation substituted
for that word. The script and JSON record the exact tested scope.

The diagnostic is consistent with a one-time expensive stock followed
by much cheaper rows. It gives no proof of that behavior for arbitrary
inputs, and is not used in AR1--5's lower proof.
