# Independent audit of the full-word boundary and uniform modulus scope

anchor_61 audit for root synthesis, 2026-10-11. This reviews the combination of the discrete extended-core gate, localized transport, and section 233 protected finite-input coupling. It does not edit the shared manuscript.

## Physical-phase indexing correction

The nested sampling modulus `d_H` belongs to the physical phase `[H,2H)`. A cost band with upper scale `M` samples `[M/2,M)`, so its sampling modulus is `d_(M/2)`. If the last retained band scale is `M_min`, choose the common dyadic source modulus as a divisor of every `d_H` with `H>=M_min/2`, not just `H>=M_min`. One may take `d=d_(M_min/2)` once the monotone schedule is above its fixed cutoff. This factor-two indexing has no asymptotic effect but must be stated.

## Uniform cone and floor constants

The max-four version of the cone gives normalized deficit at most six under the proposed coarse fine-mesh conditions. With retained positive gap ratio `p/q<=17/16`, the extended-core range bound gives

\[
L\ge\frac{q(d-14)}{2p+q}
\ge\frac8{25}(d-14)\ge d/4\qquad(d\ge64).
\]

The last inequality is exact at `d=64`. A centered tent with `h=d/16` is safely inside the entry trimmed falling core. Current-scale trimmed slack from the prior band is at most `d delta_previous`, with `delta_previous<=4M/r_previous`. The conditions `r>=1024d` and `M>=16rd` are more than sufficient for the entry slack/tent inequality and integer central-window endpoint margins.

For actual anchors `q=M-1`, the inherited cone multiplier is `1+1/(2q)`. Since the `M` are dyadic, the sum of these inverse gaps over retained high bands is `O(1/M_min)`, uniformly in the number of bands and in `d`. Thus the fixed-`d` local result upgrades uniformly; one need not accumulate a mesh error once per band. The reset error is `O(d/r_min)`, which tends to zero for the chosen slow common modulus.

## Source and inert older prefix

Take `m0` as the largest dyadic at most `N/[d(ln N)^3]`, with `N` dyadic. For large `N`, `m0` is above `N^epsilon`, and the dyadic common modulus divides `m0/4`. The reflected source is an integer affine bijection and has `V0<=m0d/4`.

Every older regular gap is `1 mod d` and at least `m0+1`. Every older prescribed anchor is `0` or `-1 mod d` and at least `m0-1`; the older band's lower dyadic anchor can equal `m0`, and it is divisible by `d`. The strict source comparison inequalities make all of these full passes no-ops on the same finite raw restriction. One rank compression preserves those comparisons and their costs.

The first active band's negative anchor `m0-1` is also inert on the source. Its virtual positive normalization `p=m0+1` is already sorted; this is a source property and does not require an omitted actual pass.

## Actual anchors, cutoff, and protected costs

Include all three prescribed anchors at every retained band. The dyadic and three-quarter anchors are divisible by `d` and inert on the periodic affine state; negative anchors are executed in their actual descending order. Interleaving the divisible anchors with regular gaps is immaterial to that periodic state. They may all be included in the conservative locality pass count `T`. Duplicate anchors in a union word do not change the proof.

The protected finite transfer uses raw numerical errors, whose maximum remains `V0` under every complete pass. Rank compression is used only to produce a numerical permutation with identical comparison results and cost. Thus it does not replace the raw-error cap by an unproved compressed cap.

With `T=O((ln N)^2/lnln N)`, the choice of `m0` gives `TV0=o(N)` uniformly in the common modulus. Complete translation periods of lower inversion endpoints in the common protected interior give `K>=N/(4d)` for large `N`, since `d=o(N)`. Each periodic inversion then corresponds to an actual finite inversion on the same input; there is no comparison of costs of different inputs or different words.

All lower-tail passes below `M_min` remain part of the full actual word. They can add moves and cannot remove already paid moves. No common-modulus or reserve claim is required after the cutoff. Omitting their contribution from the lower bound does not omit their execution.

## Budget and scope

For the nested schedule, `d=exp(O(sqrt(lnln N)))` and `d->infinity`, while `r_min/d->infinity` and `d/M_min->0`. Also `ln m0=ln N-O(lnln N)`, so the retained exact-cardinality sum is `Theta((ln N)^2/lnln N)` for any fixed `epsilon` in `(0,1)`. The localized transport gate and protected-period factor therefore give `Omega(Nd sum_retained r)=Omega(B(N)d)` with an absolute constant independent of `N,d`.

The spectral/AL3 compatibility theorem supplies words in this nested constrained-coset family with all its stated fitting-window conditions. The conclusion refutes an implication from those properties alone to a uniform `O(B)` cost bound. It does not identify the unconstrained lexicographically first word, quantify over all Shellsort words, or resolve the optimum. No further boundary omission was found in this audit.
