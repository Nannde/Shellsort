# A joint rank-path partition and a genuine row-deletion obligation

2026-10-17. Exact recording construction, still missing its growing bound.
This file does not claim an asymptotic improvement or merely replace that
missing bound with a named condition. It specifies the full numeric state
that the ongoing encoding proof must preserve.

Fix ONE whole actual word w on genuine q,q+1-held entry, with all real
matching parents. A physical ideal is B(a)={r+qj:0<=r<q,0<=j<a_r}.
It is finite, downward closed under the retained positional orders, and
contains no imposed rank order between incomparable positions. Let L(a)
be all legal internal numeric rank orders (linear extensions) of B(a).
For x in L(a), let F_w(x;a) be the sum of the actual smaller-endpoint
rank fees along the path that fills a. This field depends only on the
actual lower ideal and next physical key at every step; its wholeword
trajectory is the usual exact ordinary marked-key evolution.

Define the positive INTEGER recording partition at beta=ln2,

    Z_w(a)=sum_{x in L(a)} 2^(F_w(x;a)),       Z_w(empty)=1.          (PC1)

Keeping the same exact wholeword field f_w(a,r), grouping extensions by
their last physical key yields

    Z_w(a)=sum_{legal predecessors a-er} Z_w(a-er)*2^f_w(a-er,r).  (PC2)

This is a sum over coherent complete internal numeric orders. It does
not independently maximize each rank cut or resample the actual input.
Every predecessor's binary LOWER ideal differs, and every fee is the
actual named-key fee for that same lower ideal and the same whole word.

Consequently h_w(a)=log2 Z_w(a), restricted to normalized min(a)=0,
automatically obeys all noncarry inequalities

    f_w(a,r)+h_w(a)-h_w(a+er)<=0,              min(a+er)=0.         (PC3)

For a carry with v=a+er-one, the corresponding inequality before
normalization gives

    f_w(a,r)+h_w(a)-h_w(v)
       <= log2[Z_w(v+one)/Z_w(v)].                            (PC4)

Thus a uniform row ratio log2 Z(v+one)/Z(v)<=q p(q) supplies a genuine
ordinary all-length dual with price p(q), using the already-established
carry conversion. It is enough to bound the recording inflation caused
by ONE entire physical q-row; there is no word-length multiplier in PC4.
The ratio's ordinary combinatorial entropy is naturally O(q logq),
because the ideals have O(q^2) positions and only q extra positions.

That unweighted counting fact DOES NOT bound the weighted ratio. Deleting
a physical row may remove keys whose actual numeric ranks are spread
through O(q^2) positions. It cannot be charged as q adjacent NUMERIC
label exchanges. A successful proof must encode the genuine extra
successful-comparison bits of the row insertion, or give a close wholeword
reference with a proved numerical Kendall/footrule budget. Merely bounding
the number of unweighted preimages does not discharge PC4.

The new partition-carry.py computes both normalized min0 ideals and one
unrolled row of min1 ideals using PC2 with exact integer arithmetic. It
checks PC3 as integer inequalities. At q4/6/8 the maximum row log ratio
per q for the empty word is1.7443/2.3660/2.8349; for the first Gray band
it is1.9374/2.5056/2.9436. For the full static-window word it is1.8472
at q4 and3.0555 at q8. This is finite calibration only, no extrapolated
uniform estimate. The empty-word growth illustrates why a baseline
O(logq) recording entropy is legitimate and cannot be silently omitted.

The live positive target is to limit the ADDITIONAL weighted row entropy
for a structured shared wholeword, for example to O(q logq loglogq).
This would give a sub-log-squared moves budget without needing a small
pass count or a single-phase bank loss. It remains unproved. The more
flexible independently flipped balanced-trie law preserves the same gap
set and retained output, and could be used in one offline common-word
encoding argument; its mean on separate inputs is not a fixed-word proof.

ROW TRANSPORT CAUTION. The row in PC4 consists of the keys initially at
the first physical q positions. After the actual even child these keys
may occupy scattered positions; they are NOT necessarily the first
physical row of the odd-phase entry. A count such as choosing q insertion
positions among O(q logq) ranks at that later entry only applies to that
later physical row. It cannot be used for PC4 without encoding the true
transported key set or explicitly coupling its symmetric difference with
the child's own row-extension record. Replacing one deleted row by the
other at no cost would discard exactly the common phase information this
partition was introduced to preserve.
