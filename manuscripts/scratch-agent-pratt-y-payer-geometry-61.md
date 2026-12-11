# Pratt Y payer: local retirement density, logarithmic transport, and the remaining entry gap

2026-10-10. Independent research note; main manuscript unchanged.
This develops the geometry of the fixed-scale bin balance and compresses
one part of its global payer. No Omega(B log B) or o(B log^2 B) theorem
for the complete canonical Pratt same-band term Y is obtained.

## What the bin quantity U_H/H measures exactly

For a same-band swap a>b at i<j=i+g, with H<=g<2H, the fixed-scale
formula from `scratch-agent-fixedscale-sameband-payment-61.md` reduces to

\[
 \delta_H=1+\#\{k:b<x_k<a,\quad
                k\in(i-H,j-H]\ \cup\ [i+H,j+H)\}.
\tag{YG1}
\]

The two shifted strips each have length g. They are disjoint because
g<2H. The endpoints i and j are automatically excluded by the middle-rank
condition. Outside rank-intermediate tokens within H of an endpoint
cross the physical threshold; inside intermediate tokens contribute only
if their distance to one endpoint is >=H. Tokens in the central interval
or farther outside do not contribute. Consequently

\[
 1\le\delta_H\le\min(a-b,2g-1),
\tag{YG2}
\]

and, for the disjoint bins from the preceding note,

\[
 \sum_H\frac{U_H}{H}
 =\sum_{\text{same-band swaps }s}
     \frac{1+\text{middle-rank mass in its two strips}}{H(g_s)}.
\tag{YG3}
\]

Here H(g) is the largest power of two not exceeding g. This is a local
rank-density retirement statistic, not the full rank-span variation.
For rank-adjacent swaps the summand is exactly 1/H(g), even though each
swap costs one. For a large rank span, most intermediate ranks may lie
outside both strips. Thus neither a large same-band cost nor a large
linear-span potential drop automatically gives a large (YG3).

## A binary-valuation basis gives sharper Pratt locality

Fix target h and assume 3h<B. Put a=floor(log_2 h)+1 and q=2^a>h.
For v=0,...,a-1 choose c_v=2^v3^(b_v) to be the smallest such number
strictly greater than h. Then

\[
 h<c_v\le3h<B,\qquad\nu_2(c_v)=v,
 \qquad q\le2h<B.
\tag{YG4}
\]

Every q and c_v is a legal full-Pratt gap executed before h. The map

\[
 \{0,1\}^a\longrightarrow\mathbb Z/q\mathbb Z,
 \quad\epsilon\longmapsto\sum_v\epsilon_v c_v\pmod q
\tag{YG5}
\]

is bijective. At the smallest index where two bit vectors differ, their
sum difference has precisely that 2-adic valuation, so cannot be zero
modulo q. There are q vectors and q residues. Equivalently, match the
residue bits successively using one coin at each exact valuation.

Write M=sum_v c_v<=3ha. The constructed residue representatives all
belong to S_before(h), have maximum at most M, and average M/2. The
Apéry representative in each residue is no larger than this constructed
one. Therefore

\[
 \boxed{c(S_{\rm before}(h))\le M-q+1=O(h\log h),}
\qquad
 \boxed{\operatorname{genus}(S_{\rm before}(h))
          \le\frac{M-q+1}{2}.}
\tag{YG6}
\]

For the conductor bound, every u>=M-q+1 lies above the constructed
representative of its residue by a nonnegative multiple of q. For the
genus bound, use sum_r w_r/q-(q-1)/2 and the representative average.
When 3h>=B, O(h(1+log h)) locality exceeds the block length and is simply
the trivial truncated bound. This handles the finite top boundary rather
than pretending the valuation basis was executed outside its legal range.

All actual rank pairs at physical distance in S_before(h) are sorted,
by gap preservation and semigroup closure. Hence before target h every
inversion has span O(h log h). If a>b is swapped at positions i<j=i+h,
every intermediate rank b<c<a lies in the physical window

    j-c(S_before)<position(c)<i+c(S_before).

Thus its rank span is O(h log h), rather than the coarse O(h^2) from one
coprime two-generator pair. This still leaves an O(log h) ratio between
the available window and the strips of (YG1). Prefix sortedness alone
does not enforce a positive fraction of intermediate-rank mass inside
those strips.

The same basis also localizes an original birth band. A newly born
endpoint at gap h is a hole of S_before(h), so it lies below its
conductor. The band has at most h tokens because each Pratt Green pair
has lag one. Immediately after the birth pass all its new tokens have
shifted physically right by h, preserving their relative order. On every
later Pratt pass each token moves at most once, because the inversion
edges form a matching. Its total later travel is at most

\[
 \sum_{2^r3^s<h}2^r3^s=O(h\log h).
\tag{YG7}
\]

Therefore each original birth band remains in a physical suffix of
length O(h log h) throughout its entire later trajectory. For a large
birth gap this suffix can be the whole block; the statement does not say
that older bands become fixed outside the current smaller-gap birth zone.

## A global dyadic kernel compresses outside transport to logarithmic cost

Define one static bounded potential

\[
 P(x)=\sum_{r\ge0}2^{-r}Q_{2^r}(x)
     =\sum_{\text{same-band inversions}}\phi(\text{span}),
\quad
 \phi(s)=2-2^{-\lfloor\log_2s\rfloor}\in[1,2).
\tag{YG8}
\]

All same-band drops of every Q_H are nonnegative. Hence

\[
 \sum_H\frac{U_H}{H}
 \le\sum_{\text{same swaps}}[P(x)-P(x')]
 =\sum_{\text{cross swaps}}\Delta P-P_{\rm final}.
\tag{YG9}
\]

Also each same-band swap drops P by at least phi(g)>=1, so the right
side is an upper payer for the full number of same-band swaps. Canonical
P_initial=0 was used. This is a majorization, not an equivalence between
the bin flux and P variation. An adjacent-rank swap at a large physical
gap contributes only 1/H(g) to (YG3), while its P drop is phi(g) close to 2.

For a cross swap of gap g, let E_s be its first-entry count from §139.1.
New entries add less than 2E_s to P. Existing outward transports add
phi(t+g)-phi(t), where t is their old span. For each endpoint and each
physical t there is at most one possible other token. Therefore its
positive outside contribution is at most

\[
 T(g)=\sum_{t\ge1}[\phi(t+g)-\phi(t)]
     =\sum_{\substack{H\ge2\\H\text{ dyadic}}}
           \frac{\min(g,H-1)}{H}
     =\sum_{t=1}^{g}2^{-\lfloor\log_2t\rfloor}
     \le\lfloor\log_2g\rfloor+1.
\tag{YG10}
\]

The middle equality follows by telescoping the first sum: phi tends to
2, so it equals 2g-sum_{t=1}^g phi(t). Each complete dyadic t-block
contributes exactly one to the resulting inverse-kernel sum. There are
only two outward endpoint directions. Interior
old deaths and inward transports are negative and can be retained for a
sharper signed payer. Thus

\[
 \boxed{\Delta P\le2E_s+2\lfloor\log_2g\rfloor+2.}
\tag{YG11}
\]

The outside-transport part is now O(log g) per cross swap, independent
of the current number of same-band inversions. It no longer pays a g
factor. In full Pratt, the cross count is B-1+sum X. What remains in this
upper is the span-weighted entry/death ledger. Dropping its negative
terms returns the raw entry count A=sum E_s, and does not improve the
already-known stronger unweighted bound sum Y<=A. Thus (YG11) isolates
a compressible transport contribution, but is not by itself a new Y upper.

## The cheap inverse kernel loses the internal unit payment

The complementary kernel

\[
 J(x)=2Q_1(x)-P(x)
     =\sum_{\text{same-band inversions}}2^{-\lfloor\log_2(\text{span})\rfloor}
\tag{YG12}
\]

assigns a new entry at span t a weight between 1/t and 2/t. Its inside
births and deaths have total absolute contribution at most
4 times the harmonic sum through g-1. Outside transports cost at most
2T(g). Consequently every cross event satisfies

\[
 |\Delta J|\le4\sum_{t=1}^{g-1}\frac1t+2T(g)=O(\log(g+1)).
\tag{YG13}
\]

This gives a polylogarithmic payer for the **signed** internal J variation.
It does not count internal swaps: the exact f-drop formula now has
negative outside terms because the kernel is decreasing. Those terms
represent an intermediate rank moving closer to a swapped endpoint.
The own-pair payment is only about 1/g and may be outweighed entirely.

This obstruction occurs on complete canonical Pratt input: for B=64,
gap 9 swaps same-band ranks (10,8) at positions (2,11), with the sole
intermediate rank 9 at position 1. Its J drop is

    J(9)+J(10)-J(1)=1/8+1/8-1=-3/4.

Thus the cheap cross input of (YG13) is accompanied by internal regeneration,
not a monotone unit retirement. The example diagnoses this new kernel;
it is not an asymptotic counterexample to a different global Y estimate.

## The precise remaining payer gap

The derivations separate the missing information into three requirements:

1. Locality: full Pratt supplies O(h log h) inversion/rank windows, but the
   bin statistic samples O(h) strips. A density or stopping-time statement
   for actual canonical intermediate ranks is still needed for an
   Omega(B log B) lower through sum U_H/H.
2. Transport: the normalized dyadic kernel compresses outward transport
   to O(log g) per cross swap. The remaining same-band entry mass and its
   signed bulk deaths are not bounded by that compression.
3. Fine scale: inverse physical-span weights make births and transport
   cheap, but regenerate under same-band swaps. A proposed upper using
   them must pay that internal negative variation or couple it to a
   separate rank-interval/death budget.

No fixed monotone span kernel with at least one unit own-pair payment at
every gap can assign less than one unit to a newborn inversion at any
span: its required f(g)>=1 applies at every positive integer g. Therefore
such a kernel cannot automatically turn a cross event's many entries into
a logarithmic input. Avoiding the raw entry inventory requires canonical
geometric structure, signed cancellations, or a justified nonmonotone
regeneration budget beyond this scalar kernel class.

The valuation basis and transport compression are proved structural
facts. The global entry/death/density payer remains unclosed; no claimed
rate of sum Y follows from the finite checks or these identities.
