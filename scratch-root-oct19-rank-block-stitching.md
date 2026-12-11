# One fixed finite word on a localized input of arbitrary physical length

2026-10-19 root continuation. This gives an explicit SAME-input rounding
bridge for move bounds, using the existing whole-word adjacent-numeric-
label Lipschitz theorem (307/342). It is not an improved unrestricted
Shellsort asymptotic bound. The rounding is an analysis reference, not
an extra operation in the sorting word. No free prefix or scans are
assumed, and no frozen registration is modified.

## BS1. Repair only misfiled keys

Let x be an ordinary rank permutation of length N, with

    D_i=|x_i-i|,     Q(x)=sum_i D_i^2.

For an integer m>=1 and shift s in {0,...,m-1}, partition the integer
line into intervals [s+jm,s+(j+1)m), intersected with [0,N). Use the
SAME intervals to partition physical sites and numerical ranks.
Call site i bad exactly when i and x_i lie in different intervals.

Keep every nonbad site unchanged. List the bad sites in increasing
physical order and fill them with the bad keys in increasing numeric
order. Call the resulting ordinary permutation y_s. This operation
puts every key in its correct interval: for each interval I,

    #bad physical sites in I = #bad numeric keys belonging to I.

Both counts equal |I| minus the number of nonbad site/key pairs in I.
Monotone matching of the sorted bad keys with the sorted bad sites
therefore respects every interval. All ranks and sites are the
original ones; no padding is applied to the actual array.

The rearrangement inequality for absolute distance gives

    sum_bad |(y_s)_i-i| <= sum_bad |x_i-i|.

Indeed the original assignment of the same bad-key multiset to the
same bad sites is an available competitor. Triangle inequality and
the unchanged good sites imply

    sum_i |x_i-(y_s)_i| <= 2 sum_bad D_i.                  (BS1)

For a uniform shift s, the probability that i is bad is exactly
min(D_i/m,1). Consequently

    E_s sum_i |x_i-(y_s)_i|
       <=2 sum_i D_i min(D_i/m,1) <=2 Q(x)/m.             (BS2)

This reference is NOT the stable physical sorting of all keys by
block label. Such a stable partition can shift a long block's good
interior and need not satisfy BS1. Only the misfiled keys are moved.

## BS2. Execute one word on the reference and on the actual input

Fix ANY legal word w for length m which sorts every m-input, and let

    A_w(m)=max_(z in S_m) W_w(z).

Apply the very SAME gap list to any other physical length N, deleting
only gaps >=N. It still includes1 and really sorts that actual array.
On y_s every key lies in its own rank/site block. All cross-block
comparisons are ordered forever; every complete pass decomposes into
its ordinary restrictions to the individual contiguous blocks.

For a block of length ell<=m, this restricted cost is at most A_w(m).
To see this, append m-ell increasing largest ranks to that ONE
reference block. All comparisons involving the appended tail are
ordered, so the same word has exactly the original block's moves.
This is a proof of a cost inequality, not padding in the algorithm.

There are at most N/m+2 nonempty blocks, hence

    W_w(y_s) <= (N/m+2) A_w(m).                          (BS3)

The existing whole-word Lipschitz result gives, for two ordinary
permutations on the same keys,

    |W_w(x)-W_w(y)| <= Kendall_numeric_labels(x,y)
                       <= sum_i |x_i-y_i|.             (BS4)

There is no word-length multiplier in BS4. Choose one shift whose
BS1 cost is at most the average in BS2; this shift is only a proof
reference, while the EXECUTED word w is independent of x and s.
Combining these facts proves the all-N, same-input bridge

    W_w(x) <= (N/m+2) A_w(m) + 2 Q(x)/m.                 (BS5)

One can retain the stronger term
2 sum_i D_i min(D_i/m,1) instead of 2Q/m. No independent optimizing
input, rank reference, or word is selected at each pass. The single
reference's complete suffix is compared once to the actual suffix.

## BS3. Localized acquisition and the exact scope

Suppose a PAID real prefix has obtained Q(x)<=C N R^2. Any finite
all-original-input word certificate A_w(m) then yields an actual
sorting suffix with moves at most

    (N/m+2) A_w(m) + 2 C N R^2/m.                       (BS6)

Taking m of order R^2 makes the rounding fee O(N), with its explicit
finite-block endpoint term 2 A_w(m). This endpoint term is not free
when N is comparable to or smaller than m. The same argument applies
separately to K-runners after normalizing their actual key orders;
their local squared displacements and all their endpoint terms must
then be summed, rather than replacing them by independently attained
maxima. No claim that these local moments are automatically Q/K^2
is made without proving such a comparison.

For comparisons/scans every executed pass still pays its actual
B_w(N)=sum_(g in w)(N-g)_+. The universal transfer only gives

    C_w(x)<=W_w(x)+B_w(N),
    TOTAL_w(x)<=2W_w(x)+2B_w(N).

BS5 does not turn a MOVE-optimal m-word into an equally economical
comparison word at length N: B_w(N)/N may be much larger than
B_w(m)/m. It does not improve the existing finite-seed regularity
theorem by itself or obtain localization for free. Its constructive
purpose is to use one genuine localized checkpoint with a finite
ordinary word, while paying its block boundaries without a pass-
count amplification. Research on the final whole-history payer
and actual word construction continues.
