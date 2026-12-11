# Finite retained-gap certificates eliminate the coherent fine-mesh reserve

Independent Root continuation, 2026-10-11. This note concerns standard finite Shellsort and actual insertion moves. It proves an upper on an explicitly restricted input class and a high subword. It does not give an upper on arbitrary permutations or settle the final optimum. Anchor and retree independently cross-audited the finite semigroup step and constants. No new statement here has been Lean verified.

Let an array of length N be g-sorted when x_i <= x_(i+g) wherever both endpoints exist. If it is sorted at positive gaps a_1,...,a_m, it is sorted at every nonnegative integer sum of these gaps: follow a path whose steps are positive and whose intermediate positions remain between the two endpoints. This proof has no boundary remainder. Complete standard gap sorting preserves all already sorted gaps. During a complete q insertion pass, its successful shifts equal the number of initial inversions within the q-chains; key comparisons are at most shifts plus N.

## 1. An exact finite certificate, with no affine approximation

Assume a finite input is sorted at d,p,h, where

\[
 p\equiv q\equiv1\pmod d,\qquad h\equiv s\pmod d,
 \qquad s\ge2,\quad A=sq-h>0.
\]

For a possible q-chain inversion with chain index offset t>=1, write t=sk+j, with k>=0 and 0<=j<s. Then

\[
 tq=kh+jp+\alpha d,
 \qquad \alpha=\frac{k(sq-h)-j(p-q)}d\in\mathbb Z.
\]

If alpha>=0, tq is a sum of retained sorted gaps, so this pair cannot invert. Consequently an inversion requires the strict inequality

\[
 k(sq-h)<j(p-q).
\]

For j=0 this is impossible. If p<=q it is impossible for every j; otherwise the number of permitted k for a fixed j is exactly ceil(j(p-q)/A). Thus each position has at most

\[
 K=\sum_{j=1}^{s-1}\left\lceil\frac{j(p-q)_+}{sq-h}\right\rceil
\]

outgoing inversions, and the pass pays at most NK moves and N(K+1) key comparisons. This is a finite d-sorted input-class theorem. It uses neither periodicity of the numerical errors nor a protected interior.

For a numerical affine input X_i=i+v_(i mod d), its finite restriction is automatically d-sorted. Rank compression preserves this property, and subsequent complete passes preserve it. Thus this theorem includes every same-input affine orbit and all its legal preimages that retain d-sortedness. Arbitrary permutations need not have the property.

## 2. Coarse gap-three gate

Suppose s=3 and, for a positive scale M,

\[
 p,h\le17M/16,\qquad q\ge M/2.
\]

Then A>=7M/16 and (p-q)_+<=9M/16. For j=1 only k=0,1 can remain; for j=2 only k=0,1,2 can remain. The only possible q-chain inversion offsets are

\[
 t\in\{1,2,4,5,8\}.
\]

Hence every such q pass pays at most 5N moves and 6N comparisons. Applying only the periodic residue argument would give 5d per period; the explicit nonnegative-sum certificate proves 5N directly on every finite d-sorted array.

## 3. Fine mesh: only offsets one and two remain

The stronger sufficient condition is

\[
 3q-h\ge2(p-q)_+.
\]

It excludes every k>=1 because j<=2. Thus all offsets t>=3 are impossible, and a complete pass pays at most 2N moves and 3N comparisons. Equality is harmless: inversions require the strict opposite inequality.

In a retained high band, let h be its h=3 mod d mixer. Let p be the previous retained positive gap, refreshed to the actual preceding regular gap after each pass. If p-q<=2CM/r, h<=17M/16, q>=M/2, and r>=10C, then

\[
 3q-h\ge7M/16>4CM/r\ge2(p-q)_+.
\]

Every actual regular pass therefore pays at most 2N, uniformly in the number of bands and in d. This includes the first decrement when the stated mesh bound includes it. No fresh-state construction or assumed energy floor occurs.

## 4. The mixer and negative anchor also have finite certificates

Assume only d-sortedness and p-sortedness with p=1 mod d. For any positive target gap g and any q-chain index offset t, set j=tg mod d in {0,...,d-1}. Then

\[
 tg=jp+\beta d,\qquad \beta=(tg-jp)/d\in\mathbb Z.
\]

If tg>=(d-1)p, beta>=0, so the corresponding pair cannot invert. In particular, p<=17M/16 and g>=M/2 imply that every t>=3d is excluded. This target pass pays at most (3d-1)N moves. No unit assumption on g is necessary. A gap divisible by d is already sorted and pays zero moves.

Consider one aligned band with all regular gaps 1 mod d, the negative anchor M-1, one added descending mixer h=M-d+3, and any separately executed divisible anchors. Assume d>=4, d|M/4, h>=M/2, the initial retained p<=17M/16, and the fine first/last/decrement margins above. The mixer lies below M-1 and above the first regular gap whenever that placement is separately enforced. Sorting preserves d and the retained p. After the mixer it also preserves h. The negative anchor and mixer together pay at most 6Nd; the r regular passes together pay at most 2Nr; divisible anchors pay zero. Therefore

\[
 W_{\rm band}\le2Nr+6Nd\le8Nr\quad(r\ge d).
\]

If two divisible anchors, one negative anchor, and one mixer are executed, key comparisons are at most N(3r+6d+4)<=13Nr for r>=d>=4. Every retained aligned high band satisfies the same finite estimate on the same evolving input. Summing over those bands gives O(N sum r), with no finite-coupling loss and no raw numerical error assumption.

## 5. Consequence and remaining gap

The new mixer prevents the established Omega(N r d) per-band coherent reserve on the entire finite d-sorted class, including alternative affine shapes and reverse canonical-fold constructions. A high-energy profile may remain, but it cannot have long q-chain inversions after this certificate. This is stronger than collapse of one triangular source.

The proof still has a substantive retained input-class premise. Starting an arbitrary permutation with a complete d pass may itself cost Theta(N^2/d), so prepending that pass does not yield the desired global complexity. Also, the original nested-modulus word's low tail need not stay aligned with this common d. The estimate above is for its explicitly aligned mixed high subword; a separate bounded tail construction is needed for a full d-sorted-class schedule upper.

The next all-input target is therefore a finite certificate that obtains the effect of the small retained gap without paying for its full sort, or a rank/residue potential that amortizes the missing d-sortedness. The common-period statistic and a fixed triangle's local energy contraction alone do not supply that certificate.

## 6. Explicit failure when the small retained gap is absent

The input-class premise has a finite witness. Set d=16, M=512, p=513, h=499, q=481. The fine inequality 3q-h>=2(p-q) holds, and the advertised residues and scale bounds hold. On positions 0,...,3q, define the binary array x_i=1 if i belongs to the nonnegative semigroup generated by p and h, and x_i=0 otherwise. It is p-sorted and h-sorted, because membership is closed under each positive generator. Yet x_0=1 and x_(3q)=0: three generators already have total at least 3h=1497>1443=3q, and no zero-, one-, or two-generator sum equals 1443. Thus it has a q-chain inversion of offset three. It is not d-sorted (x_0=1,x_16=0).

If distinct keys are required, replace x_i by (N+1)x_i+i. This preserves p/h-sortedness and the indicated inversion, and rank-compress once. The certificate's missing d term is therefore a real arbitrary-permutation obstruction, not merely an artifact of using tied binary values. The independent verifier checks this numerical witness.
