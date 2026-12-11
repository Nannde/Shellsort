# A prefix-fixed tent rejects the residue-targeted candidate

2026-10-14. Root works alone after section352. This is an actual finite
same-input full-word lower for the deterministic constructor of section350,
on an infinite parameter subsequence. Its necessary inventory proof remains
true, but that constructor cannot meet its scan order. No Lean verification
or priority claim. The older FIXED-SEED balanced constructor is different
and remains unexcluded by this theorem; unrestricted optimality remains open.

## Parameters and all actual earlier gaps

For every K>=4 let B=2^K, H=KB and N=2^H. These are exactly section350's
parameters: K is the largest k with k2^k<=H and R=H/K=B. Set

    b=H/2-2K=K(B/2-2), m=2^b, d=m/2, q=m-1=2d-1.

The index H-b is a multiple of K, so q is the negative backbone anchor
IMMEDIATELY BEFORE its sampled burst. The closest strictly earlier sampled
band has scale M=Bm. Its cell width is M/(2B)=d and its lower cell endpoints
are (B+t)d. Since d is a multiple of B, the deterministic smallest 1 modB
choice is exactly lo+1. Every older sampled band has width a power-of-two
multiple of d, with the same property. Thus EVERY old sampled gap is

    g=1 mod d, (g-1)/d>=B.

All old positive backbone gaps are multiples of d. All old negative
backbone gaps have residue -1 mod d, and the smallest is 2m-1=4d-1,
so floor((g-1)/d)>=3. Include the current positive anchor m itself.
Legality filtering of the top band only removes gaps; it does not create
other residues. No previously executed connector is omitted.

## One genuine source fixed by this entire old prefix

For 0<=r<d put

    F_r=min(3r, B(d-r)), S=sum_r F_r, v_r=d F_r-S,
    X_i=i+v_(i mod d) on Z.

All offsets share one residue mod d and have sum0, so X is an integer-Z
bijection. This is a tent, not the centered constant-slope ramp excluded
by sections350/352. Its original displacement is bounded by

    V<=Vbar=3d^2.

The two directed differences satisfy

    F_r-F_(r-1 mod d)<=3,
    F_r-F_(r+1 mod d)<=B.

Using section332's exact common-residue admission condition
F_r-F_(r+g mod d)<=floor((g-1)/d), ALL old gaps are sorted: the positive
backbone has residue0, the negative backbone has cost at least3 in the
-1 direction, and every sampled connector has cost at leastB in the +1
direction. Every old pass is truly inert, also on the finite restriction.
The same source reaches the target unchanged. Prefix comparisons are still
paid as scans; their zero move fees are not a reason to remove passes.

## Protected inversions at the real target

For r in 0,...,d/2 and each t in1,...,r, follow the q-chain to physical
site r+tq, whose residue is r-t without wrap. Since B>=16, both residues
are in the linear part F_s=3s. The original numerical key difference is

    X_r-X_(r+tq)=3dt-t(2d-1)=(d+1)t>0.

These are d(d+2)/8>=d^2/8 DIFFERENT q-chain inversion pairs per period.
Their numerical spans are at most(d+1)d/2<=d^2<=Vbar. The numerical
residue map is a common shift, so every physical root residue corresponds
to exactly one numerical key residue.

Here d^2=N/(4B^4), so N>=24d^2 and Vbar<=N/8. Select larger numerical
keys in [2Vbar,N-Vbar). The interval contains at least N/(2d) roots of each
residue (floor((N-3Vbar)/d)>=N/(2d)); all their smaller partners remain in
the protected core [Vbar,N-Vbar). Section345's all-time core theorem thus
transfers these inversion pairs to the ONE actual finite restriction at
the target. In fact the whole earlier finite prefix is inert directly.
Rank-compress once to a permutation of N distinct ranks. We obtain

    W_q>=Nd/16=N^(3/2)/(32B^2),
    W_whole>=W_q, C_whole>=W_whole.

All later passes retain their actual fees, which can only increase these
totals. The standard insertion count is the pre-pass chain inversion count;
no alternative algorithm's comparison count is substituted.

The actual scan sum is <=NP<=NH^2, so

    W_whole/scans >=sqrt(N)/(32B^2 H^2) -> infinity as K->infinity.

This infinite subsequence alone excludes any all-N O(scan) worst-case bound
for section350's specified deterministic constructor. Since B=H/K, its
subsequence move/comparison lower has order

    Omega(N^(3/2) (log log N/log N)^2).

The scan order remains Theta(N(log N/log log N)^2). This is a rigorous
candidate rejection, not a matching lower for all legal gap words.

## Consequence for the potential search

Section350's dyadic directed-ramp necessary inventory stays proved. Section352
also stays proved. The missing geometry is real: a nonlinear tent with two
allowed slopes can retain a large reserve despite satisfying those ramp
conditions. Always choosing one residue repairs one counterfamily while
making old connector directions degenerate. A viable positive argument must
pay the full prefix difference-constraint cone, not only slopes or bands.
This does not reject the frozen pseudorandom balanced word, whose old
residues need not collapse to these two directions.
