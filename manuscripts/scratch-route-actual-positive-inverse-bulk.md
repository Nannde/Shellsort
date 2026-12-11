# Finite inverse clusters have a linear bulk term even with two tiny defects

2026-10-18. Unregistered ongoing actual-fee research. This is a structural
calibration for a positive common-history bound, not an asymptotic stopping
result. No frozen artifact is modified and no old verifier is executed.

For every even N=2m>=8, let

    Y=(1,0,2,3,...,N-3,N-1,N-2).

Starting from this ONE Y, inverse-swap every pair (i,i+3) with
i=0,2,...,N-4, and call the resulting ordinary permutation X. The selected
pairs are physically disjoint. They are all genuine inversions in X,
because Y_i<Y_(i+3) at these locations.

X is 2-sorted. On the even positions its values are

    3,5,7,...,N-3,N-2,N-1,

with the evident shortened middle for N8. On the odd positions its values
are

    0,1,2,4,6,...,N-4.

Both lists strictly increase. Thus 6-order is also held. To check 9-order,
consider an even i with i+9<N: away from the last two positions,
X_i=i+3 and X_(i+9)=i+6, and the end corrections only improve the strict
inequality. For odd i, X_i<=i while X_(i+9)>=i+9. Thus 9-order is held.
Consequently the literal complete g3 insertion pass is the isolated
matching just constructed and recovers exactly Y, with

    W_3(X)=m-1=(N-2)/2.

The SAME output has exactly two ordinary inversions, (1,0) and
(N-1,N-2). Each has rank span1. Therefore

    W_1(Y)=L_(1,0)(Y)=2,
    L_(1,r)(Y)=H_(1,r)(Y)=0 for every integer r>=1.

This shows why a quantitative version of the finite zero-defect inverse
lock cannot bound the earlier matching fee by a constant multiple of
the output predecessor's unweighted, rank-span, or rank-excess inventory,
with constants depending only on R2,g3. All such output inventories are
constant here while the true fee grows linearly.

The inverse implication closure is one long R-run. Its terminal defect
is tiny but enables a bulk-length forced activation cluster. A viable
wholeword budget can still contain O(N) bulk capacity, or record that
cluster as a periodic background; what remains necessary is to show that
different phases cannot each spend a fresh copy of that same capacity.
This example does not refute such a common cross-layer estimate.

The fresh exploratory script `scratch-route-actual-positive-inverse-stability.py`
independently implements complete ordinary insertion, held-order tests,
and actual h-chain inversion count. It was created only for this
continuation, and does not import any old verifier or registration.
