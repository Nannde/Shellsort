# The four-pass leading coefficient is robust to sublinear odd offsets

2026-10-10. Independent extension; no shared-main edits.

Let \(k\ge2,\ 0\le r\le k-1,\ D=4k\), and define
\[
             q=2k+2r+1,\qquad Q_{k,r}=(q,2k,2,1).
\]
Using the same six-region potential as the zero-offset theorem gives
\[
\boxed{
 \frac{7k^2-3k}{2}-rk+\frac{r(r+1)}2
 \le W_{4k}(Q_{k,r})
 \le\frac72k^2+3kr+5k-2r-2.
}
\tag{O1}
\]
Consequently for every integer offset sequence \(r=o(k)\), both actual
worst moves and standard key comparisons satisfy
\[
                  \frac7{32}D^2+o(D^2).
\]
This concerns the specified four-pass family, not optimality over
four-pass schedules. For offsets \(r=\Theta(k)\), (O1) need not give
matching leading coefficients.

## Shifted common-image upper

After prefix \((q,2k)\), every output is simultaneously sorted for these
gaps. At a threshold let \(a,b,c,d\) be first/second-layer even/odd counts,
as in the zero-offset proof. The literal gap-\(q\) arcs give
\[
 b\le a,\quad d\le c,\quad d\le a+r,\quad b\le c+r+1.
\]
Indeed an odd second-layer token indexed \(j\ge r\) requires even
first-layer token \(j-r\); at most \(r\) odd second tokens have no such
predecessor. An even second-layer token indexed \(j\ge r+1\) requires odd
first token \(j-r-1\), with at most \(r+1\) exceptions.

Set \(A=a+r,\ C=c+r+1\), leaving \(b,d\) unchanged. Then
\[
                         b,d\le\min(A,C),
\]
so the six-region derivative proof applies verbatim. The shifted
imbalance is again \(\delta'=\delta-1\), and its endpoints are
\[
 (r,0,r+1,0)\longrightarrow(k+r,k,k+r+1,k).
\]
The piecewise potential uses its parity-exchanged \(U_0\) branch at both
endpoints. Exact substitution gives
\[
\begin{aligned}
 U_{\rm start}&=\frac32k^2-\frac12r^2-r-\frac14,\\
 U_{\rm end}&=-3kr-2k-\frac12r^2-r-\frac14,\\
 U_{\rm start}-U_{\rm end}&=\frac32k^2+3kr+2k.
\end{aligned}
\]
The second-before-first profits \(b\,da+d\,dc\) are unchanged by constant
shifts. The discrete Hamming correction is the same \(k-1\). Therefore
\[
 S+C_{\rm cross}\le\frac32k^2+3kr+3k-1,
\qquad
 R+S\le\frac72k^2+3kr+k-1.
\]
The prefix costs at most
\((D-q)+(D-2k)=4k-2r-1\), since both passes have two-token chains.
This proves the upper in (O1).

## A common-image lower witness for every offset

Write \(E_a=2a,\ O_a=2a+1,\ E'_a=2k+2a,\ O'_a=2k+2a+1\).
Assign increasing ranks in the token word:

1. \(O_{k-1},\ldots,O_0\);
2. for \(a=k-1,\ldots,0\), append \(E_a\), and append \(O'_{a+r}\)
   immediately afterwards if \(a+r<k\);
3. \(O'_{r-1},\ldots,O'_0\);
4. \(E'_{k-1},\ldots,E'_0\).

Every own-list order holds. The gap-\(q\) even-first arc
\(E_a<O'_{a+r}\) holds by immediate placement, while every odd-first arc
holds because all odd first tokens precede all even seconds. Thus both
prefix passes are no-ops.

In either parity, first-layer tokens descend in physical list index, then
second-layer tokens descend as well. Every pair of lists contributes two
inversions, so \(R=2k(k-1)\).

The parity rank word after sorting parity chains is
\[
                    O^kE^r(EO)^{k-r}O^rE^k.
\]
Its even-token odd-predecessor counts are \(k\) for the first \(r\)
even tokens, \(k+i-r\) for \(r\le i<k\), and \(2k\) for \(k\le i<2k\).
All exceed or equal the physical index \(i\). Hence
\[
 S=\sum_{i=0}^{2k-1}(x_i-i)
   =\frac{3k^2+k}{2}-rk+\frac{r(r+1)}2.
\]
Combining with \(R\) proves the lower in (O1).

For standard comparisons the summed overhead is
\((D-q)+(D-2k)+(D-2)+(D-1)=12k-2r-4\).
Adding it to the moves upper preserves the stated leading limit when
\(r=o(k)\).

## Independent checks

An independent inline audit verified 819 explicit witnesses for
\(2\le k\le40\) and every \(0\le r\le k-1\), checking every actual
gap-\(q\)/gap-\(2k\) arc, exact reward and terminal formulas, and the
potential endpoint difference. It also generated one random topological
extension of the literal physical prefix arcs for every parameter pair,
and checked 88,556 shifted unit edges with exact rational arithmetic.
All passed. These checks diagnose indexing and branch selection; the
size-independent proof above establishes the result.
