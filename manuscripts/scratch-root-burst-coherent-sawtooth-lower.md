# One coherent finite sawtooth rejects the burst comparison candidate

2026-10-14. Root continuation after§344. This is a whole-word actual
move/comparison lower for the specified burst architecture, arbitrary
input-independent sample choices and every sufficiently largeN. It does
not establish the unrestricted optimal Shellsort complexity. No Lean
verification or priority claim. It explicitly replaces the separate
stage inputs of§344 by ONE original input and its complete actual word.

## Fixed word and one backwards-chosen original slope

UseH=ceil(log2N), K=ceil(log2(H+2)), R=ceil(H/K), all dyadic/m-minus-one
anchors, at mostR samples only everyKth band, descending/deduplicated/final1.
Samplegaps in their bands may be chosen arbitrarily before looking at the
input. LetH>=64, B=2^K, d=2^(K-3)=B/8, J=floor(H/(2K)). Put

    m_t=2^(H-tK), q_t=m_t-1, 1<=t<=J,
    A_(J+1)=0, A_t=2q_t-A_(t+1) backwards,
    X_i=i+A_1*(i mod d-(d-1)/2), 0<=i<N.

This is ONE raw finite array, initialized once, then rank-compressed.
All slopesA_t are positive even integers withq_t<A_t<=2q_t, because
2q_(t+1)<q_t andA_(t+1)<=2q_(t+1). SinceA_t+1 is odd andd a power2,
the affine numerical residue map is a permutation; the infinite lift is
a bijection ofZ. The centered offsets are integer and sumzero.

## Exact full periodic execution, not separate worst states

On a ramp withslopeA in(q,2q], q=-1modd, a physical root of residuea
has exactlya smaller later q-chain partners, atlags1,...,a, and exactly
d-1-a larger earlier partners. For any wrap or larger lag the key span
is negative, as in§344 withA-q<=q. Its net chain displacement is
q(2a-d+1), its destination residue isb=d-1-a, and its new offset is

    A*(a-(d-1)/2)-q(2a-d+1)
      =(2q-A)*(b-(d-1)/2).

Thus the ACTUAL completeq_t pass takes slopeA_t toA_(t+1) and pays
exactlyd(d-1)/2 inversion pairs per period. The old affine fold is reused;
the recursion selects its true preimages rather than reinitializing them.

Every other original pass is inert on this infinite trajectory:

- Beforeq_1, positive anchors are multiples ofd; negative anchors have
  length>=2m_1-1>A_1. Earlier samples haveg>=Bm_1/2, while the original
  ramp range isA_1(d-1)<2m_1d=Bm_1/4.
- Betweenq_t andq_(t+1), positive anchors are multiples ofd, and negative
  anchors haveg>=2m_(t+1)-1>A_(t+1). The sampled gaps of the current
  burst are>=m_t/2, while the actual output range obeys
  A_(t+1)(d-1)<=2m_(t+1)(d-1)<m_t/4.
- There is no intervening burst between these adjacenttK levels. After
  q_J the actual periodic output is the identity, so all remaining gaps
  are inert.

Consequently the ORIGINAL whole word has period move density(d-1)J/2 per
position, with expensive events at ALLJ selected passes on this one source.
No connector has been removed. Its lack of action is proved from actual
poststates, irrespective of sampled residues. In particular this source
uses different numerical residue permutations after successive folds;
no common-residue approximation is imposed on later states.

## Finite boundary and one-input complete-word lower

LetVbar=m_1*d=2^(H-3). The initial raw-error cap is at mostVbar, and
Vbar<N/4 for arbitraryN withceil(log2N)=H. By the numerical-core transfer
lemma, every original numerical key in[Vbar,N-Vbar) has its EXACT infinite
physical history in the finite execution through every original pass.
The finite boundary output need not itself be periodic and may add cost.

At every selectedq_t, take roots with numerical labels in

    [2Vbar,N-Vbar).

Each of theira inversion partners has a lower numerical label, by at
mosta(A_t-q_t)<=d*q_1<m_1*d=Vbar. Both keys therefore lie in the protected
numerical core. The interval of roots has lengthN-3Vbar>N/4 and includes
at leastfloor((N-3Vbar)/d)>=N/(8d) roots of EACH numerical residue.
The ramp's numerical residue map is bijective, so this counts every
physical root residuea with itsa partners. These are ACTUAL finite
q-chain inversion pairs in the same finite original history. Hence

    W_(q_t),finite >=N(d-1)/16 >=Nd/32 >=NH/256.

Sum over theJ distinct actual passes. ForH>=64, J>=H/(4K), giving

    W_word(X) >=NH²/(1024K),
    C_word(X) >=W_word(X),
    W_word(X)/B_N >=K/6144,

becauseB_N<=6NH²/K². These constants are deliberately conservative.
The ratio tends to infinity. Thus the entire burst architecture, including
the unchanged PRNG candidate, cannot have an O(B_N) all-input move or
comparison upper. Its actual worst complexity is at least
Omega(N(logN)²/loglogN), above its target-order scans byOmega(loglogN).

This is not an all-schedules lower and does not assert a matching upper
for this architecture. It does not exclude general input-independent
gap words with other placements, additional effective connectors, arbitrary
order or different passcount. Poonen/Pratt unrestricted comparison window
and unrestricted move optimum remain open. The prior§344 stage envelope
theorem remains valid, but the present transfer supplies the actual common
finite history that its independent source family alone did not supply.

## Verification scope

The allN proof uses only integer counts, the exact affine ramp pass and
the all-time binary numerical-core induction. Independent direct periodic
replays check saved complete candidate words. Separate literal or merge-
inversion finite histories keep every gap and directly check all central
original-key positions and both endpoints of every protected inversion.
Large symbolic counts are not substituted for a finite whole-array upper.
Final global optimality goal remains active and unresolved.

Completed standalone independent audit:5 exact periodic whole histories,
16520 original passes/97 selectedfolds;22 arbitraryN symbolic whole words,
338 same-source selectedstages and47859 ALLoriginalgap checks. ALL10 finite
runner arrays were independently reexecuted with ordinary literal insertion:
321passes,8079920 shifts,86973564 actual key comparisons,59199126 central
original-key coordinates and2435049 protected inversion endpoints checked.
This includesN1048576 andN524289 with TWO successive costly selected stages.
The C++ runner initially counted moves by chain-merge inversions; the Python
audit independently counts literal insertion, so merge comparisons are not
substituted for standard Shellsort comparisons. Data hashes:

- periodic:8310d985e66e0a51246773b0d3dfd31266452c53afd767fdd0db55d7a33ab08a
- finite:cb9b59b4eef262cd407693e12b56342ef56fadadc7fcbe6622ee806eab7e16c8

All jobs finishedexit0. The universal lower is proved by the arithmetic and
threshold induction, not by extrapolating the relatively small finite costs
or the five finite periodic ratios.
