# A signed sawtooth pays repeatedly within one rotated row, but needs its real past

2026-10-28. Exact same-source result for a rotated row after ONE genuinely
acquired old table. Unlike a separate per-pass extremizer, this follows
the source through every higher current pass. It identifies an actual
large-fee family outside RC's nonnegative additive model. The second
old rotated table can exclude this family; this is explicitly NOT a
counterexample to the entire proposed production word.

## XS1. An ordinary periodic source holding the whole last table

Let H=B^m, B a power of two, m>=2, R>=2 dyadic, rho=2R+3<B,
lambda=rho-B, and c_old odd modulo RH. Put c=c_old/lambda mod H.
For a physical integer i write u(i)=c^(-1)i mod H, and let s(u) be
its base-B digit sum. Choose a>0 with

    a(B-rho)<RH.

Use the raw affine-periodic array

    X(i)=i+a s(u(i)).                              (XS1)

It has the NEGATIVE coefficients gamma_j=-a in RC's convention.
For an entirely exact distinct-key construction take integers K,A with
a=A/K, K>m(B-1), gcd(A,K)=1, and use KX(i)=Ki+A s(u(i)). Distinct
physical indices cannot tie: a tie implies the difference of digit sums
is a nonzero multiple of K, impossible. Rank-standardizing any finite
restriction once therefore gives an ordinary permutation with the same
comparisons. The source is chosen once before all passes.

Each old gap G_j=RH+(c_old B^j mod RH), B^j<H, adds lambda B^j to u.
If the current digit is at least B-rho, its digit sum decreases exactly
B-rho without a higher borrow. Otherwise it increases by rho and the
higher encoded integer decreases by one cyclically. Such a decrement
changes its digit sum by at least -1. Hence in every phase

    s(u+lambda B^j)-s(u)>=-(B-rho),
    X(i+G_j)-X(i)>=G_j-a(B-rho)>0.                 (XS2)

The higher old digits B^j>=H and the old RH anchor are H multiples,
so are held directly. Thus the complete old table is genuinely held;
executing it is inert but pays all its comparisons and scans. The real
current H-pass is inert too. No prefix is deleted from the numerical word.

## XS2. A retained upper translation inequality

Initially, for every digit d=B^j<H and s_d=c d mod H,

    X(i+s_d)-X(i)<=s_d+a,                         (XS3)

because adding one base-B unit has digit-sum increase at most one.
This bound is preserved by EVERY actual complete gap sort, not only
the current row. Indeed complete sorting on each runner is monotone
in the input values, commutes with translating all physical indices,
and commutes with adding a constant to all values. Apply that operator
to X(i+s_d)<=X(i)+s_d+a.

These properties hold for the bounded affine-periodic arrays here.
One direct justification is to restrict both compared arrays to the
same sufficiently large interval: finite runner order statistics are
coordinatewise monotone. The affine slope and bounded height confine
all possible inversion partners to a finite physical radius, so the
finite sorted interior stabilizes to the periodic complete sort. Taking
this interior limit proves the stated translation inequality. This
argument does not introduce a numerically executed projection.

## XS3. Actual high passes preserve the lower-digit source

Execute g_j=H+(c B^j mod H) in descending j. Before the current j-pass,
the true height X(i)-i has the form

    a sum_(l<=j)u_l(i)+F_j(u_(j+1),...,u_(m-1)).  (XS4)

This holds initially. Every higher pass changes u by a multiple of
B^(j+1), so its real inversion counts and displacement depend only on
the higher coordinates; the lower additive term cancels in every
comparison. Its actual destination map therefore leaves the low digits
unchanged and updates only F_j. This proves XS4 by induction through
the complete passes, rather than assuming an additive full-row output.

For j<m-1, apply the retained XS3 with d=B^(j+1). The lower digits in
XS4 are fixed by that translation, so increasing the encoded higher
integer by one changes F_j by at most a. At the top there is no higher
field and that change is zero.

Fix 1<=ell<B. When u_j>=B-ell, adding ell*g_j increases the current
digit by ell-B and increments the higher integer once cyclically.
Consequently the ACTUAL row-entry comparison obeys

    X(i+ell*g_j)-X(i)
       <=ell*(g_j+a)-a*(B-1).                    (XS5)

Define L_j as the largest integer ell>=0 with

    ell<B and ell*(g_j+a)<a*(B-1).

For every 1<=ell<=L_j, ALL phases with u_j>=B-ell are genuine current
runner inversions. They occupy exactly ell/B of the H phases. Since a
complete pass exchanges each entry runner inversion once, its true fee
per original H-period satisfies

    W_j/H >= L_j(L_j+1)/(2B).                    (XS6)

The SAME original source gives XS6 simultaneously at every row pass.
This is a lower bound, not an assertion that these are its only inversions.
For the first, top-digit pass the exact formula instead uses the largest
ell with ell*(g_top+a)<aB; no higher carry contributes there.

## XS4. A genuinely large one-frame row family

For R>=16 and B>=4R+6 choose a in [RH/B, RH/(B-rho)). Such rational
choices with the distinct-key conditions of XS1 exist. For example
K=m(B-1)+1 and A=K floor(RH/(B-rho))-1 work: gcd(A,K)=1, and m>=2
makes the interval wide enough to retain a>=RH/B.

Here a<H/2, g_j<2H, and

    a(B-1)/(g_j+a) >= R/5.

Hence L_j>=R/5-1>=R/10 for all j. XS6 yields the simultaneous whole-row
lower bound

    W_row >= H*m*R^2/(200B)                      (XS7)

per H-period. A sufficiently long finite restriction, rank-standardized
once, has the same lower bound up to a fixed constant times N/H.
For completeness, the initial height range is D=a*m(B-1). Every true
sort preserves its initial affine upper/lower envelopes, so inverted
partners and sorted dependency intervals have radius O(D). After T
complete passes, an O(DT) boundary margin leaves the exact periodic
trajectory unchanged. For N sufficiently larger than DT+H, retain a
fixed fraction of complete periods with their counted partners. Thus
one ordinary original input has row fee Omega(N*m*R^2/B).

All old-table and anchor passes are still executed; a final real gap1
sort completes the same input. That final pass may be expensive and is
not excluded from TOTAL. XS7 is a row lower within that paid word.

## XS5. Why this does not refute the production candidate

In the actual production rule R is tied to m, rather than freely chosen.
More importantly the original input must hold ALL earlier rotated
tables, not just the last one. The lower lane independently identified
the following decisive second-frame obstruction, also checked by root.

With two negative unit transitions lambda_1=rho_1-B and lambda_2=rho_2-B,
their product delta=lambda_1*lambda_2 lies in (0,B^2). The two-back
old digit-zero gap has new-coordinate increment delta. At phase
u=H-delta it wraps to zero, and

    s(H-delta)>=(m-2)(B-1).

If the two-back gap G_2 is genuinely held, XS1 must therefore satisfy

    a*(m-2)*(B-1)<=G_2<2R_1 R_2 H.              (XS8)

The one-frame amplitude a~R_1 H/B fails this necessary condition
when m is large compared with R_2. In particular the source cannot be
silently installed at a late production checkpoint with a long prior
history. The retained second table is a real constraint, not a free
choice of analytical frame. This is a concrete reason to investigate
joint recent-frame bounds instead of reviving a last-table-only fee.

The new independent probe
`scratch_root_oct28_rotated_signed_sawtooth_probe.py/.json` follows five
signed sources through their entire current rows, verifies the exact
top-pass formula and every true Bg/rho*g parent, and includes one literal
finite ordinary complete history. It does not extrapolate a full-word
asymptotic claim from those cases.
