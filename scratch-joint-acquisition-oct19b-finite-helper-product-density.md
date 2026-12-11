# Finite helper product density with a shared actual support

2026-10-19. Constructive continuation; no final worst-MOVES or TOTAL
improvement is asserted. This is an elementary finite-helper bound,
not an unproved general edge theorem for all S-unit differences.

## PD1. Growing global relation selection at a paid lower-order bill

Put L0=log(2+N), and for sufficiently large N choose one integer

    ell=floor(c L0/log^3(2+L0)), at least 4.

In each DA phase reserve s=ceil(C ell log(2+L0)/log B) final digit
kernels as paid; pay the whole phase when s>=t. Select all earlier
digit offsets against all previously selected unpaid helpers, ruling
out signed relations of length at most ell whose grouped net
coefficient is nonzero in any core. A relation with nonzero new-core
coefficient forbids at most one offset. If its new coefficient is
zero, the older induction already rules it out unless every older
coefficient is zero too. Pure internal cancellations are allowed.

The total formal helper population is M=O(L0^2). There are at most
(2M+2)^ell candidate equations. At each selected early digit the
number of admissible unit coefficients is at least B^s/2; a large
fixed C makes this exceed the forbidden count. Thus this is again
an explicit lexicographic input-independent selection. No actual
kernel, parent, or boundary is removed from the word.

The reserved whole-kernel bill is O(N ell L0 log(2+L0)), using the
same DA logarithmic scale integration as in the selected-helper note.
With the displayed ell it is O(N L0^2/log^2(2+L0)), below the target
paid O(N L0^2/log(2+L0)). Finite small N is absorbed by a fixed
fallback. The relation property concerns unpaid support only.

## PD2. Every powers-of-two distance graph has entropy density

For any finite A subset of the integers, |A|=q, let E2(A) count
unordered pairs whose difference is a positive power of two. Then

    E2(A)<=q log_2 q.                                 PD2

At 2-adic level a, split every occupied congruence class modulo 2^a
into its two children modulo 2^(a+1), of sizes n0,n1. Edges of
difference 2^a inside that parent join its different children and
each endpoint has degree at most two at that one difference. Their
number is at most 2 min(n0,n1), which is at most

    (n0+n1) H_2(n0/(n0+n1)).

Summing these entropy drops over the congruence refinement tree
telescopes to q log_2 q. Distinct integers eventually separate, even
if their absolute magnitudes and common 2-adic valuations are huge.

For the FINITE multiplier set H_m={2^a3^b<m}, split by b, then
by the residue class of each vertex modulo3^b. After translating
and scaling such a part by 3^b, it is a powers-of-two graph.
Consequently any q-set in the one-core helper graph has

    e_m(A)<=C (1+log m) q log(2q).                     PD3

This bound deliberately keeps log m. It does not assert q log^2 q
uniformly for the infinite {2,3}-smooth distance set.

## PD3. Short physical components lift into independent core axes

Suppose all signed relations of length <=ell in the actual unpaid
helper gaps h g_i have zero net multiplier in EVERY core. Take a
connected vertex set A in the physical graph with q<=ell/2 vertices.
Choose a spanning tree and root. Give each tree edge h g_i the
coordinate increment +/-h e_i, and define z(v) by its tree path.

For any additional physical edge, its edge plus the tree path makes
a closed walk of length at most 2q-1. Its physical sum is zero, so
the selected relation property says its coordinate sum is zero.
Therefore EVERY edge of A becomes an edge in exactly one coordinate
of the Cartesian product of the separate core smooth-helper graphs.
The map is injective, since physical position is root+sum_i g_i z_i.
Disconnected sets lift component by component. No bound on the
number of cores, the sizes of g_i, or the coordinates is used.

## PD4. Product density tensorizes without a factor for core count

Let X be uniform on the q lifted vertices. For a fixed core i and
fixed other coordinates, the fiber has some size f. By PD3 its
number of i-edges is at most C(1+log m_*) f log(2f), where m_* is
the largest multiplier cutoff among all unpaid cores. Singleton
fibers have zero edges, so log(2f) can be replaced by C log f.
After averaging over fibers and summing coordinates,

    e(A)/q <= C(1+log m_*) sum_i H(X_i | X_-i)
            <= C(1+log m_*) H(X)
            =  C(1+log m_*) log q.                    PD4

The entropy inequality follows by ordering coordinates and noting
H(X_i|X_-i)<=H(X_i|X_1,...,X_(i-1)). Thus every actual unpaid
physical set with at most ell/2 vertices satisfies

    e(A)<=C |A| (1+log m_*) log(2|A|).                PD5

For DA, m_*<=L0^C and hence 1+log m_*=O(log(2+L0)). This replaces
the codegree-only |A|^(3/2) density in the stated finite range by a
polylogarithmic density. Within-core cancellations have all been
kept: product lifting removes only genuinely mixed relations.

The subsequent proved logarithmic-radius partition argument in
scratch-root-oct19-log-radius-product-density.md strengthens the
valid range from |A|<=ell/2 to C log(2|A|)<=ell. It retains at least
half the physical induced edges in clusters of strong radius
O(log |A|), so the spanning-tree consistency cycles remain short
even when a cluster has exponentially many vertices. Thus PD5 and
the cache density below are available up to |A|<=exp(c ell).

## PD5. Actual-history scope and the remaining payment

Every unpaid interior pass is matching and its gap is executed only
once: distinct unpaid cores cannot share a gap by the length-two
relation condition, and each multiplier occurs once in its kernel.
Thus unpaid physical edges have actual multiplicity at most one.
All paid boundary, anchor, and terminal actions remain real cache
edits whenever they cross a chosen numeric block. PD5 is therefore
available to the existing moving-cache epoch argument on cache
populations A with C log(2A)<=ell, using the radius extension above.
Its cache density factor is

    O(log(2+L0) log(2A)),

instead of O(sqrt A). This does not delete paid edits or larger-span
unpaid edits from the history. Multiplying every paid action by that
factor would in general exceed the desired final budget; no such
unpaid hook absorption is claimed here. In particular PD5 by itself
does not pay the giant mixed large-span component. The exact whole
word remainder from the selected-helper note remains necessary.

Fresh scratch_joint_acquisition_oct19b_product_density_check.py tests
384 arbitrary powers-two vertex sets (including exponentially spread
stars), 320 finite-helper Cartesian sets, and 3,929 actual physical
lifted edges. It checks the entropy inequalities, coordinate recovery
from physical spanning-tree paths, and every non-tree consistency.
The run completed with exit code zero. These are finite checks of the
stated lemmas, not a final asymptotic Shellsort verification.

## PD6. One global actual weighted cache ledger

Here is an explicit full-history currency supplied by the density.
Let U be ALL actual unpaid matching successes and H all other actual
successes, including nonmatching boundaries and reserved kernels.
For any integer A>=2 with C log(4A)<=ell put

    f(A)=(1+log m_*) log(2A),
    Q_A=sum_(ALL actual successes) min(delta/A,1).

Then the SAME complete actual history satisfies

    U<=C f(A) [N+Q_A].                               PD6

Partition ORIGINAL numeric ranks into intervals of A under one
uniform shift. An interval's actual physical cache changes only at a
success crossing that interval. If it contains a keys, split its
trajectory into epochs of a cache edits. Each epoch visits at most
2a physical sites. Unpaid internal edges are used once, so the
radius-extended PD5 gives at most C f(A) a such edges per epoch.
Summing gives C f(A) times initial a plus its actual edits. Across
all intervals the initial a sums to N; crossing events give two
edits. A success of ORIGINAL span delta crosses the shifted numeric
partition with probability exactly min(delta/A,1), including the
truncated end intervals. Add the unpaid crossing successes themselves
and average, proving PD6. Paid successes are never erased before
forming Q_A, even if their physical edge is repeatedly used.

For a selected span cutoff D<A, write U_small=U_(delta<=D). The
same proof, retaining all other events as edits, gives

    U_small <= C f(A) [N+(D/A) U_small
                 +sum_(paid OR (unpaid AND delta>D)) min(delta/A,1)].

Taking A>=C' D f(A) absorbs the displayed self term. This replaces
the old sqrt(A) cache factor by log m_* log A over the stated
growing range, and keeps WEIGHTED actual paid hooks rather than
automatically charging their full count. It does not assert that
the remaining weighted hooks are bounded by N. At top DA scales
the available relation range is still much smaller than the entire
hard physical displacement range, so PD6 alone is not a final fee.
