# Mixed-rank returns: a paid two-step compression in the actual Gray history

2026-10-27. Solo continuation of CT1 / BRN3 / UG / UR / PR.
Unregistered; not Lean verified. The argument below is elementary and
all-parameter. Finite replay checks implementation, not the quantifiers.

## Recovered research stage and remaining obligation

The user identified the conversation sentence beginning "单靠三位置次序还不能
支付混合历史中的再生". In the local conversation JSONL it is assistant message
line 54087, timestamp 2026-10-26T16:47:10.355Z (00:47:10 on October 27 local).
The preceding mathematical frontier was CT1 whole-word billing, BRN3's
shared historical bottleneck budget, and UG's adjacent-rank birth history.
The missing work was mixed-history regeneration and stretching, not another
local cleanup theorem or an abstract closure operation with unpaid passes.

Later UR/PR results are retained: PR9 transfers unit traffic to actual
nonunit traffic M for its stated word. RC1 also proves that the specific
large-width PR9 word has an expensive smooth prefix. Its M cannot be
declared O(N log N). The current note therefore develops an actual-history
mixed-rank mechanism. It does not revive that excluded upper-bound target.

## MX1. A general forced-successor lemma

Suppose an actual matching g-pass exchanges original numeric ranks A>b
at sites i<j=i+g. Set delta=A-b. After the complete pass the same keys
are at j and i, respectively. Suppose its actual output y is D-sorted,
and the next actual pass has gap h=g-mD>0, with m a positive integer.
Suppose also that this h-pass is matching. If delta<m, then BOTH edges

    (i,i+h), (j-h,j)

are inverted in y. Indeed y_i=b, y_j=A, and D-order plus distinct
integer ranks gives

    y_(i+h)=y_(j-mD) <= A-m < b,
    y_(j-h)=y_(i+mD) >= b+m > A.

All these sites lie in [i,j], so no boundary extension is being used.
These are disjoint edges: if their interior endpoints coincided the
two displayed bounds would contradict one another. Since the h-pass
is matching, both edges are actually exchanged, once each. Each successor
event has numeric span at least m-delta. The endpoint roles reverse:
b is now the larger key in its successor, and A is the smaller key.

This proves a statement about executed events and identities. It does
not replace a complete insertion pass with selected comparator gates.
Neither the initial D-order nor the matching premises are free.

## MX2. Exact compression at consecutive actual quotient records

In the compiled Gray band [H,BH), take a nonzero residue r of even
popcount and a successful original record request

    g=qH+r, q>=2 a power of two, 0<r<H.

GR1 supplies genuine H-order. GR2 and the contiguous residue block show
that the next retained request is exactly h=(q/2)H+r. There are no
exceptional helpers in this residue block: an exceptional original
3*2^v either has zero H-residue or one-bit H-residue. Omitted original
requests and their helpers have zero moves on the same history.
Both retained requests are matching by the actual TG compilation.

Apply MX1 with D=H and m=q/2. A source event of span delta<q/2 forces
two successors of spans at least q/2-delta. At the end of h the original
pair is at EXACT sites

    pos(A)=i+(q/2)H,
    pos(b)=i+(q/2)H+r.

Thus the same pair really is inverted again, but its physical separation
is now exactly r<H. This is a two-step compression of its regeneration,
including both nonunit successors and all actual intermediate state.
It is not a schedule rewrite, a freely chosen band input, or an assumed
monotone reduction of every possible return distance.

## MX3. This compressed inversion cannot stretch within its valuation block

Let v=v2(r). At every remaining pass s of that valuation block, r+s
has higher valuation and is >=H. That gap order is genuinely held.
Suppose A>b still occupies the compressed inverted sites p<p+r.

If A moved left by s, its partner would exceed A, contradicting the
retained order from that partner's site to the site of b, distance s+r.
If b moved right by s, its partner would be below b, contradicting the
retained order from A's site to that partner, also distance s+r.
These arguments also apply if a potential partner site is absent:
then the proposed move cannot occur.

Only inward motion remains possible. Since s>=H>r, ANY inward motion
orders the pair; if both endpoints move inward it is still ordered.
Therefore, for the lifetime of this compressed inversion episode within
the block, its two endpoints are frozen. It cannot be directly serviced
again at any s>=H. A death followed by a later new birth is a different
episode. Lower-valuation blocks may also move or regenerate the pair.
Those possibilities are explicitly not excluded by MX3.

No adjacent-numeric-rank hypothesis was used in MX1--3. This is the
mixed-rank content that the old three-position discussion lacked.

## MX4. All source packets share the successor costs

Assign each source event in MX2 to its two actual successors, one per
numeric endpoint. A successor event exchanges two keys. Each key
participated in at most one source event in the preceding matching pass.
Thus any successor receives at most TWO source incidences. Each request
is the successor of at most one prior quotient record in its residue
block. Summing over all actual bands does not reset these event identities.

For any chosen set S of source events, if T is its set of successor
events, the exact incidence count gives

    2 |S| <= 2 |T|, hence |S| <= |T|.              MX4a

In particular, call a record event quotient-thin if 4 delta<q. Its
successors at q'=q/2 satisfy

    delta' >= q/2-delta > q/4 > q'/4.

They are quotient-thick. Among original nonzero-residue events, let L
count those with 4 delta>=q. Odd-popcount residues only succeed at q=1,
so they are automatically in L. Every other event has MX2 successors.
Consequently, for this ONE actual complete history,

    W_original_nonzero_residue <= 2 L.            MX4b

This inequality does NOT cover zero-residue acquisition or added helper
passes, and does not say L is already small.

More generally, fix an integer rank threshold d>=1. Source events with
delta<d and q>=4d have successors of span >=d. This remains true with
d=H varying by actual band, because both successors stay in that band.
Hence ALL thin sources delta<H at nonzero records q>=4H are paid, with
load one in the aggregate, by the actual rank-thick events delta'>=H
already present in the CT1 account. This pays a specifically defined
subset of the mixed cyclic remainder; it does not pay it twice for free.

For clarity, partition BRN3's remaining R*_H into zero-residue events,
nonzero low-quotient events q<4H, and nonzero high-quotient events q>=4H.
Let the first two counts be Rzero*_H and Rlow*_H. CT1's thick budget is
NB^2/2 per band. MX4a pays the third class by that budget a SECOND time.
Thus one valid resulting full-history inequality is

    W <= sum_H (Rzero*_H+Rlow*_H)
       + N floor(log2 N) + (N-1) log2 N
       + (N/2)[2B^2 + b ceil(log3 B)] ceil(log_B N),

with the original B-power top convention and b=log2 B. All acquisition
and exception costs remain. This is a smaller explicitly described
remainder, not a new asymptotic order. For small B it can be a weak
tradeoff. The already expensive large-B zero-residue prefix remains.

## Reproducibility and useful nonvacuous sources

New script scratch_root_oct27_mixed_span_successors.py imports only pure
constructors. It does not rerun registered verifiers. It independently
executes complete insertion, checks matching, true H-order, both successor
identities and rank spans, exact compressed positions, per-event load,
and every surviving frozen episode in its actual valuation block.

It checks all permutations of lengths 2 through 7 (5,912 histories),
160 seeded larger histories through N=1024, the 16 saved ordinary Gray
witnesses, and six explicit sources through N=4096: 6,094 histories total.
There are 286,747 actual moves, 2,253 forced source packets, 2,037
quotient-thin sources, 2,010 high-quotient rank-thin sources, 16,899 frozen
continuations and 164 compressed-episode deaths within the same block.

The six sources are not random extrapolations. For N=2^k, k>=7, choose
H=4, B=N/4 and g=N/2+3. Rank-standardize the distinct integers

    x_i=i+g+1 if i is even; x_i=i if i is odd.

The original input is 2-sorted, so all earlier even requests are actual
noops. The first odd request is g, and each of its eligible even-to-odd
edges exchanges consecutive numeric ranks. There are N/4-1 such events.
Their q=N/8>=4H makes the high-quotient charge nonvacuous. MX1--3 then
apply without relying on the finite check. Other passes and their scans
are still executed and paid. This family validates the mechanism, not
an all-input upper for any new schedule.

## Where to continue

The remaining research is global: low-quotient mixed-rank occupation,
new births after episode death or valuation changes, and replacing or
interleaving the expensive completed smooth prefix. An input-independent
construction must pay these jointly on ordinary inputs and retain actual
comparisons/scans. The present compression is an admissible actual-history
tool for that work. The final optimal-complexity goal remains ACTIVE.
