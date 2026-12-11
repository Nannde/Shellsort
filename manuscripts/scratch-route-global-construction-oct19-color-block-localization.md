# Whole-word color coupling and hard-displacement localization

2026-10-19. A genuine all-history move estimate. This strengthens the
hard-displacement specialization of root's BS block stitching. It does
not yet give a new unrestricted Shellsort asymptotic bound. No frozen
registration or old verifier is changed.

## CB1. Exact color coupling for arbitrary complete insertion passes

Let pi be any nondecreasing map on the distinct original numeric ranks.
Start two arrays x,y with pi(x_i)=pi(y_i) at every physical site. Apply
the same arbitrary complete-gap word w to both arrays.

Sorting each g-runner and then applying pi is exactly the same as
applying pi and sorting each g-runner. Thus the two color arrays remain
identical at every pass boundary. A complete insertion g-pass costs
exactly the number of strict inversions in its entry g-runners. Its
cross-color inversion count is determined by the common entry color
array, hence is identical for x and y. Its remaining cost is precisely
the number of actual successful insertion exchanges whose two keys
have equal color. Therefore, summing the SAME two histories,

    W_w(x)-W_w(y)=U_pi(x)-U_pi(y) <= U_pi(x),             (CB1)

where U_pi counts successful exchanges with equal color. This uses
neither matching, a bound on the pass count, nor a micro-comparator
coupling. The intermediate insertion algorithms may take different
branches; the runner-inversion identity proves the equality.

## CB2. A block repair preserving the color array

Suppose x is an ordinary length-N permutation with

    |x_i-i| <= H

for an integer H>=0. Choose integer m>2H and a uniform shift
s in {0,...,m-1}. Use the same shifted intervals of width m to partition
sites and numeric ranks. For every lattice boundary b=s+jm, define
the numeric band

    I_b=[b-H,b+H) intersect [0,N).

Empty bands may be discarded, but keep a nonempty band even when its
center b is outside (0,N). These bands are disjoint. A misfiled
site/key pair crosses exactly one internal
boundary b. Both the site and its original key belong to I_b. At this
boundary the number of keys crossing left-to-right equals the number
crossing right-to-left: their difference is the difference between the
number of sites and keys strictly left of b, namely zero. No key can
cross two boundaries since its displacement is at most H<m.

At each boundary independently, sort the misfiled sites and fill them
with the misfiled keys in increasing order. The equal crossing counts
make every repaired key belong to the correct physical block. All
other keys stay fixed. Call the reference y_s. The repair only permutes
keys inside a single I_b at a time. Give all ranks in I_b one color and
all ranks outside the bands distinct singleton colors. This is a
nondecreasing quotient pi_s and pi_s(x_i)=pi_s((y_s)_i).

## CB3. Actual-history self absorption

Let w be ANY fixed word and A=max_(z in S_m) W_w(z).
It need not contain gap1, sort its seed inputs, or be a completed
suffix. Execute this SAME word on x and y_s.
On y_s all comparisons crossing the reference blocks are ordered.
Every block has length at most m, and padding a single block by sorted
largest ranks bounds its cost by A. Hence

    W_w(y_s) <= (N/m+2) A.                             (CB2)

For one fixed successful exchange in the actual x-history, let its
numeric endpoints be a>b and delta=a-b. The number of shifts for
which both endpoints lie in one band is exactly

    (2H-delta)_+,

out of m shifts. Clipping at rank0 or rankN does not change this
count because all lattice bands, including nonempty exterior bands,
were retained as colors. In particular,
the probability is at most 2H/m. The actual x-history does not depend
on the proof shift, so expectation of CB1 gives

    W_w(x) <= (N/m+2) A + (2H/m) W_w(x).

Consequently

    W_w(x) <= [(N/m+2)/(1-2H/m)] A.                  (CB3)

One may retain the sharper same-history correction

    W_w(x) <= (N/m+2) A
               + (1/m) sum_actual_swaps (2H-delta)_+. (CB4)

Thus m>=4H gives W_w(x)<=2(N/m+2)A. The additive endpoint
term 2A remains explicit. For N<=m the separate sorted-high padding
argument gives W_w(x)<=A directly. H=0 is the already sorted case.
This is an all-N move theorem, not a restriction to independent
rank cuts or independently optimized block histories.

## CB3a. Remove the endpoint term by actual separated copies

For any integer k, concatenate k translated copies of x, giving copy j
the numeric rank interval [jN,(j+1)N). The displacement bound is still
H. During the SAME word all cross-copy comparisons are ordered and
stay ordered; each copy follows exactly its original history. Thus
the actual cost on the concatenation is k W_w(x). Applying CB3 at
length kN, dividing by k, and letting k tend to infinity proves

    W_w(x) <= N A/(m-2H).                             (CB3a)

No infinite array or extra copies are executed by the algorithm. Each
finite concatenation is a proof witness for the same finite word and
the same original history. This applies for every N, including N<m.
For H=0 the actual cost is zero; formula CB3a remains valid.

In particular, if a retained additive order S has conductor c, every
ordinary S-held input has H<=c-1. Delete from w only passes whose gap
already belongs to S: they are genuine noops throughout, since every
complete insertion pass preserves all held orders. The resulting
fixed suffix U therefore satisfies, on every length N,

    W_U(x) <= N A/[m-2(c-1)]                         (CB3b)

whenever m>2(c-1). This is a linear-conductor finite-original-word
bridge. It does not pay the actual prefix acquiring S, or the scans.

## CB4. Converting a paid exponential checkpoint to hard displacement

Suppose an actual checkpoint has

    sum_keys exp(c |position-rank|/R) <= A0 N,

with absolute c,A0 and R>=1. Every inverted exchange decreases every
convex displacement sum, so this inequality persists under all later
passes. Execute all gaps N-1,N-2,...,H. Every pass is matching: at its
entry 2g and 3g have already been executed, or are vacuous. For a
successful g-edge its endpoint displacement magnitudes sum to more
than g; the successful pairs are disjoint. Therefore

    W_g <= A0 N exp(-c g/(2R)),
    sum_(g>=H) W_g <= C N R exp(-c H/(2R)).            (CB5)

Take H=ceil(C0 R log(2R)) with C0 sufficiently large. This is a real,
input-independent prefix with O(N) moves, though possibly quadratic
scans. Its exit is held by every gap>=H. For a key a at site i, if
a-i>=H then its right-side smaller-key count is at least a-i>H-1,
but every such key must lie within H-1 sites of i, a contradiction.
The symmetric argument applies to i-a>=H. Thus max displacement is
at most H-1. If H>=N the same displacement conclusion is vacuous but
true without executing any pass.

Combining this real prefix with CB3 permits an arbitrary finite word
at m of order R log(2R) to be used on the localized all-N input with
the actual whole-history suffix bound

    O(N) + O(N/m) A_w(m).                             (CB6)

There is no claim here that a good worst-input finite word A_w(m) has
already been found. Dense tail scans and the complete suffix scans
remain payable for comparisons. The purpose is a smaller true move
localization scale, with both the executed prefix and boundary repair
fully accounted for.

## CB5. A soft-to-hard analysis reference paid by the actual tail

There is a second route which requires no executed dense repair.
Fix integer H>=1. Call an ORIGINAL key a bad when its original
displacement D_a=|position_x(a)-a| exceeds H. Put every bad key at
its correct physical site a. Fill the remaining sites by the good
keys in their original physical relative order; call the result y.

List the good original sites p_1<...<p_l and the sorted good numeric
ranks t_1<...<t_l. The original matching of these two sets has maximum
distance at most H. The monotone matching has no larger bottleneck,
so |p_j-t_j|<=H. (For example t_j>p_j+H would leave the first j
sites fewer than j possible matched ranks; the reverse inequality
is symmetric.) The original good key at p_j is placed at t_j in y,
and therefore its displacement in y is at most 2H. Bad keys have
zero displacement. Thus y has maximum displacement at most 2H.

Here is the fully paid label-distance estimate; preserving good-key
relative order alone would not give an O(tail footrule) estimate.
For a key pair whose physical relative order differs between x,y,
at least one key is bad. Every such pair is an inversion in exactly
one of x or y. Weight each changed pair by its numeric span delta.

For an old inversion a>b at sites i<j, delta<=D_a+D_b. Charge it to
an endpoint with maximal original D, breaking ties deterministically.
If the pair has a bad endpoint, the charged endpoint is bad. For a
fixed charged bad key a, every charged partner has numeric rank
within 2D_a of a, so there are at most 4D_a partners and each span
is at most 2D_a. Hence the old-inversion weighted total is at most
8 sum_bad D_a^2.

For a new inversion in y involving a bad key, the other endpoint is
good, since bad keys occupy their own sites. The good displacement
bound 2H implies the pair's numeric span is less than 2H. A bad key
has at most 4H such partners; their weighted total is at most 8H^2.
Summing gives at most 8H^2 #bad <=8 sum_bad D_a^2. Consequently

    sum_changed_key_pairs delta <=16 sum_(D_a>H) D_a^2.

A shortest physical-adjacent-swap path from x to y crosses exactly
the changed key pairs, each once. One physical-adjacent exchange of
keys a,b changes the physical label L1 distance by 2|a-b|, and can
also be implemented by 2|a-b|-1 adjacent-NUMERIC-label transpositions.
Triangle inequality therefore gives BOTH bounds

    sum_i |x_i-y_i| <=32 sum_(D_a>H) D_a^2,
    d_numeric(x,y) <=32 sum_(D_a>H) D_a^2.              (CB7)

This does not claim that physical-adjacent and numeric-adjacent
Kendall metrics coincide; the weighted transposition implementation
explicitly pays their difference.

The whole-word numeric-label Lipschitz theorem and CB3a now imply,
for every fixed (possibly partial) word w and m>4H, the all-N actual bound

    W_w(x) <= N A_w(m)/(m-4H)
                 +32 sum_(D_a>H) D_a^2.              (CB8)

Only x is executed. The entire comparison to y is made once for
the whole word, with no pass-count amplification. On an actual
exponential-displacement checkpoint of scale R,

    sum_(D>H) D^2 <= C N R^2 exp(-cH/(2R)).

Indeed D^2 exp(-cD/(2R))<=C R^2 and apply the remaining half of the
exponential tail. Taking H=ceil(C0 R log(2R)) and m>=8H proves

    W_w(x) <= 2N A_w(m)/m + C N.                      (CB9)

This retains the R log R localization scale without adding any
repair passes or scans. The actual earlier prefix acquiring the
exponential checkpoint is still separately payable, and A_w(m)
must be a true worst-original-input finite-word certificate. A
partial block's output properties do not transfer merely from this
move estimate; they require their own same-input proof.

## CB6. Independent literal checks

The adjacent underscore-named script checks 8,412 complete histories,
97,377 proof shifts, and 144,649 actual successful insertion exchanges.
It verifies the exact cross-color cost identity and the exact averaged
same-band span formula. Separately it checks 36,906 soft-reference
instances, including every permutation of lengths2 through7 at every
nontrivial threshold: the hard cap, changed-pair incidence, weighted
flip bound, and label-L1 comparison all pass. These fresh checks do not
replace the all-size proofs above and do not rerun a frozen verifier.
