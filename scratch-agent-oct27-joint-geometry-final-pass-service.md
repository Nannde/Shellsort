# A paid coupled-bank service bound for the actual final gap-one pass

2026-10-27. Same CB original law; arbitrary actual rough prefix allowed.
This proves one genuine generic-history service case, with exact finite
boundaries. It does not prove the missing service theorem for every gap.

Use the CB definitions q=2^K, D=q^2, n=64 K^2 q^3, original parameter
matchings, and raw arrays. Denote by R_E the ordinary rank permutation
at the current entry after any fixed actual prefix. Let S_E be the raw
array sorted globally. Let W_1(E) be the successful shifts of the REAL
next complete gap-one insertion pass. There is no matching premise.

Put s_K=sum_(j=0)^(K-2) sum_(ell=0)^(K-j-2) 2^(-ell), so s_K<2(K-1).
Then the full coupled bank satisfies

    Phi_before-Phi_after
       <= [4 s_K/q] E W_1/n + [8 s_K D^2/(nq)]
       <= [8(K-1)/q] E W_1/n + (K-1)/(4K^2).       FS1

Thus a final gap-one pass with small actual W cannot discharge many
outstanding coupons merely by reusing its inversions across the K^2
original parameter couplings. Its reuse factor has a K/q discount.
The original CB finite sorting bound gives the useful state inequality

    Phi_before <= [8(K-1)/q] E W_1/n + 3/(8K).     FS2

All sample expectations are under the same original CB input law. In
particular, E W_1 is not a fresh worst case chosen independently of the
current prefix or the coupon stock.

Proof of the boundary estimate. The original raw displacement bound
implies |S_E(i)-i|<=D by the elementary order-statistic bound. CB's zero
mean periodic flow gives S_E(i)=i for D<=i<n-D. Consequently

    B_E=sum_i |S_E(i)-i| <=2D^2.

The rank map is assigned once to the original raw key set, so for EVERY
later state sum_i |A_E(i)-R_E(i)|=B_E. Therefore

    ||A_E-S_E||_1
       <=sum_i |R_E(i)-i|+2B_E
       <=2W_1(E)+4D^2.                            FS3

The final inequality is ordinary Spearman footrule <= twice Kendall
inversions. It concerns the actual entry permutation; those inversions
are exactly the actual gap-one insertion shifts. It is valid after any
earlier gap order, rough pass, repeated pass, or adaptive insertion
comparison trace.

For every one of the ORIGINAL perfect sample matchings, triangle
inequality gives

    ||A_E-A_F||_1-||S_E-S_F||_1
       <=||A_E-S_E||_1+||A_F-S_F||_1.

Each endpoint marginal is the same original law. After averaging FS3,
the right side is at most 4 E W_1+8D^2. Divide by n q 2^ell and sum
the original dimensions once. This proves the first line of FS1;
s_K<2(K-1) and D^2/(nq)=1/(64K^2) give its second line. Add
Phi_after<=1/(8K) from CB to obtain FS2.

The same proof isolates a slightly stronger CURRENT ordinary stock:
replace 2 E W_1 in FS3 by E sum_i |R_E(i)-i|. The final-pass fee is
only one payer for that actual stock. No independent input maximizer
or new rank relabeling is needed.

Under root's exact fractional inversion-load identity, FS1 equivalently
controls the average total load on the actual entry inversions of this
gap-one pass. It is an average load bound, not the false claim that
every one of its inversions has a bounded individual load.

The obstacle to simply replacing one by arbitrary g is concrete: the
sorted key set on a g-runner need not consist of consecutive ordinary
ranks. Large holes between adjacent output keys can amplify raw value
transport even when that runner has few entry inversions. Its output
also retains a sample-dependent allocation of keys among runners.
RE's immutable-color routing entropy is one actual payer for changing
that allocation, but attaching precisely those holes to a single
telescoping routing bank is still unproved. FS1 must not be exported
to arbitrary g by silently treating each output runner as consecutive.

The companion fresh checker exercises actual rough prefixes, fixed
original couplings, rank maps, raw boundary sums, real final inversion
counts and both inequalities in FS1. It is independent of old CB
audits and does not certify an all-gap service bound.

## FS3. Arbitrary mixed small-gap suffixes pay the outstanding bank jointly

Take ANY actual prefix, followed by ANY actual suffix which sorts every
sample and whose effective gaps are all at most G. The suffix can have
arbitrary order and repeated gaps, and may use nonmatching passes. Then

    Phi_entry <= [8(K-1)(2G-1)/q] E W_suffix/n +3/(8K).  FS4

In particular, for 1<=G<=q/(16K), the coefficient is less than one:

    E W_suffix >= n[Phi_entry-3/(8K)].              FS5

This is a genuine whole-suffix service theorem, with no per-pass
resampling or independent choice of a worst input at its different
gaps. It rules out carrying many unpaid coupons into an arbitrarily
long, cleverly interleaved small-gap tail and then discharging them
for few actual successful shifts. The inequality permits an arbitrary
earlier rough prefix; only the suffix is restricted.

Proof. Let I_entry(E) be the ordinary global inversion count at suffix
entry. Every actual inverted exchange at physical distance g decreases
ordinary global inversions by exactly 1+2t, where t is the number of
strictly intermediate physical sites whose key lies numerically
between the two exchanged keys. In particular the decrease is at most
2g-1<=2G-1. All successful insertion shifts are those actual exchanges;
their complete word ends with zero inversions. Consequently, for EACH
original sample,

    I_entry(E) <=(2G-1) W_suffix(E).

Apply FS2 at that same current entry with its hypothetical global
gap-one fee W_1(E)=I_entry(E). That hypothetical pass is used only to
identify the state statistic. It is not inserted into the actual word,
and its scans or comparisons are not credited to the suffix. Average
the pointwise inequality under the original law to obtain FS4. The
coefficient in FS5 follows from 8(K-1)(2G-1)/q<16KG/q<=1.

The initial bank can already have been consumed by the earlier large
gaps. FS4 therefore does not alone yield K-squared total traffic. The
remaining unrestricted obligation is a true bound for that earlier
large-gap consumption, or another joint history mechanism which makes
many large-gap passes pay by their scans. This theorem has not silently
assumed that the bank stays at its initial value until the cutoff.

Fresh verification after adding FS3 checked 21 rough-prefix/final-pass
instances with 11,245,948 actual final shifts, and nine further actual
mixed suffixes with 4,886,429 shifts. The suffix checker independently
counts the entry ordinary inversions and verifies their pointwise
bound by (2G-1) times the actual suffix shifts before using any bank
inequality. The short finite lengths are only inequality tests with
the displayed boundary term; they are not substituted for the larger
declared CB length in the small-error asymptotic statements.
