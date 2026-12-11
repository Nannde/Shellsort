# Red-team audit of §116 and the reversal-ratio literature interface

2026-10-10. Main text is not edited.

## §116 audit

No mathematical defect found in Theorem 116.1 or the history-transport
statement in §116.1. In particular:

* The existential quantifier is an infinite subsequence of array lengths
  `D=2m floor(ln m/64)` for sufficiently large odd primes, not all lengths.
* `d<=|Q_m|<=2d` follows since the distinct set `{m+a:a in B_m}` is already
  contained in `Q_m`. Hence the descending prefix has Theta(log D) distinct
  gaps even if its complementary lists overlap.
* Counting weak compositions of total at most `2R` into `k` components gives
  exactly `binom(k+2R,2R)`. Repeated semigroup representations do not hurt
  this upper, and generator lengths `>m` justify the cutoff uniformly for
  every semigroup value below `D`.
* `ln m>=128` gives `R>=ln m/128`, `k<=258 ln m`, and
  `1+ln(16513)<11`. Thus the all-distance count `m^(11/32)` is valid.
* The reachable history is the actual sorted-input history. Its compatible
  extensions are alternative inputs that reproduce the same trace, not
  future moves of the globally sorted assignment itself.
* The two complementary-gap height inequalities include the wrap term and
  are valid at the finite last residue-chain boundary.
* Both the spectral upper and the block-reversal lower hold for the same
  common fixed image. Therefore `K=Theta(Dm)` and ratio Theta(log D), rather
  than only an Omega claim, follow.
* After a comparison, extension restriction cannot increase `K`. After an
  inversion swap, the ordinary inversion count decreases by at least one
  for every remaining extension, giving the stated maximum inequality.

The theorem makes no claim of a cheap worst-case prefix or of a near-linear
complete schedule, and its current extent paragraph correctly preserves
these limitations.

## Verified literature

Graham Brightwell and Mitchel T. Keller, **The Reversal Ratio of a Poset**,
Order 32 (2015), 43--52.

* DOI: https://doi.org/10.1007/s11083-013-9314-4
* arXiv version inspected: https://arxiv.org/abs/1107.2846v3
* The official arXiv v3 source was retrieved from
  https://arxiv.org/src/1107.2846v3 and saved as
  `references/reversal-ratio-1107.2846-source.tex` for exact theorem checks.

They define `led(P)` to be the maximum Kendall distance between two linear
extensions, `inc(P)` the number of unordered incomparable pairs, and
`RR(P)=led(P)/inc(P)` for a non-chain poset. Their expander-based layered
posets have `n=k floor(log k/log 10)` elements and `RR(P)<=27/log k`.
Thus logarithmic compatibility loss is an established phenomenon for
arbitrary posets. Their posets are not presented as numerical-semigroup
position orders or actual Shellsort histories; §116 supplies a different,
more restricted realization and cannot be inferred just from that theorem.

The paper also proves `RR(P)>=2/dim(P)` and studies fixed dimension and
width. Its stated bounds for the dimension-dependent infimum are

\[
 2/d\le DRR(d)\le27/\log d,
\]

and the authors say they believe the logarithmic upper is closer to the
true order. This inspected paper does **not** prove a universal
`RR(P)>=c/log n` bound. This audit is not an exhaustive 2026 literature
survey, so that observation must not be presented as a claim that no later
paper has resolved the question.

## Exact relation to the history terminal

Let `I=inc(P)` and let `B` count the comparable pairs inverted by the current
physical word `pi`. Then `Psi=I+B`, while every extension has the same `B`
forced inversions. For any two extensions `L1,L2`, the Kendall triangle
inequality gives

\[
 \operatorname{dist}(L_1,L_2)
 \le \operatorname{Inv}(\pi,L_1)+\operatorname{Inv}(\pi,L_2)\le2K.
\]

Therefore, when `I>0`,

\[
 K\ge\tfrac12\operatorname{led}(P),\quad K\ge B,
 \qquad\frac\Psi K\le1+\frac2{RR(P)}.
 \tag{R1}
\]

If `pi` is itself an extension, `B=0`, and `K` is its eccentricity in the
linear-extension graph. Diameter versus eccentricity then gives

\[
 \frac1{RR(P)}\le\frac\Psi K\le\frac2{RR(P)}.
 \tag{R2}
\]

Consequently a universal O(log n) bound for `Psi/K` over *all* posets and
physical words would be equivalent, up to absolute constants, to a
universal Omega(1/log n) reversal-ratio lower. It is not justified by the
2013/2015 paper. The implication for the smaller reachable-history class
requires separate work; arbitrary posets cannot be assumed realizable.

A simple general bound follows directly from a realizer of `d` extensions.
Every incomparable pair has its requested inverted orientation in at least
one realizer member, while every forced inverted pair occurs in all `d`.
Thus

\[
 I+dB\le\sum_{j=1}^d\operatorname{Inv}(\pi,L_j)\le dK,
 \qquad
 \boxed{\Psi\le dK-(d-1)B\le dK.}
 \tag{R3}
\]

For chains, (R3) has `d=1` and `Psi=K`, without defining `RR`. Since
`dim(P)<=width(P)`, (R3) also gives `Psi<=width(P) K`. At a completed prefix
with minimum gap `m`, the forced residue chains partition all tokens into
at most `m` chains, so

\[
 \Psi(\pi,P)\le m K(\pi,P).
 \tag{R4}
\]

This holds even if `pi` is not a linear extension because of temporal
rebirth. It is generally much weaker than a logarithmic conjecture; it does
not close the remaining compression gate. Computing a minimum realizer is
not offered here as an algorithmic certificate. Explicit small realizers,
when available for a structured history family, would give independently
checkable lower witnesses for `K` and upper bounds on the inventory loss.
