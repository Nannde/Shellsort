# Rectangle extraction from a full two-base product grid

The order-free Ferrers augmentation gives a stronger consequence for the
complete product-grid word

\[
G_N(A,B)=\{A^aB^b<N:a,b\ge0\},
\qquad \gcd(A,B)=1.
\]

Choose any positive integers (m,K) with

\[
10A^mB^K\le N.                                      \tag{PG1}
\]

The origin rectangle

\[
F_{m,K}=\{A^aB^b:0\le a<m, 0\le b<K\}
\]

is contained in (G_N(A,B)).  Every grid gap outside this rectangle has
either (a\ge m) or (b\ge K), and therefore is a multiple of

\[
R=A^m\quad\text{or}\quad P=B^K.
\]

Thus the complete product-grid support is exactly a Ferrers rectangle plus
period-semigroup extras of the type covered by
`scratch-root-oct28-ferrers-order-free-augmentation.md`.  The same finite
frontier source pays all (mK) rectangle cells; every outside grid request is
inert on that source, even when placed before the rectangle.  The
divisibility compiler therefore extends the lower to arbitrary request order
and repetitions; repetitions only add scan and comparison cost.

Consequently one ordinary input satisfies

\[
 W_N^*(G_N(A,B))
 \ge
 \frac{N}{2A^m}mK\,A^{m-1}\ell(A,B) = \frac{N mK\ell(A,B)}{2A}
 \ge
 \frac{N\,mK\,(B-1)\lfloor A^2/4\rfloor}{4A}.       \tag{PG2}
\]

Since \(\ell(A,B)\ge(B-1)\lfloor A^2/4\rfloor/2\), this is

\[
 W_N^*(G_N(A,B))
 =\Omega(N\,A B\,mK)                                \tag{PG3}
\]

for (A,B\ge2), up to an absolute factor when the bases are fixed or grow
subpolynomially.

Take, for example,

\[
m=\left\lfloor\frac{\log(N/10)}{2\log A}\right\rfloor,qquad
K=\left\lfloor\frac{\log(N/10)}{2\log B}\right\rfloor.
\]

Then

\[
 W_N^*(G_N(A,B))
 =\Omega\!\left(
 N\,A B\,
 \frac{(\log N)^2}{\log A\,\log B}\right).          \tag{PG4}
\]

In particular, for balanced growing bases
\(A,B=\Theta(\sqrt{\log N/\log\log N})\), the full grid has the actual
single-input lower

\[
 W_N^*(G_N(A,B))
 =\Omega\!\left(
 N\frac{(\log N)^3}{(\log\log N)^3}\right),       \tag{PG5}
\]

which is above the scan-scale target
\(N(\log N/\log\log N)^2\).  The same argument covers the smaller product
choice (AB=\Theta(\log N/\log\log N)): its full grid is also excluded at
that target by (PG4).  The earlier full-grid frontier note already used this smaller-rectangle device. The issue it avoids is
the full-grid period (A^{\max a}B^{\max b}), which is too large; the
rectangle extraction avoids that period by using a smaller origin rectangle
whose outside requests are automatically period multiples.

The lower is an order bound, not a sharp leading-coefficient optimization.
Submask completion is now covered by
`scratch-root-oct28-product-mask-completion.md`: missing alphabet gaps can
be inserted immediately before final 1 at no extra successful-move cost.
For (2,3) this deduction was already in AW10/MR section 5 on October 19.

This is a lower for the complete two-base product-grid support under
arbitrary order and repetitions.  It is not yet a theorem for arbitrary
non-grid supports: an extra gap outside a selected rectangle need not be a
multiple of (R) or (P), and can then alter the frontier source.


