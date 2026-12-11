# Exact signed refunds in coherent reverse deletion

2026-10-27 solo continuation of RD. Unregistered, not Lean verified.
This applies the existing section307 first-collision formula. It does
not claim a new first-collision theorem or a worst-case cancellation bound.

## SR1. Two distinct nonnegative refunds, not one absolute-value allowance

At one RD deletion, let x be the ORIGINAL baseline entry, y=F_a(x),
and Q the CURRENT retained module of multiples of d ending in d. In each
true d-parent, use intrinsic ranks and take any shortest adjacent-NUMERIC-
label path from y to x. Its total length over parents is D=w+X from CD.

For each path edge (t,t+1), follow its first common chain under Q, as in
307. Let s be+1 if t is to the left of t+1 at that collision, else-1.
Let chi indicate that the collision chain has an earlier rank below t.
Every path edge collides because Q sorts each parent. Write n_(s,chi)
for the four counts, and put

    B_W=2[n_(-,0)+n_(-,1)],
    B_C=n_(+,0)+n_(-,0)+2n_(-,1).                 SR1

The old exact first-collision identities give

    W_Q(x)-W_Q(y)=D-B_W,
    C_Q(x)-C_Q(y)=D-B_C.

Subtract the actual baseline cleanup w,c,s_scan and use R=w+s_scan-c:

    Delta W = X-B_W,
    Delta C = X-s_scan+R-B_C,
    Delta scans = -s_scan,
    Delta TOTAL =2X-2s_scan+R-B_W-B_C.              SR2

These are EQUALITIES, strengthening RD's upper allowances. Both refunds
are nonnegative. Their totals are independent of the chosen shortest
path, since D and the endpoint fee differences fix them. Individual
collision locations/count subtypes need not be path independent.

The auxiliary rank-label path is a proof certificate determined from
the same x,y,Q. Its intermediate arrays are NOT asserted to occur in
the original baseline or pruned history. No independent optimization
or replacement of their actual input is used.

## SR2. Exact telescoping for the actual pruned word

Apply SR2 at every reverse deletion. The original prefix states still
provide every X_i,w_i,c_i,s_i,R_i. Each refund is computed with the
actual retained suffix module applicable at that deletion. Then

    W_pruned=W_baseline+sum_i(X_i-B_Wi),
    C_pruned=C_baseline+sum_i(X_i-s_i+R_i-B_Ci),
    scans_pruned=scans_baseline-sum_i s_i.          SR3

The initial baseline cost has not disappeared. A final upper improvement
requires a useful uniform estimate of these signed sums AND the baseline
cost. Observed cancellations or the mere existence of the nonnegative
refunds do not supply such an estimate. In particular they do not turn
the earlier smooth examples into sub-Pratt candidates.

## SR3. The unsigned price has an exact interval representation

Inside one d-parent, each actual a-cleanup transposition has intrinsic
numeric endpoints l_e<u_e. All transpositions have disjoint endpoints;
intervals from the same a-child are disjoint because its swapped ranks
are adjacent. Let T be the number of properly interleaving interval
pairs, l_e<l_f<u_e<u_f (unordered), excluding nested pairs. The standard
inversion count for a product of disjoint transpositions yields

    D=sum_e[2(u_e-l_e)-1]-2T,
    X=2sum_e(u_e-l_e-1)-2T.                        SR4

One can verify it directly by separating a pair's own comparison,
comparisons with fixed keys, and the four comparisons between two swapped
pairs: disjoint intervals give0, nested intervals need no correction,
and a properly interleaving pair saves2 from the sum of individual
transposition lengths. This arithmetic identity is not claimed new.

For t=a/d children, each interval can properly cross at most two
intervals per other child, so T<=(t-1)w. Nested interior occupancy can
still be large; subtracting crossings does not bound all prices by w.

Sorting intervals by their lower endpoint and maintaining a Fenwick
count of previous upper endpoints computes T in O(NlogN) per deletion.
The pure scratch_root_oct27_cleanup_interval_price.py implements this
and checks it against the independent full pair-distance computation.

## Verification on actual smooth and rough baseline words

scratch_root_oct27_signed_deletion_rebates.py tests72ordinary original
inputs throughN64, both a smooth column baseline and the compact rough
Gray baseline. It verifies348deletions and5019shortest-path edges. Two
different shortest-path choices give the same two refund totals; actual
whole-word W/C/scans satisfy SR3 exactly. SR4 is independently checked
against all physical-pair comparisons in each parent.

One N64 rough-Gray example has baselineW165,C1221,scans1100. Its retained
word hasW191,C1016,scans861. The original-history totals are X64,
s_removed239,R11, while B_W38 and B_C41. Thus the actual move change
is64-38=26, and comparison change64-239+11-41=-205. This is a finite
certificate, not an expected or worst-case rate.

The next missing theorem is a joint signed-fee estimate for a genuinely
useful rough/interleaved construction, not another independent maximum
for each collision. Main goal stays active; no final optimal order has
been proved by this note.
