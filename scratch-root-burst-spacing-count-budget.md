# Burst spacing must be paid; a separate balanced candidate

2026-10-14. Unregistered follow-up to§345. The rejected old constructor
is historical and unchanged. This note keeps the full unrestricted goal
open; it does not replace it with a finite candidate test or assert an upper.

## General spacing/count consequence of the same coherent source

Take an integerK>=4, H=ceil(log2N)>=4K, and at mostR>=1 fixed sampled
gaps only everyKth band, keeping the dyadic/m-minus-one descending backbone.
LetB=2^K,d=B/8,J=floor(H/(2K)); the exact SAME proof/source of§345 applies
without settingK=ceil(log2(H+2)). All sample choices remain arbitrary.
The conditionsH>=4K ensure d divides all selectedm_t andJ>=H/(4K).
The numerical-core margin remainsVbar=2^(H-3)<N/4, independent ofK orR.
Hence

    W_word >=NH*2^K/(1024K), C_word>=W_word.

The word has at most2H+ceil(H/K)R+1 passes, so

    B_N <=3NH(K+R)/K,
    W_word/B_N >=2^K/[3072(K+R)].

This is a direct parameter specialization of the registered all-time core
and ramp proof, not a new unrelated adversary. UniformO(B_N) for a family
therefore requires2^K=O(K+R). Shifting burst phase changes the selected
pre-burst anchors but leaves this spacing mechanism; a phase shift alone
does not reduce the scale ratio. Larger effective connectors or a different
placement/ordering lie outside this specific architecture.

For the rejected originalK≈log2H, R≈H/K, the ratio2^K/(K+R) grows likeK.
The actual uniform coherent lower disproves its target-order upper.

## New constructor balances that necessary price

`scratch-root-balanced-burst-candidate.py:candidate(N)` is separate.
ForH>=2 chooseK as the largest positive integer withK*2^K<=H; forH1
useK1. SetR=ceil(H/K), keep the same backbone/cell layout but new fixed
seed345061. All gaps depend only onN andseed, descending/deduplicated/final1.

ForH>=2,

    2^K <=R <=5*2^K,
    K=Theta(logH),
    K=log2H-log2log2H+O(1).

The first inequality follows frommaximalityH<(K+1)2^(K+1), and the
ceil only adds1. ForH sufficiently large, K<=log2H while
K>=floor(log2H)-ceil(log2log2H)-2. Thus the number of bursts isTheta(H/K)
and eachR=Theta(H/K), with the usual cap/dedup affecting only bottom bands.
The pass count and scans remain

    P_N=Theta((H/logH)^2), B_N=Theta(N(H/logH)^2).

The lower uses bottom-half burstbands withscale>=8R: there areTheta(H/K)
such bands, each contributing at leastR-2 distinct gaps because cells are
disjoint and only the two boundary backbone gaps can overlap. Their scans
are >=N/2. This is a scan-count proof, not an actual move bound.

The particular §345 ramp now has a LOWER of scanorder instead of a growing
ratio. That means only that this known obstruction no longer disproves
the parameter choice. All-input moves, comparisons and any new adversary
family remain unproved. A fixed PRNG seed does not supply a mixing theorem.
The full final optimum is unchanged and unresolved.
