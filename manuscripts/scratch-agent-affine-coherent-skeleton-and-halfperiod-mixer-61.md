# Coherent positive skeletons and an exact half-period mixer

Independent anchor_61 continuation, 2026-10-11. This extends the proved fixed-input lower to a broader coherent class and gives an exact limitation on promoting the same source through arbitrary mixing gaps. It does not prove an upper for any word or resolve optimal Shellsort complexity.

## 1. Multiple regular residues can leave the coherent lower intact

The nested sampling moduli are unnecessary for the local orbit theorem. In each retained high band, allow regular gaps of residues `0` or `1` modulo a common dyadic period `d`. Every `0 mod d` pass is inert on every periodic affine state, at every time. Retain the `1 mod d` gaps as a positive skeleton. Suppose its first/last gaps satisfy the existing endpoint margins and every decrement, including the first from the retained old positive normalization, is at most `2 C M/r_M`.

The exact same source, negative anchors, strict-falling invariant, extended-core copying, and max cone apply to this skeleton. With `r_min>=1024 C d` and `M>=16r_Md`, the reset, entry slack, and arm floor remain uniform. The span interface now yields

\[
L_{band}\ge\frac{r_Mh^3}{128 C d}
\ge\frac{r_Md^2}{524288 C}.
\]

All inert gaps remain executed and count in finite locality and budget. Thus the one-input protected transfer gives `Omega(B d/C)`, provided the total scheduled pass count still has the registered budget order. Fixed bounded runs of inert windows give a fixed `C`; bounded-run deletion changes neither source nor asymptotic lower.

Another immediate extension allows many residues modulo a larger modulus whenever all active positive residues reduce to `1` modulo a growing dyadic subperiod. For example, residues `{1,1+D}` modulo `2D` preserve the full period-`D` argument. The important feature is a temporal positive skeleton in a large subperiod, rather than a singleton residue in the originally displayed modulus.

## 2. A computable necessary temporal exclusion

For the nominal regular gaps in all high bands, excluding the separately prescribed negative anchors, define the common power of two

\[
D^{01}_N(\epsilon)
=2^{\min_g \nu_2(g(g-1))}.
\]

Because consecutive integers are coprime, every such gap is either `0` or `1` modulo `D^{01}`. This product statistic handles inert even passes; the simpler gcd of `g-1` does not. If `D^{01}` grows and the positive `1 mod d` skeleton has a mesh constant `C=o(d)` for a slow growing dyadic `d<=D^{01}`, the fixed-input lower is super-budget.

A uniform `O(B)` candidate within this central-mesh class must therefore avoid that combination: either there is no large common `{0,1}` subperiod, or its positive skeleton has holes large enough that `d/C` stays bounded. This is a necessary exclusion of the established coherent construction, not a sufficient mixing condition and not an upper-bound theorem. One exceptional genuinely noninert gap may invalidate this proof while leaving other adversaries available.

The statement concerns **all** high bands, including the unpaid older prefix above the starting source scale. This is what makes that prefix inert on the same numerical input. Computing the statistic only on the paid suffix would not justify ignoring older mixing.

## 3. An exact single-gap collapse of the displayed source

Let `d>=8` be dyadic, `M` divisible by `d`, and use the exact reflected source at scale `M`. Set

\[
C=d/2-1,\qquad q=M-d/2.
\]

The mixing gap is `d/2 mod d`. Under `M>=16r d`, it lies below the inert initial negative anchor `M-1` and above every central regular gap, so adding it produces a legal descending one-band word.

For `0<=a<d/2`, pair residues `a,b=a+d/2` and put `t=2a-C`, an odd integer. The source has

\[
v_a+v_b=-t,\qquad v_a-v_b=(M-1)t=(q+C)t.
\]

The complete `q` pass independently sorts each two-residue cycle. Pair sums are conserved. Put `J=(|t|+1)/2`, the number of outgoing inversions from the larger residue. The tokens exchange residues exactly when `J` is odd. When `q>C^2`, the output difference is

\[
v'_a-v'_b=(-1)^J[-\operatorname{sgn}(t)q+Ct],
\]

so exactly

\[
v'_a=\frac{-t+(-1)^J[-\operatorname{sgn}(t)q+Ct]}2,\qquad
v'_b=\frac{-t-(-1)^J[-\operatorname{sgn}(t)q+Ct]}2.
\tag{HM1}
\]

In particular `max |v'| <= (q+C)/2=(M-1)/2`. The source's macroscopic `Theta(Md)` amplitude is gone. Its periodic mixing cost is exactly

\[
L_{mix}=2\sum_{j=0}^{d/4-1}(j+1)
=(d/4)(d/4+1).
\tag{HM2}
\]

Indeed a pair with `|t|=2j+1` has inversions at precisely odd chain offsets `1,3,...,2j+1`; the positive excess `C|t|<q` introduces no further odd offset.

Maximum numerical error never increases under subsequent complete passes. Every regular gap is greater than `M/2`, so an inversion after the mixer cannot have chain index distance two or more: `2g>M>2 max|v|`. Thus each residue has at most one outgoing inversion and

\[
L_{regular,band}\le r d.
\tag{HM3}
\]

This is an exact actual trajectory of the same initial source, not a replacement profile. It disproves promotion of the old `Omega(rd^2)` source reserve through arbitrary extra gaps without further hypotheses. It does not give a worst-case upper for the augmented word.

## 4. The source-specific collapse also has a finite-input upper

Restrict that same source to `N` raw integer keys and rank compress once. Suppose `r>=d`, `M>=16rd`, and `N>=16(r+4)Md^2`. Execute the initial inert negative anchor, the half-period mixer, the `r` regular passes, and both prescribed divisible anchors in actual order.

The finite mixing inversions are a subset of the initial periodic inversions, so their number is at most `ceil(N/d)L_mix<=Nd/4`. Before and after every pass the global raw error cap remains `V0<=Md/4`. A common protected interior of distance `4(r+3)V0+2V0` couples the entire remaining trajectory. There are at most `4(r+4)Md` lower endpoints outside that interior. Each has fewer than `d` possible outgoing chain inversions in any remaining gap, because every such gap is at least `M/2`.

Protected regular endpoints contribute at most `Nr` inversions by (HM3); protected divisible-anchor endpoints contribute none. The boundary contribution over the `r+2` remaining passes is at most `4(r+2)(r+4)Md^2<=Nr/2`. The mixing contribution is at most `Nr/4`. Therefore the **actual same finite input** pays fewer than `2Nr` moves in this augmented band. This is a source-specific one-band upper, not a full-word upper or a statement about its worst input.

## 5. Why this mixer does not remove the broader lower

The same gap `M-d/2` is divisible by `d/2`. A period-`d/2` reflected adversary ignores it at every time. All original positive gaps remain `1 mod d/2`, and negative anchors remain `-1 mod d/2`. Thus inserting this mixer in every band can still leave the proved full-word `Omega(Bd/2)` obstruction intact, now on one different but fixed smaller-period input.

This is why mixing experiments must audit all growing dyadic subperiods. A striking collapse of the originally chosen source does not establish useful temporal mixing for the whole word family.
