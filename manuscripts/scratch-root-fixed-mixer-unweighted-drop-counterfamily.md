# Fixed aligned mixer still does not give an unweighted drop charge

2026-10-11. Independent extension of the lexicographic color construction. This is a two-retained-gap statement, not a full-prefix statement. No Lean verification is claimed.

Let d=8, g be odd with g=3 mod8, and M a power of two with M=5 modg and M divisible by8. Put h=M-5=Hg. Necessarily H=1 mod8. Choose an integer t>=1 and set

\[
 K=H-8t,\quad q=Kg-2=M-(7+8tg),\quad p=(K+2)g=q+2g+2.
\]

Assume K>=5, 2<=R<g/2, and let N=qR. Assign the distinct input ranks in lexicographic order of (i modg,i). Both p and h are multiples of g and hence are strictly sorted on this input. Moreover p=q=1 mod8 and h=3 mod8. Here h is exactly the aligned mixer M-d+3=M-5.

The complete q-sort has the same exact cost as the generic construction:

\[
 W_q=qR(R-1)/2-(K/3)R(R^2-1).
\]

To see this directly, at chain lag j there are R-j starting levels. On each such level, the q physical chain roots range over K full cycles of old colors with two final roots removed. Their colors advance by -2. Exactly 2Kj roots have a color wrap and give a noninverted pair. The two missing roots have colors g-2-2i and g-1-2i at level i; because 2R<g, they never enter the wrapping interval [0,2j). Thus the inversions at lag j are (R-j)(q-2Kj). Summing j proves the formula, with no use of a congruence of K beyond positivity.

Put B=2(R-1). Each output color comes from the same q-chain and changes by circular distance at most B. Only pairs meeting an old wrap-color site, or with old colors within 2B, can change an inversion indicator. Since gcd(8,g)=1, each specified old color in an 8-chain occurs at most ceil(N/(8g)) times. Consequently, for the ordinary unweighted I_8,

\[
 |I_8(x)-I_8(Q_qx)|\le
 H_*:=2B\lceil N/g\rceil\lceil N/8\rceil
       +N(4B+1)\lceil N/(8g)\rceil.
\]

This is a count on the same physical pairs before and after the complete pass; ties within a color are covered by the near-color exception. It is not a rank-span estimate.

For an infinite fitting family, set g=2^m-5, R=m, m>=4. The residue 2 is invertible modulo g. Its order P exists and obeys P<=g-1. Choose n=m+kP to be the least such integer at least m^2. Then

\[
 m^2\le n<m^2+P\le m^2+g,\qquad 2^n\equiv2^m\equiv5\pmod g.
\]

Take M=2^n and r=ceil(max(128,16 logM/loglogM)). Thus r=O(m^2+g), whereas M>=2^(m^2), so M/(rg) tends to infinity. Choose

\[
 t=\left\lceil\frac{M/(4r)-7}{8g}\right\rceil,
 \qquad \ell=7+8tg.
\]

Eventually t>=1, K>=5, and

\[
 M/(4r)\le\ell<M/(4r)+8g\le3M/(8r).
\]

Hence q lies in the first central window, both q,p lie in [M/2,M), M>=16rd, and delta=p-q=2g+2<=2M/r. Also a=3q-h=2M-3ell+5>=M eventually and a>=2delta. The exact aligned mixer is present, not replaced by a nearby multiple.

Because q=Theta(M) and K=Theta(M/g), the exact cost satisfies W_q/N=(R-1)/2-O(R^2/g), which tends to infinity. The indicator-change bound gives

\[
 (8/a)H_*/N=O(R^2/g+R/M)\longrightarrow0.
\]

Therefore every pair of fixed constants C,c>=0 fails the proposed inequality

\[
 W_q\le CN+c(8/a)[I_8(x)-I_8(Q_qx)]
\]

on this two-retained-gap class, even with a high-fit dyadic scale, a central q, and the exact mixer h=M-5.

This does not prove compatibility with the whole earlier word. Additional retained gaps may exclude the common-color divisor. The parameters p and q are not asserted to be the particular adjacent choices of a prescribed quasiuniform schedule. The static estimate using I_8(x) rather than its net drop is untouched. The result isolates the need for full-prefix history or a richer state when attempting this cost-drop interface.
