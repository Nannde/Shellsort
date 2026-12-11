# Selective exact compilation with a shared ordinary packet budget

2026-10-27. Root integration of the proved direct-fold packet theorem FP
and OP's exact macro endpoints. This is a complete paid certificate for
a fixed hybrid word, not a claimed sub-Pratt rate. Unregistered, not Lean
verified. It does not combine the moves of one word with another's scans.

## SC1. One actual row and a predetermined implementation choice

Let g_1,...,g_m be one row with strictly decreasing 2-adic valuations.
On every actual direct macro entry, 2g_i is held and its entry runner
inversion graph has degree at most U_i. The bounds U_i are determined
before the original input from actual retained-order certificates.
For OP, one may use the exact number of still-missing odd multiples of
g_i, less than ell, or the uniform cap(ell-1)/2.

Each macro may be implemented either by its one direct complete pass or
by a fixed exact-output kernel of a_i matching passes. OP supplies these
kernels with real parents. Choose a subset S of compiled macros before
input; let D be the remaining direct indices. Each compiled macro has
exactly the direct g_i-sort endpoint on its actual entry. Consequently
the chosen hybrid and the all-direct row have IDENTICAL arrays at every
macro boundary, by induction. The actual internal swap histories differ.

Compiled work is paid using its OWN real kernel moves/comparisons/scans.
The all-direct trajectory is used below only to bound swaps of macros in
D, where it is exactly the actual hybrid trajectory. No other direct
macro's fee is added to the hybrid's cost.

## SC2. The full-row origin proof can pay only the selected direct folds

Fix a set I of k original named keys. Run FP's analytical support unions
along the entire virtual all-direct row, including the macros in S.
The actual macro endpoints are the hybrid endpoints. These unions are
not extra executed passes. All increments of the support log potential
are nonnegative; discarding increments at the compiled indices does not
invalidate the proof for the direct ones. Thus

    sum_(i inD) W_II(i)/U_i <= k log_2 k/2,            (SC1)

with zero-degree folds omitted. In particular, with U=max_(i inD)U_i,

    sum_(i inD) W_II(i)<=U k log_2 k/2.

The earlier single-key doubling version also gives

    sum_(i inD) W_II(i)
       <= k * sum of the largest floor(log_2 k) U_i among i inD.

Use either valid certificate, not a fictitious factor1/2 on the latter
top-cap expression. Real outside-key motion WITHIN the stated whole row
is present in FP. Arbitrary unrelated extra passes cannot be inserted
while silently retaining its valuation argument.

## SC3. Common rank offsets and an honestly paid coarse remainder

Choose an integer packet width d>=1, before input. Offset the partition
of ORIGINAL ranks into consecutive width-d intervals. For every offset
the total internal direct fee is at mostU n log_2 d/2. For an actual
direct swap of rank span delta, its probability of crossing a packet
boundary is min(1,delta/d). Hence

    W_D <= U n log_2 d/2 + (1/d)sum_(actual direct swaps)delta.

Let Q(x)=sum_keys(position-rank)^2 on the actual hybrid array. A direct
swap at gapg drops Q by exactly2g*delta. If G=min_(i inD)g_i,

    W_D <= U n log_2 d/2 + Delta Q_D/(2Gd),           (SC2)

where Delta Q_D is the ACTUAL decrease across only the direct macros.
Compiled macros also decrease Q, so Delta Q_D<=Q_entry. This is ONE
row-entry bound, not a fresh Q stock per direct target. For several rows
one may retain the actual per-row Delta Q_D; independent row caps can
be substituted only as valid uppers, not counted as disjoint losses.

For uniform kernel length a, and a proved actual entry Q<=nV,

    TOTAL_hybrid <= n[3a|S| + U log_2 d
                             + V/(Gd) + 2|D|].       (SC3)

All scans are accounted for: compiled TOTAL<=3na per macro, direct
comparisons<=W_D+their scans, and direct scans<=n|D|. One can keep
the smaller exact scan sums instead. If D is empty, use3nam directly;
no undefined G or empty degree maximum is introduced. If all direct
degrees vanish, those macro moves are0 and only their scans are paid.

This also shows why a small internal packet price alone does not close
the OP target: V/(Gd) must be small at the SAME entry. Taking d polynomial
in h gives the hoped-for internal n ell logh scale, but the coarse term
is not assumed affordable.

## SC4. An exact finite selector for this specific complete certificate

For OP let a be common to the row. Restrict packet widths to powers of
two d=2^b, making (SC3) rational whenever V is rational. For any fixed
thresholds G and U, every index with g_i<G or U_i>U must be compiled.
Conversely compiling exactly this mandatory set makes all other direct
indices satisfy the thresholds. Since3a>=3>2, voluntarily compiling an
additional admissible index increases the stated explicit implementation
cost without improving these fixed thresholds. Thus among all subsets
whose actual minimum direct gap and maximum direct cap are specified,
the mandatory set minimizes (SC3).

Enumerating G among the row's physical gaps and U among its degree caps,
plus the all-compiled case, consequently optimizes (SC3) over ALL subsets
for each prescribed width. This is exact only for the displayed upper
certificate, not the actual worst-input fee. Arithmetic choices are made
before input; the selected word is fully fixed. One may additionally
take the minimum with any existing complete per-node hole certificate.
The selector does not make V or the parent orders free.

## SC5. Degree-scale payment removes an unnecessary small-packet logarithm

FP6 subsequently proves the component bound with phi_U(s)=s for s<=U
and phi_U(s)=U[1+ln(s/U)] for s>=U. Its potential increments are
nonnegative also at the virtual compiled folds, so the selective proof
gives W_D<=n[phi_U(d)-1]+Delta Q_D/(2Gd), for U>=1. Take the minimum
with Ulog_2(d)/2 and (d-1)/2. The last is the existing one-interaction-
per-named-pair bound in a strict-valuation row, summed over packets.
No such internal estimate pays external crossings for free. Thus

    TOTAL_hybrid<=n[3a|S|+2B(U,d)+V/(Gd)+2|D|],
    B(U,d)=min{Ulog_2(d)/2,phi_U(d)-1,(d-1)/2}.       (SC4)

At d=2^b the exact selector uses a rational safe version: when d>U,
replace ln(d/U) by the least integer e with U2^e>=d. This is an upper
because ln x<=log_2 x for x>=1. All resulting price comparisons are
exact rational. The older logarithmic bound remains an alternative, so
the refined price cannot be worse. The same mandatory-subset proof
optimizes this displayed certificate for fixed gap/cap thresholds.

For d equal to U times a polynomial in logh, the analytical internal
price becomes O(U[1+loglogh]). This does not show that V/(Gd) is small
on the ACTUAL OP entrance. That coarse term remains open even after
selective compilation; an internal factor saving is not a final rate.

## Verification scope

The companion new checker compares the threshold selector with brute
force over every subset on small synthetic and OP rows, using exact
rational prices. Separate literal ordinary histories verify true parents,
compiled/direct endpoint equality, actual matching kernels and the
selected total bound. Tests do not prove the unavailable small-V or
coarse-payment premise for growing OP rows. FP's independent all-input
proof supplies the packet bound; no frozen audit is rerun.

Final fresh checks:320 selector cases (original and rational degree-scale
versions) agree with exact brute force over ALL subsets;32 ordinary hybrid
histories verify312 actual macro exits, true kernel parents and the full
SC4 bound. These validate this implementation, not a growing-H upper.
