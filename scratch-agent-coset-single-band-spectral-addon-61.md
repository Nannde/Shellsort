# Optional single-band spectral condition also permits slowly growing cosets

Independent short addendum, 2026-10-11. The frozen weighted compatibility note `scratch-agent-coset-weighted-spectral-compatibility-61.md` already covers the required §219 conditions. This addendum covers the optional §217 single-band spectral event without changing that note or its verifier.

Let a sufficiently large dyadic `m` have `L=ln m`, `s=ln L`, `t=2 sqrt(s)`. In `[m,2m)`, use the registered independent central jitter windows and `r=ceil(max(128,16 ln(2m)/lnln(2m)))` draws, constrained to `g=1 mod d`, where `d` is dyadic and

\[
4\le d\le D\le e^{t/8}=e^{\sqrt{s}/4}.
\]

Set the registered `epsilon=(1/64)L^{-1/7}`. Then the same constrained sample satisfies

\[
\min_{1\le u<m}\frac1r\sum_g\sin^2(\pi ug/m)\ge\varepsilon
\]

except with probability at most

\[
2D L^{1/14}e^{-r/32}
+m2^r\left[(15/2)L^{-1/14}\right]^{15r/16}.                 \tag{SCA1}
\]

Both terms are summable over dyadic `m` once the cutoff is sufficiently large.

Indeed, a character has dyadic order `T=m/gcd(u,m)`. If `T|d`, all allowed draws have sine-square at least `4/T^2>=4/D^2`, which exceeds `epsilon`. Otherwise its allowed samples form a shifted uniform quotient grid of order `Q=T/d>=2`, whose full-period mean is `1/2`.

Split at `T=D L^{1/14}`. In the low-order branch, every sufficiently large jitter window has at least two quotient periods. Each draw's mean sine-square is at least `1/4`, giving failure at most `e^{-r/32}` for a character; characters with `T|d` fail with probability zero. There are fewer than `2D L^{1/14}` low-order characters.

In the high-order branch, `Q>L^{1/14}`. A draw is small if its sine-square is at most `16epsilon=(1/4)L^{-1/7}`. Its shifted grid has small-point density at most

\[
\sqrt{16\varepsilon}+2/Q\le(5/2)L^{-1/14}.
\]

The full physical band comprises whole quotient periods. The disjoint central-window population argument in the weighted compatibility note multiplies its density by at most three, giving average small-draw probability at most `(15/2)L^{-1/14}`. A failed mean forces at least `ceil(15r/16)` small draws. The independent elementary symmetric polynomial bound and union over characters yield (SCA1).

Once its logarithmic bracket is negative, using `r>=16L/s` shows that the logarithm of the second term divided by `L` is at most

\[
1-15/14+[16\ln2+15\ln(15/2)]/s\le-1/28
\]

for `s>=2048`, a conservative sufficient cutoff. The first term remains summable since `ln D<=sqrt(s)/4` is negligible compared with `r`.

Thus the optional single-band event may be added to the same finite unconditioned union bound for the nested coset schedule in the weighted note, together with AL3 and every fitting weighted window. This strengthens property coverage of the compatibility result; it does not identify the registered lexicographically first unconstrained word with a coset word, or supply a multi-pass cost lower.
