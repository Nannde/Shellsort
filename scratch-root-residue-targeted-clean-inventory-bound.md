# A deterministic residue choice controls the stronger inventory at every N

2026-10-14. Root works alone after section349. This is a positive repair
of that necessary-inventory obstruction at the SAME scan order. It is not
a proof of low actual cost, not an exclusion of all other high-fee sources,
and not the final optimum. No Lean verification or priority claim.

Use the balanced K,R,B=2^K of section347 and the identical backbone/band/
cell layout. In a cell [lo,hi), select the smallest g>=lo with g=1 mod B
if it is below hi; otherwise select lo. Filter illegal gaps, descending
deduplicate and finish with1. The independent deterministic constructor is
scratch-root-residue-targeted-balanced-candidate.py; frozen constructors
remain unchanged. This is input independent for every N>=2.

Let P be its actual pass count. Section347's all-cell-choice count proof
still gives P=Theta((H/log H)^2) and scans=Theta(N(H/log H)^2). Define C*_d
using section349's COMPLETE actual old-prefix directed-residue condition.
For every eligible power of two d and every N,

    d |C*_d|<=3P.

This is a necessary LOWER inventory bounded above, not maxW<=3NP.

## A real extra with the required residue exists in every large legal band

For K>=2, B>=4. If a sampled dyadic band [M/2,M) has M/2>=B, it contains
an integer 1 mod B. The cell containing such an integer chooses an integer
of that residue, even if the other cells are narrower than B. Both backbone
gaps in this band, M/2 and M-1, have residues0 and-1 mod B, respectively.
Therefore at least ONE chosen g=1 mod B is a genuine EXTRA. If the whole
band lies below N, this is a legal old gap, not a truncated candidate.

For an eligible anchor m=2^b and d=2^a, let j=H-b. Eligibility gives
j>=a+3. Its nearest STRICTLY older burst has distance delta in1,...,K,
scale M=2^delta m, and index j-delta>=0 whenever delta<=a; for d>=B we
also have j>=K+3. Only the exclusion cases below need this older burst.

## No residue-silent clean anchors at any period d>=B

Here m>=d>=B and the nearest burst has delta<=K. Its scale obeys

    M<=Bm<=dm<=N/8.

Thus it is fully legal and has the genuine extra g=1 mod B described above.
Since d is a multiple of B, r_d(g)=(-g) mod d is congruent to B-1 mod B,
so r_d(g)>=B-1. For B>=4 and m>=B,

    Bm<=2(m-1)(B-1).

Consequently g<M<=2(m-1)r_d(g), violating C*_d admission. Hence

    C*_d is EMPTY for all d>=B, when K>=2.

This pays attention to legality and directed residues; an occupied physical
band alone did not prove this assertion in the aligned bad family.

## Small periods have only a bounded number of surviving phases

For d<B, d=2^a with 1<=a<K, first consider anchors m>=B. If delta<=a,
the older burst is fully legal because M<=dm<=N/8, and contains an extra
g=1 mod B. Because d divides B, r_d(g)=d-1.

For d>=4,

    g<M<=dm<=2(m-1)(d-1),

so m is not in C*_d. For d=2 the only such delta is1, M=2m; a gap
1 mod B below the dyadic multiple M is at most M-B+1<=2m-3<2(m-1),
again excluding m. Therefore a large anchor can survive only if delta>a.
There are at most R=ceil(H/K) phase groups, each with K-a surviving phases.
The anchors m<B contribute at most another K-a dyadic values. Thus

    |C*_(2^a)|<=(R+1)(K-a)_+, for K>=2.

Set t=K-a>=1. The elementary t<=2^(t-1) gives

    d |C*_d| <= B(R+1)t/2^t <=B(R+1)/2.

No summation of different d sources or independence assumption is used.

## Actual pass count and small lengths

For H>=64, section347's legal-band counting proof yields P>=RB/4;
also R>=B>=16. Therefore

    max_d d|C*_d|<=B(R+1)/2<=(17/8)P<3P.

For K=2 (H8..23), the bound is2(R+1)<=H+4<=2H-2<=P.
For K=3 (H24..63), it is4(R+1)<=4H/3+8<=2H-2<=P.
For H<=7, nonempty eligibility requires N>=32, d<=4 and gives at most
weighted inventory6, while P>=2H-2>=8. Smaller lengths have no eligible
period. This proves the displayed all-N bound, without a finite-seed fit.

## Scope of the positive repair

This deterministic schedule shares the target scans and now analytically
controls the STRONGER directed inventory, whereas the aligned schedule
with the same cell counts can have a polynomial same-input lower. The
new word therefore repairs a real arithmetic deficiency that band counts
alone did not address. Actual connector fees, other source geometries,
other divisor atoms, and the all-input interior/block budget remain unpaid.
A fixed residue preference is not a mixing or cost theorem. No conclusion
about optimality or the unrestricted move/comparison gap follows yet.
