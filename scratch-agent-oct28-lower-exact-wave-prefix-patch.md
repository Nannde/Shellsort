# A full-prefix ordinary input remains close to the exact nonlinear wave-fold endpoint

2026-10-28. A one-original-input compatibility theorem for algebra's
`scratch-agent-oct28-algebra-global-exact-low-wave-fold.md` (WF). The
exact real row folds and postrow formula are credited to WF. The patch
uses DM/SD's physical-cost positive-path method, now with BOTH carry
and borrow tails and a stronger Chernoff tilt. Root's MD supplies the
pointwise order and conserved defect through every actual future pass.

This gives a genuine full-prefix-compatible original source whose
postrow is close to a fully explicit actual endpoint. It does not assert
that this endpoint remains additive after changing the odd frame, that
the next row reactivates, or that the entire word has a new rate.

## WP1. The exact baseline whose endpoint will be retained

Use fixed dyadic physical ratio R>=1024, B=2^t>=2^16 and an odd rho in (1,B),
with lambda=rho-B<0. Put M=R/256, a dyadic divisor of B. The current
anchor is H=2^h>=B, with m=ceil(h/t)<=16B^4 actual base-B digit places.
Choose any subset J of FULL B-digits, assigning zero wave to a possible
partial top digit. In the current odd frame c, let

    z_j(i)=(u_j(c^(-1)i mod H) mod M),
    g_j=H+(cB^j mod H),
    0<=beta_j<=H,
    gamma_j=2g_j-beta_j,    j in J.

The one original baseline is

    X(i)=i-sum_(j in J) gamma_j z_j(i).          WP1

Every gamma_j is nonnegative and at most 4H. Its height lies in
[-D,0], where D=sum gamma_j(M-1)<=4HmM.

WF proves the actual full descending current row has exactly

    W_X(row)=H |J|(M-1)/2,
    X_after(i)=i+C-sum_(j in J) beta_j z_j(i),    WP2
    C=sum_(j in J)(g_j-gamma_j)(M-1).

All unchosen offsets and the real anchor are executed; their baseline
offsets are inert. Raw ties are stably refined by original physical
identity. No assertion about the earlier prefix being inert on X is
made, which is precisely what the following patch repairs.

## WP2. Signed coordinate shifts have a weighted carry-or-borrow moment

For a fixed coordinate shift eta modulo H, choose either a nonnegative
representative beta added to u, or a nonnegative beta subtracted from
u. Let w be the number of nonzero base-B digits of beta modulo H.
Uniform u means the phases of this ONE original array.

For the weighted height F(u)=sum gamma_j(u_j mod M), each nonzero beta
digit contributes an adverse F change at most 4HM. In its subsequent
zero-beta digit block, an entering carry continues only across uniform
digit B-1; a borrow continues only across uniform digit zero. Each
continuation has probability 1/B and adverse change at most 4HM.
At its first stopping digit, include one further adverse low-M wrap,
also at most 4HM. A final smaller top radix costs at most one additional
4HM without requiring its continuation probability to equal 1/B.

Thus the adverse weighted F change divided by 4HM is at most
2w+C_0+1, where C_0 counts zero-block full-digit carry or borrow
continuations. Exactly as in DM's conditional zero-block proof, for
1<z<B,

    E_u z^[adverse F change/(4HM)]
       <=z [z^2(1-1/B)/(1-z/B)]^w.              WP3

At z=B/2, the zero-run factor is below two. Therefore

    E_u z^[adverse F change/(4HM)]
       <=B(2B^2)^w.                             WP4

Omitting some chosen waves or allowing gamma_j to vary does not hurt:
each adverse local contribution was bounded by its common 4H maximum.
The bound handles BOTH signs of beta and does not require last-table
orders to hold on X.

## WP3. True old physical prices dominate all paths in the patch envelope

At actual old depth k>=1, its anchor is R^kH and its unit is lambda^k c
modulo H. Each nonzero old offset has coordinate shift lambda^k B^j,
of sign (-1)^k and magnitude less than B^k before modular truncation.
Anchors and places B^j>=H have zero shift and can be removed from the
patch calculation because X holds them directly.

Consider an arbitrary nonzero nonnegative coefficient vector n_(k,j)
of the remaining old generators. Its genuine physical path cost is

    s>=H sum_(k,j) n_(k,j) R^k.

Its coordinate is a sum of signed sparse terms. Separate positive and
negative terms BEFORE applying nonnegative digit-support subadditivity.

Separate positive and negative terms into beta_+ and beta_-. Their
nonzero digit counts are bounded by w_+<=sum_even k n and
w_-<=sum_odd k n through ordinary nonnegative support subadditivity.
The total adverse change is the sum of its changes on adding beta_+
and then subtracting beta_-. The intermediate coordinate is again
uniform. Cauchy--Schwarz with z=sqrt(B)/2 invokes WP3 at z^2=B/4<B
for each signed portion. Its zero-run factor is below 4/3. Consequently,
with W=sum k n and theta=log(sqrt(B)/2),

    E_u exp(theta*adverse total F change/(4HM))
       <=B [B^2]^W.                             WP5

Indeed each portion's WP3 at B/4 is at most
(B/4)[B^2/12]^(w_portion); the square-root product is bounded, even
more loosely, by B(B^2)^(w_++w_-). Independence is not used. In
particular signed cancellations are never assumed to preserve a sparse
ordinary digit representation.

With M=R/256, an improving path requires adverse F change/(4HM)
greater than sum n R^k/(4M)=64sum n R^(k-1). Markov and WP5 bound its
improving-phase fraction by

    B product_(k,j) q_k^n_(k,j),
    q_k=B^(2k)(sqrt(B)/2)^[-64R^(k-1)].          WP6

Here q_1=2^64 B^-30. Moreover q_k<=q_1^k because
R^(k-1)>=k and the exponent is negative. Sum all nonzero coefficient
vectors, with at most m types at each depth. For q=q_1<=1/2 and
4mq<=1,

    patch phase fraction
       <=B[product_(k>=1)(1-q_k)^(-m)-1]
       <=8Bm q.                                WP7

## WP4. A genuine full-prefix source close to the exact actual endpoint

Let Y(i)=inf_(s in S_old) X(i+s), where S_old contains ALL actual old
gaps and the current H anchor. Then Y is a genuine full-prefix lower
patch, Y<=X, has the same affine period, and holds the full prefix.
Root's MD preserves Y_t<=X_t and the exact same defect mass E through
the actual current row and every following complete pass. Its exact
postrow baseline is WP2, without reinstalling any source.

The completed bound from WP7 is

    E<=32B H^2 m^2 M q_1,
    q_1=2^64 B^-30.                             WP8

Using m<=16B^4 and B>=2^16 gives

    E/(H^2M)<=2^77 B^-21 <1/1024.               WP9

This is the completed full-prefix-compatible exact-endpoint theorem.
M remains Theta(R), so WF's row fee remains Theta(H|J|R). The source
and its fully patched actual endpoint can be used for future-history
analysis without any unsupplied earlier orders or free stage reset.

For an actual robust row lower, choose the concrete beta_j=H/4.
Then gamma_j-g_j=g_j-H/4>=3H/4. In each M-block select all
M/4<=ell<=M/2 and all left subdigits z=0,...,M/4-1. These pairs stay
inside the M-block and have raw margin at least 3HM/16. They occur
at every chosen digit's actual entry. There are at least HM/16 selected
pairs per chosen pass and at most M/2 selected partners per left site.
MD and WP9 lose at most

    (M/2)E/(3HM/16)<=8E/(3H)<HM/384.

Thus the actual patched row has lower at least H|J|M/32. Its exact baseline
endpoint and conserved defect remain available for every following
complete pass.

The same finite once-rank restriction and O(DT) physical-margin argument
as SD makes the old prefix literally inert on Y, retains the actual
current-row endpoint coupling in the bulk, and keeps all comparisons,
scans and later sorting passes. No independent hard input is installed
at any later checkpoint.

The fresh independent audit checks 896 exact rational signed weighted
carry moments and 800 combined positive/negative-shift moments. Four
positive-cost full-prefix envelopes are followed through nine genuine
periodic complete passes; their exact WF baselines pay 4,672 shifts
and their original patched sources pay 2,584. It verifies 4,224
pointwise ordered-coupling entries, the exact explicit WF endpoints and
constant defect mass, including 1,032 originally patched phases with
mass 4,215,544. These small cases intentionally exercise substantial
nonzero patches and are not substituted for the production hypotheses.
Forty-nine exact large-integer parameter calculations separately check
the stated negligible-mass inequality. All checks completed with exit
code zero; the general mass bound follows from WP3--WP9.
