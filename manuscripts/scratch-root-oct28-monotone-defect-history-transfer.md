# A conserved one-sided defect transfers robust inversions through the whole history

2026-10-28. A quantitative coupling for patching the signed XS source to
the true earlier prefix. It avoids multiplying an error-support radius
through every pass. It does not assert that the required prefix patch
has sufficiently small mass; that separate estimate remains open.

## MD1. One original pair of arrays and the same subsequent actual word

Let X and Y be two ordinary raw-key arrays with Y_i<=X_i at every
original physical site. Either use a finite array, or affine-periodic
arrays with the same period H and slope kappa>0:

    X(i+H)=X(i)+kappa H, Y(i+H)=Y(i)+kappa H.

For each execute the SAME subsequent complete-insertion gap word. Each
real complete pass is coordinatewise monotone, since each runner output
is its sorted order-statistic list. Consequently Y_t(i)<=X_t(i) at EVERY
checkpoint. Every pass preserves its array's sum, so the nonnegative
defect has constant total mass

    E=sum_i (X_t(i)-Y_t(i))
      =sum_i (X_0(i)-Y_0(i)).                    (MD1)

For a periodic array sum over one period. The zero-flux complete sort
has destination i+g(R_i-L_i), where R_i,L_i count right/left entry
inversions. Periodicity pairs all right and left edge orbits, so
sum_(one period)(R_i-L_i)=0. Its destination residues form a permutation;
therefore its height sum is preserved. This proves the periodic MD1.
Monotonicity and translation covariance follow by the stabilized finite
interior argument of XS2.

Raw ties in Y can be broken by the key's ORIGINAL physical index.
Treat keys as lexicographic pairs (raw value, original index), carrying
that index through every actual pass. Initially these pairs also satisfy
Y<=X pointwise. Monotonicity implies the same first-coordinate inequality
after sorting, and the first-coordinate mass remains conserved. Strict
inversions used below survive without requiring any claim about ties.
Once-rank-standardizing each original finite array preserves its complete
comparison trace; no reranking occurs midway through either history.

## MD2. Robust inversion transfer at each real entry

At pass t of gap g_t select ANY subset A_t of X's actual ENTRY runner
inversions, all satisfying the raw margin

    X_t(i)-X_t(i+ell*g_t)>=tau_t>0.

Let L_t bound the number of selected right partners of any one left
physical site i. If e_t(i)=X_t(i)-Y_t(i)<tau_t, then

    Y_t(i)>X_t(i+ell*g_t)>=Y_t(i+ell*g_t),

so EVERY selected inversion with that left endpoint also occurs in Y.
By MD1 at most E/tau_t left sites have e_t(i)>=tau_t. Each can lose
at most L_t selected edges. Hence the actual complete pass satisfies

    W_Y(t)>=|A_t|-L_t E/tau_t.                   (MD2)

Both sides count genuine successful insertion shifts, because complete
insertion exchanges every entry runner inversion exactly once. Summing
the SAME coupled histories gives

    sum_t W_Y(t)>=sum_t |A_t|-E sum_t L_t/tau_t. (MD3)

There is no error-support growth factor per pass. In the periodic version
all counts and E are per H-period. MD3 holds for arbitrary intervening
passes as well: they preserve nonnegativity and E. The chosen positive
margin, rather than a claim that ordinary move cost is raw-L1 Lipschitz,
is essential.

## MD3. Application to the exact whole-row signed source

Use XS with H=B^m, R>=16, B>=4R+6, and a in [RH/B,RH/(B-rho)),
rho=2R+3. Before each actual current pass XS5 guarantees, at phases
u_j>=B-ell,

    X_t(i)-X_t(i+ell*g_j)>=a(B-1)-ell*(g_j+a).

Choose L=floor(R/16), all ell=1,...,L, and tau=RH/4. Since
a<H/2, g_j<2H, B>=2, the right side is at least

    RH/2-(R/16)*(5H/2)=11RH/32>tau.

There are exactly H*L(L+1)/(2B) such selected inversions per row pass,
and each left site has at most L selected right partners. For ANY
pointwise lower patch Y of this one original X, MD3 yields

    W_Y(row)>=m H L(L+1)/(2B)-4m L E/(RH).        (MD4)

Thus, for example, the explicit sufficient condition

    E<=R H^2 (L+1)/(16B)                         (MD5)

retains at least half the selected row lower. As L is proportional to R,
the needed defect scale is E=O(H^2 R^2/B), with a sufficiently small
constant. This transfers the whole-row Omega(H m R^2/B) fee through a
single ORIGINAL patch; it does not independently patch each pass.

If the patch changes only epsilon*H original phases, by at most the
initial height range D=a*m(B-1), then E<=epsilon H D. A sufficient
scale is epsilon=O(R/(Bm)) with a sufficiently small constant. This is
a conditional consequence, not an established small-support property.

## MD4. The genuine earlier-order lower envelope is a possible patch

Let S be the positive semigroup of ALL actual earlier gaps, including
the current H anchor. For the original XS source define

    Y(i)=inf_(s in S) X(i+s).                     (MD6)

The infimum is attained: X has positive affine slope and bounded height.
It satisfies Y(i)<=X(i), affine period H, and Y(i+g)>=Y(i) for EVERY
g in S because g+S is a subset of S. Original-index tie breaking makes
these genuine strict old orders on the ordinary ranked source. Thus
the entire preceding word is inert on Y, while retaining all of its
actual comparisons and scans.

MD4 would prove a surviving row lower on this fully compatible original
input IF its actual defect mass satisfies MD5. That estimate is not
proved here. NF's second-frame obstruction shows that Y can differ from
X; it does not determine the total mass of the difference. PC's exact
recent-frame reduction can be used to compute the SAME semigroup in
MD6, not to discard any of its real constraints.

For exact finite-state checking write X(i)=kappa*i+v_(i mod H). Its
envelope height solves

    y_i=min(v_i, min_g [kappa*g+y_(i+g mod H)]),

using true physical gap costs kappa*g. This is a positive-cost shortest
path problem initialized with all original v_i. It never substitutes a
residue representative for the actual cost of an old gap. The accompanying
fresh verifier checks this closure, one-sided coupled passes, conserved
mass, and MD2 on actual entry inversions. It is not an asymptotic estimate
for MD5 or an optimal Shellsort bound.
