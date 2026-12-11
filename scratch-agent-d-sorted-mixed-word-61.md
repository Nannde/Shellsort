# A complete mixed word has O(B) cost on all initially d-sorted finite inputs

Independent continuation, 2026-10-11. This is a finite input-class upper bound.
It requires the incoming array to be d-sorted. It does not prove an upper bound
for arbitrary unsorted input and does not charge an unrequested preprocessing
d-sort as free. The word below is a legal descending Shellsort word, but is not
claimed to meet every registered static selection condition.

Throughout, shifts mean the exchanges/left shifts counted by chain inversions;
key comparisons in standard insertion sorting are at most shifts plus N per
complete pass.

## 1. Two finite order lemmas

Every complete gap sort preserves all previously attained gap-sortedness.
One direct finite proof pads the array by minus infinity on the left and plus
infinity on the right. If the array is h-sorted, the aligned sequences at
positions `a+jq` and `a+h+jq` are pointwise ordered. Sort sufficiently long finite
pieces containing all finite entries. Their sorted order statistics are still
pointwise ordered, and their infinite padding fixes the physical positions of
the finite outputs. Thus the q-output remains h-sorted. Distinct keys are not
needed for this order argument.

If an array is sorted at gaps in a set G, it is sorted at every nonnegative
integer sum of those gaps. When both endpoints are inside the finite array,
all intermediate positions in a sequence of positive increments are between
them and remain inside. There is no boundary exception.

Consequently, d-sortedness is preserved forever. An affine restriction
`X_i=i+v_(i mod d)` is d-sorted before rank compression, because
`X_(i+d)=X_i+d`; compression preserves this property. The theorem below applies
to every d-sorted finite array, a larger class than affine restrictions.

## 2. The finite q1/q3 inversion gate

Suppose the array is d-sorted, p-sorted with `p=1 mod d`, and h-sorted with
`h=3 mod d`. For a future `q=1 mod d`, write a potential chain inversion offset
as `t=3k+j`, `0<=j<3`. The integer

\[
\alpha=(tq-kh-jp)/d
\]

is integral. If `alpha>=0`, the endpoint distance is the nonnegative sum
`tq=kh+jp+alpha d`. The finite semigroup order lemma therefore rules out an
inversion. Any actual inversion must satisfy

\[
k(3q-h)<j(p-q).
\tag{DW1}
\]

If `p,h<=17M/16` and `q>=M/2`, only offsets `{1,2,4,5,8}` can invert. Thus each
position is the lower endpoint of at most five inversions, and shifts are at
most 5N. If additionally

\[
p-q\le2M/r,\qquad 3q-h\ge2(p-q),
\tag{DW2}
\]

then `k>=1` is impossible for j=1 or j=2; j=0 is impossible for any k. Only
offsets one and two remain. Every regular pass then has at most 2N shifts and
3N key comparisons. This statement includes all finite boundary positions and
requires neither affine errors nor reflection nor an energy premise.

More generally, d-sortedness and `p=1 mod d` sortedness alone pay for any gap a.
Let `u=ta mod d`, `0<=u<d`. If `ta>=up`, then
`ta=up+beta d`, beta nonnegative integer, so it cannot be an inversion distance.
Thus no inversion offset has `ta>=(d-1)p`, giving the convenient bound

\[
W_a\le N\left\lceil\frac{dp}{a}\right\rceil.
\tag{DW3}
\]

This applies to the negative anchor and the q3 mixer before the regular mesh.

## 3. Explicit schedule for arbitrary N

Fix a dyadic `d>=8`. Let

\[
r_M=\left\lceil\max\{128,16\log M/\log\log M\}\right\rceil.
\]

Let `M_cut` be the least dyadic M>=256 satisfying `M>=16d r_M`. It is finite.
For M>=16, the derivative of `16x/log x`, x=log M, is at most four, so
`r_(2M)<=r_M+3`. Therefore the fitting condition, once true, remains true at
every larger dyadic scale. Minimality also gives

\[
16d r_{M_{\rm cut}}\le M_{\rm cut}<32d r_{M_{\rm cut}}.
\tag{DW4}
\]

Take M_top to be the least dyadic at least `max(N,M_cut)`. Initially use the
virtual gap `p=M_top+1`, which is vacuously sorted and has residue one modulo d.
For each consecutive scale M from M_top down through M_cut, insert:

- negative anchor `M-1`;
- mixer `h=M-d+3`, of residue three;
- exactly r_M central-window regular gaps of residue one, decreasing;
- the divisible anchors `3M/4` and `M/2`, interleaved in descending order.

Finally append `d+1` and `1`. Delete all proposed gaps at least N; their
sortedness is vacuous, and executing them would perform no work. The remaining
positive gaps are strictly decreasing and finish at one for N>=2.

Here are the endpoint and existence checks. M is divisible by 4d because it is
dyadic and at least 16d r_M. Each central window has width at least `4d-2`, so
there is a residue-one representative. Distinct windows give distinct gaps.
The highest regular gap is at most `M-M/(8r_M)<=M-2d`, below the mixer. For d>=8,
`M-1>h`; the mixer is also above the divisible interior anchor. Residues separate
regular gaps from all anchors. The last bottom anchor is `M_cut/2`, far above
`d+1`, so the final two passes introduce no ordering hole or duplicate.

Maintain p as the previous regular positive gap, including virtual gaps at least
N. The current mixer h is sorted before any regular pass, and both p and d remain
sorted. The central windows give every regular decrement `Delta=p-q<=2M/r_M`,
including the first decrement of a band. For later bands the first bound is
`9M/(8r_M)+1`; at the top it is `3M/(8r_M)+2`. Fitting makes both at most 2M/r_M.
Also `q>=M/2`, `p<=17M/16`, and `h<=M`. Therefore
`3q-h>=M/2>=2Delta`, since r_M>=128. DW2 applies at every regular pass, even when
some top gaps were omitted as vacuous.

The anchors divisible by d have no shifts. DW3 bounds each negative anchor and
mixer by 3dN shifts, since its gap is at least M/2 and p<=17M/16. A whole band
therefore has

\[
W_{\rm band}\le N(2r_M+6d),\qquad
C_{\rm band}\le N(3r_M+6d+4).
\tag{DW5}
\]

The extra four comparisons-per-N terms account for the two paid anchors' failed
insertion comparisons and the two divisible passes. Omitting gaps can only
reduce the work.

## 4. The two bottom passes close the word

At the last retained band, its last regular p is less than M_cut and remains
sorted through the divisible bottom anchor. DW3 at `a=d+1` gives

\[
W_{d+1}\le N\left\lceil\frac{dp}{d+1}\right\rceil\le Np,
\qquad C_{d+1}\le N(p+1).
\tag{DW6}
\]

After this pass both d and d+1 sortedness hold. Every integer n>=d(d-1) is a
nonnegative sum of d and d+1: write `n=kd+v`, `0<=v<d`, so k>=d-1>=v and
`n=(k-v)d+v(d+1)`. Thus the incoming array of the final gap-one pass has no
inversion at index distance at least `d(d-1)`. Its shifts are at most
`N(d(d-1)-1)`, and its comparisons at most `Nd(d-1)`.

This remains valid if d+1>=N and that pass is omitted: its sortedness is already
vacuous. No nonstandard initialization or array-boundary extension is executed.

If J retained scales occur, summing the explicit bounds gives

\[
W,C=O\left(N\left[\sum_M r_M+dJ+M_{\rm cut}+d^2\right]\right).
\tag{DW7}
\]

These are bounds for actual finite shifts and comparisons, not periodic span
quantities or protected-interior lower counts.

## 5. Slow growing d gives O(B) on the whole d-sorted class

Take any dyadic `d(N)>=8` with `d=exp(O(sqrt(loglog N)))`; it may tend to infinity.
For sufficiently large N, M_cut<N and M_top<2N. The standard cardinalities give
`sum r_M=O(log^2 N/loglog N)` and J=O(log N). DW4 or a direct fitting candidate
gives `M_cut=O(d(128+log(d+2)))`. Hence

\[
d\log N=o(\log^2N/\log\log N),\qquad
M_{\rm cut}+d^2=o(\log^2N/\log\log N).
\]

DW7 is therefore `O(B(N))`, uniformly over all initially d-sorted inputs and over
all central choices. The word has `O(sum r_M+J)` passes plus its two terminal
passes; its comparison overhead is already counted in DW5–DW7.

This cures the affine restriction class, including its finite boundaries. It
does not cure arbitrary initial arrays: their required d-sortedness is not
attained for free by a large-gap prefix. Establishing or replacing that premise
is a separate all-input temporal problem.

## Independent finite verification

`verify_agent_d_sorted_mixed_word_61.py` follows arbitrary non-affine d-sorted
permutations, including reversed column blocks, randomly shuffled then column
sorted inputs, non-dyadic N, omitted top gaps, and a case with every high-scale
pass vacuous. It computes each pass's exact chain inversion count and exact
insertion comparison count, checks every retained sorted gap and the finite
regular gate, executes both bottom passes, and verifies the final sorted array.
Audit: `scratch-agent-d-sorted-mixed-word-audit-61.json`.

All four exact finite runs passed:

|N|d|initial pattern|actual passes|shifts|key comparisons|
|---:|---:|---|---:|---:|---:|
|65,573|8|reversed columns|399|28,236,876|40,044,811|
|32,821|8|random column-sorted|267|486,653|4,338,499|
|32,841|16|random column-sorted|135|619,748|1,768,152|
|3,001|32|reversed columns; all high gaps vacuous|2|174,478|179,888|

The largest observed regular-pass shift count was below 0.436N, against the
proved 2N bound. These counts verify the finite implementation and endpoint
handling; the uniform all-d-sorted-input theorem follows from the semigroup
proof, not extrapolation of these examples.
