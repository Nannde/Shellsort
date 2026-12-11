# Independent audit: monotone same-band span potentials

2026-10-10. Independent audit of the cycle_dual lemma; no shared-main edit.

Fix contiguous rank bands. For a nonnegative nondecreasing function
\(f:\{1,\ldots,D-1\}\to\mathbb R_{\ge0}\), define

\[
 \Phi_f(x)=
 \sum_{\substack{i<j,\ x_i>x_j\\b(x_i)=b(x_j)}}f(j-i).
\]

## Exact same-band decrease

Swap inverted ranks \(a>b\) at positions \(i<j\), with both ranks in band
\(K\), and put \(g=j-i\). Only pairs involving one swapped endpoint and a
third rank in \(K\) can change. The swapped pair itself loses \(f(g)\).

For a third same-band rank \(c\):

* If \(k<i\) or \(k>j\) and \(b<c<a\), its sole affected inversion transfers
  from the longer endpoint distance to the shorter one. Its decrease is
  \(f(\mathrm{long})-f(\mathrm{short})\ge0\).
* For an outside rank \(c<b\) or \(c>a\), either both endpoint pairs are
  inversions before and after, with their weights merely exchanged, or
  neither pair is an inversion. The net change is zero.
* If \(i<k<j\) and \(b<c<a\), both endpoint inversions disappear, producing
  decrease \(f(k-i)+f(j-k)\).
* An interior extreme rank \(c<b\) or \(c>a\) has exactly the same single
  inversion and physical span before and after. Its change is zero.

Thus the exact decrease is

\[
\begin{aligned}
\Phi_f(x)-\Phi_f(x')
={}&f(g)
+ \sum_{\substack{i<k<j\\b<x_k<a\\x_k\in K}}
       [f(k-i)+f(j-k)]\\
&+\sum_{\substack{k<i\\b<x_k<a\\x_k\in K}}
       [f(j-k)-f(i-k)]\\
&+\sum_{\substack{k>j\\b<x_k<a\\x_k\in K}}
       [f(k-i)-f(k-j)]
\ \ge f(g).
\end{aligned}
\tag{A1}
\]

This part actually holds for any fixed rank partition; contiguity is not
needed because ranks in other bands are simply absent from (A1).
For contiguous bands and \(f(s)=s\), the sum is \(g(a-b)\), consistent
with the exact linear-span identity.

## Threshold inventory and cross-band increases

Choose \(f(s)=\mathbf1_{\{s\ge H\}}\), and call this inventory \(Q_H\).
Now swap inverted \(a>b\) from distinct contiguous bands at \(i<j\).
The band of \(a\) lies entirely above the band of \(b\).

For rank \(a\), which moves right by \(g\), all positive contributions to
\(\Delta Q_H\) have a same-band partner \(c>a\) at a position

\[
                    i-H<k\le j-H,\qquad k\ne i.
                    \tag{A2}
\]

These are outside-left inversions that cross the span threshold and
inside-interval inversions that are newly created. Same-band \(c<a\)
can only keep, shorten, or lose its inversion, so contributes
nonpositively.

For rank \(b\), which moves left, all positive contributions have a
same-band partner \(c<b\) at a position

\[
                    i+H\le k<j+H,\qquad k\ne j.
                    \tag{A3}
\]

Same-band \(c>b\) contributes nonpositively. Each interval (A2), (A3)
has \(g\) integer positions. When \(g\ge H\), it includes the excluded
old endpoint. Therefore

\[
 (\Delta Q_H)_+\le
 \begin{cases}
 2(g-1),&g\ge H,\\
 2g,&g<H.
 \end{cases}
 \tag{A4}
\]

In particular the proposed \(2g\) bound is valid and safely includes
transport of existing inversions, as well as new inversion births.

## Prefix payment and its unresolved factor

For a prefix whose gaps all satisfy \(g\ge H\), every same-band swap
decreases \(Q_H\) by at least one. If its initial bands are internally
physical-increasing, then \(Q_H(x_{\rm initial})=0\). Telescoping gives

\[
\begin{aligned}
 Y_{\rm prefix}
 &\le\sum_{\rm same\ band}(-\Delta Q_H)\\
 &=\sum_{\rm cross\ band}\Delta Q_H-Q_H(x_{\rm final})\\
 &\le\sum_{\rm cross\ band}(\Delta Q_H)_+
 \le2\sum_{\rm cross\ band}(g-1).
\end{aligned}
\tag{A5}
\]

For an arbitrary initial state add \(Q_H(x_{\rm initial})\).
For the canonical birth orbit the cross-band swaps are exactly those
counted by \(\Gamma+X\), while same-band swaps are \(Y\).

The lemma is valid, but the last expression retains a physical-gap factor.
It cannot be replaced by a constant times the number of cross-band swaps
without an additional transport or schedule restriction.
