# Hall birth count is a permanent linear bank

2026-10-19. This is an actual-update theorem for a fixed-role complete
Ferrers comparator host. It does not assert that this bank alone pays
every ordinary move, a favorable joint generator for U+C B, or a new
whole Shellsort bound. No registered or frozen artifact is changed.

Let the source and sink slots be L_p,R_j, p,j=0,...,q-1, with distinct
keys and available comparisons p<=j. A successful gate exchanges
A=L_p>B=R_j. Sources only decrease and sinks only increase. Vertical
order L_i<R_i is allowed but is not needed for the statements below.

At numeric cut v put

    c_k(v)=#{p<=k:L_p>=v}+#{j>k:R_j<v},  -1<=k<q,
    nu(v)=min_k c_k(v).

This is the maximum matching rank of the threshold inverse graph.
On crossing a source atom nu changes by 0 or -1; on crossing a sink
atom it changes by 0 or +1. It starts and ends at zero. Define

    B_Hall = sum_numeric_atoms a [nu(a+)-nu(a)]_+.

Thus 0<=B_Hall<=q. Its name refers to upward jumps of this one common
numeric matching-rank walk, rather than to maximum matching of the
entire ordinary inversion graph.

## HB1. Both extreme physical minimum cuts move right

Let J_min(v),J_max(v) be the leftmost and rightmost minimizers of c_k(v).
Both are nondecreasing in v. Crossing a source removes one on a physical
suffix. Crossing a sink adds one on a physical prefix, equivalently a
uniform addition followed by a suffix removal. Under a suffix removal
no old candidate to the left of an extreme minimizer gains relative
to that minimizer. If the old minimizer is in the suffix it strictly
improves against every earlier outside candidate; otherwise the new
extreme is either unchanged or to its right. This proves both claims.

A source atom A=L_p is a death exactly when J_max(A)>=p. A sink atom
B=R_j is a birth exactly when J_max(B)<j. The latter test uses the cut
BEFORE crossing B; if there is any old minimizer at k>=j, that minimum
is unchanged and all k<j rise, so no birth occurs.

Every actual inverse gate has at least one of these two essential own
endpoints. Indeed, if sink B is not a birth, immediately after crossing
B ALL minimizers lie at k>=j: the old minimum on that suffix stays put,
whereas every prefix candidate rises. HB1 then forces J_max(A)>=j>=p,
so source A is a death. This is also the common Hall-field vertex-cover
property of the essential endpoint set.

## HB2. Single crossing proves the second-unit set is one interval

For any physical cuts h<k,

    c_h(v)-c_k(v)
       = #{h<a<=k:L_a<v}+#{h<a<=k:R_a<v}-(k-h).

Thus the difference is nondecreasing in numeric v. Divide the physical
cuts into A_left={k<p}, I_inner={p<=k<j}, and D_right={k>=j}.
If p=j the inner set is empty and no second unit occurs. Otherwise
write their respective lower envelopes as m_left,m_inner,m_right.
Single crossing gives

    m_left(v)-m_inner(v) nondecreasing,
    m_right(v)-m_inner(v) nonincreasing.

For example at v1<v2 choose a left minimizer at v2 and an inner
minimizer at v1. At v2 their difference is at most the envelope
difference there; at v1 it is at least the envelope difference there.
The pairwise single-crossing inequality links these two differences.
The right-envelope argument is reflected. Empty outside blocks can
be treated as envelope +infinity.

An inner physical cut is a global minimum exactly when BOTH displayed
envelope differences are nonnegative. Their conjunction is an interval
of numeric cuts. This proof does not require the physical minimum set
at an individual numeric cut to be contiguous.

## HB3. One successful gate subtracts two nested numeric intervals

For the actual gate (p,j), let I=(B,A]. At every v in I,

    c'_k(v)=c_k(v)-1-1_(p<=k<j).

Outside I the threshold graph is unchanged. Consequently nu-nu' equals
one on I, plus a second unit exactly when SOME old physical minimizer
lies in [p,j). By HB2 its set of numeric cuts is one interval, possibly
empty. Write J for its intersection with I. Then exactly

    nu'(v)=nu(v)-1_I(v)-1_J(v),       J subset I.             HB2

The weaker condition J_max(v)>=p and J_min(v)<j is NECESSARY but need
not be sufficient: a physical minimum
set can skip the inner block. The definition of J used in the exact
formula is actual minimum-set intersection, whose numeric interval
property follows from HB2's envelope argument, not from this weaker
extreme-minimizer test.

## HB4. Every actual successful gate weakly decreases birth count

If the second-unit interval J is empty, subtracting 1_I changes the
upward variation by

    1 - birth(B) - death(A) <= 0,

using HB1. If J is nonempty, BOTH own endpoints are essential. The
source conclusion follows from some old minimum >=p at a cut <=A and
HB1. If sink B were nonessential, the argument of HB1 would place all
minima >=j immediately after B and forever thereafter, contradicting
an old minimum in [p,j). Thus subtracting 1_I first loses exactly one
birth. Subtracting one further interval can increase upward variation
by at most one: only its right boundary can create a new upward step.
Hence the two updates together cannot increase B_Hall. Subtracting
an interval changes upward variation by at most one in either
direction. The outer interval's variation change is zero or minus
one. Consequently the integer drop is in {0,1,2}.

The mincut-envelope repair in HB2 was independently supplied by root
and transport, after an earlier draft explicitly isolated the flawed
extreme-minimizer shortcut. There is no remaining contiguity premise.

An actual simultaneous matching has disjoint endpoints, so its
successful gates may be applied sequentially with unchanged successes
and output. Therefore

    0 <= B_Hall(entry)-B_Hall(after actual matching) <=2 W_matching.

In particular B_Hall is a PERMANENT O(q) reserve across any whole
fixed-role bank history. A move with zero birth drop still needs a
record/competition payment, for example via U. The theorem does not
discard U's remote degree deletion or capacity regeneration.

## HB5. Essential endpoints form a small cover, not a free unit payer

The sink births together with source deaths cover every ordinary
inverse edge by HB1, so the ordinary inverse graph admits a vertex
cover of size exactly 2 B_Hall (or fewer after deleting isolates).
This does not identify B_Hall with the maximum ordinary matching
rank: root has already supplied a q4 example with B_Hall=1 and
ordinary matching rank two. Nor does this cover imply that every
ordinary move drops B_Hall; same-side updates can retain the number
of Hall excursions while transporting their endpoints.

## HB6. The useful degree bound is for NONessential endpoints

If source A=L_p is not a death, J_max(A)<p. Choose any minimum cut
k<p. Its future-low count contains every source-p neighbor, so

    d_p(A)<=D_k(A)<=c_k(A)=nu(A).

If sink B=R_j is not a birth, there is an old minimum cut k>=j.
Its prefix-high count contains every sink-j neighbor. Since a
nonbirth leaves the rank unchanged across B,

    e_j(B+)<=P_k(B)<=nu(B)=nu(B+).

Thus both NONessential endpoint Hall fees are at most log 2. This
is the opposite of the withdrawn assertion about essential endpoints,
and does not bound a star center's degree by one. Hall's logarithmic
tails reside only on the essential birth/death tokens.

When exactly one own endpoint of an actual gate is essential, J in
HB3 is empty (nonempty J would force both essential). If only sink B
is essential, subtracting the outer interval moves its birth from B
to A and keeps every other birth/death atom fixed: the token stays
at the same sink slot j. The source is nonessential before and after.
If only source A is essential, its death moves from A to B at the
same source slot p, and the sink remains nonessential. Both-essential
gates are the only ones that can transfer essential labels to remote
physical endpoints through the second interval.

These facts do not make one-essential gates individually profitable
for U: remote capacities at other numeric cuts can still shrink.
They identify where the large record tail and remote relabeling
actually live in a future combined service analysis.

Fresh literal HB checker: all 2,520 vertically held q4 entries plus
60 random q8/16/32 entries; 2,906 actual inverse gates, including 80
with a nonempty second interval. Every exact rank deficit, interval
contiguity, and integer birth drop in {0,1,2} passed. The all-size
proof above, rather than this finite check, supports the theorem.
