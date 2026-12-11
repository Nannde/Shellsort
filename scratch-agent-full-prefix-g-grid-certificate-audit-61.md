# The full-prefix g-grid words fail the exact joint selection certificates

Agent 61 audit, 2026-10-11. This compares the selected words in section260 with the actual AL3 and weighted spectral inequalities used in sections219/227. It does not invalidate section260's actual-history cost/drop result, nor infer a cost bound for certified words. All registered sources, manuscript files, and frozen verifiers remain untouched.

## 1. Exact phase AL3 excludes every completed g-grid phase

The registered phase condition is imposed on the regular set G_U in [U/2,U), not on its union with mandatory anchors:

\[
\sum_{v\in G_U}\operatorname{dist}(v,u\mathbb Z)>u/4
\qquad\text{for EVERY integer }2\le u\le U/2. \tag{AL3}
\]

This is the original AL3 in scratch-agent-all-local-drift-obstruction-61.md and the C2/CS7 condition carried into section227. It includes odd moduli. The separate sufficient autonomous-block drift test may have an even-modulus restriction; that restriction does not change the stronger registered phase AL3.

In section260, g=2^m-5, M=2^n with m^2<=n<m^2+g and M=5 mod g. Every completed older regular phase chooses v=g(8z+3), hence v=0 mod g and v=1 mod8. For every older phase U=2^j M, j>=1, we have 2<=g<=M<=U/2. Substituting the admissible modulus u=g gives

\[
\sum_{v\in G_U}\operatorname{dist}(v,g\mathbb Z)=0<g/4.
\]

Thus EVERY such completed older regular phase fails AL3, independently of which allowed grid point is chosen in each central window. This alone excludes all these exact grid words from the joint certificate class. Later completion of the word cannot repair this already selected phase condition. The mandatory half/interior/negative/mixer anchors do not enter G_U and cannot repair its AL3 test.

It would be a different condition to sum drift over all regular and mandatory gaps. Some rational anchors can make that different test nonzero. No failure of that alternative condition is claimed here.

## 2. A weak character also violates every fitting older-prefix weighted window

The weighted certificate at dyadic base S uses ONLY regular lists in the old bands [2^kS,2^(k+1)S), k=0,...,b(S), with

\[
t(S)=2\sqrt{\ln\ln S},\quad \delta(S)=e^{-t(S)},\quad
b(S)=\lfloor t(S)/(4\ln2)\rfloor,
\]

\[
w_k=\frac{2^{-k}}{(k+1)^2Z_b},\quad
Z_b=\sum_{k=0}^b2^{-k}/(k+1)^2\ge1,
\quad E_k(u)=|G_k|^{-1}\sum_{v\in G_k}\sin^2(\pi uv/S).
\]

Its tested requirement is

\[
\lambda_w(S)=2\min_{1\le u<S}\sum_kw_kE_k(u)\ge2e^{-t(S)}. \tag{WS}
\]

It is imposed only above the fixed spectral cutoff and when the entire old window fits below P=2^floor(log2N): 2^(b(S)+1)S<=P. Neither condition may be silently dropped.

Consider such a window whose base is S=2^jM with j>=0 and whose bands lie entirely in the completed older prefix. Here N=qR<M R, R=m. Window fitting implies 2^(b+j+1)<R. In particular 5*2^j<g for m>=16, so

\[
a=S\bmod g=5\cdot2^j,\qquad u=(S-a)/g\in\{1,\ldots,S-1\}.
\]

For any regular gap v in band k, v is a multiple of g and

\[
uv/S=v/g-av/(gS).
\]

The first term is integral. By sin^2(pi z)<=pi^2z^2<10z^2 and v<2^(k+1)S,

\[
E_k(u)\le40a^2 4^k/g^2.
\]

Therefore, with no distributional or independence assumption on the chosen grid points,

\[
\sum_kw_kE_k(u)
<80a^2 2^b/g^2
<500R^2/g^2,
\qquad \lambda_w(S)<1000m^2/g^2. \tag{1}
\]

The last bound uses a=5*2^j and 2^(b+j+1)<R, so a^2 2^b<25R^2/4.

This is a comparison to the scale-dependent required threshold, not a guess of a uniform spectral gap. The parameter bound n<m^2+g and j<=ceil(log2m) gives n+j<2^(m+1) for m>=16. Hence

\[
t(S)=2\sqrt{\ln((n+j)\ln2)}\le2\sqrt{m+1}.
\]

For every m>=16,

\[
500m^2/(2^m-5)^2<e^{-2\sqrt{m+1}}\le e^{-t(S)}. \tag{2}
\]

One explicit proof of the first strict inequality uses g>=(255/256)2^m and thus 500m^2/g^2<505m^2/4^m. At m=16, 505*16^2*3^9<4^16, while exp(2sqrt17)<exp9<3^9. The ratio of successive 505m^2 exp(2sqrt(m+1))/4^m is less than (17/16)^2*(4/3)/4=289/768<1: the exponent increment is less than1/4, and exp(1/4)<4/3. This proves (2) uniformly.

Equations(1)-(2) show that EVERY fitting older-prefix window that is actually tested fails WS. The conclusion is independent of the central-grid choices.

## 3. The weighted condition has a genuine near-top exception

There may be no tested full window with base at or above M. Let L=floor(log2(N/M)), so P/M=2^L. Such an older-prefix window exists precisely when

\[
b(M)+1\le L.
\]

Indeed b(S) is nondecreasing, so if the base-M window fails to fit, no larger-base window fits. If it fits, the base-M window is a completed older-prefix window. Above-cutoff eligibility must still be checked separately.

The section260 bound n<m^2+g does not force fitting. If n is of order2^m, then b(M) is of order sqrt(m), whereas L is at most log2m. Weighted conditions above M can therefore be vacuous. No spectral rejection is claimed for a window that is not part of the finite certificate. AL3 still rejects the grid phase in this case.

For the frozen finite parameter rows (m,n)=(16,7774) and (24,15124), the raw weighted window formulas have b(M)=2 and L=3,4 respectively, so completed older-prefix windows do fit. These finite scales are not asserted above the unspecified fixed spectral cutoff; the audit reports the raw inequality violation, conditional on that test being imposed there.

Lower-base windows can include non-grid gaps selected after the target q. The argument above does not exclude their spectral certificates. This does not help the exact joint word: its older AL3 failures are already permanent.

## 4. Why this does not contradict the coherent certified family of section242

Section227 samples regular gaps1 mod d_H, with a slowly growing dyadic d_H dividing the spectral base and d_H<=exp(t/8). At dividing moduli the phase drift is1 per regular gap, not0, so AL3 can hold. Its low-order characters have sine energy at least4/d_H^2, which exceeds the required exp(-t) threshold at that allowed growth rate.

The present g-grid is instead0 mod the odd modulus g, giving an exact AL3 failure. Its weak dyadic character u=floor(S/g) has energy O(m^2/g^2), exponentially smaller in m than the required exp(-O(sqrt(m))) threshold whenever the older weighted window fits. The hypotheses of the constrained-coset probability lemma also do not cover this odd zero-coset grid.

Thus coherence itself is not the exclusion criterion. The exact zero drift at an admissible AL3 modulus, and the quantitative character inequality at tested windows, are the exclusions. Section242's certified coherent words remain within their previously proved class; section260's particular selected words lie outside that joint class.

This audit does not prove the unconstrained lexicographically first word has an upper bound, exclude new sources against certified selections, or invalidate the actual full-prefix counterfamily in its stated uncertified class. A policy satisfying AL3 must change at least some old regular grid choices, with total phase drift greater than g/4; the old proof of all those regular passes being inert would then require new work.
