# Independent audit of the growing two-parity joint deficit

2026-10-10. Audit only; shared manuscript unchanged.

For \(D=4k\), sorted-input prefix \((2k+1,2k)\), and next gap \(2\),
the proposed lower on separate-versus-joint maxima is valid. The following
details make the threshold and constant conventions explicit.

Index the \(2k\) known two-token lists by \(j=0,\ldots,2k-1\):
\((j,j+2k)\). At any low-rank threshold \(t\), let
\(\eta_j\in\{0,1,2\}\) be its list occupancy. Own-list order means that
\(\eta_j=1\) selects the first token. The cross-list history gives
\(\eta_j=2\Rightarrow\eta_{j-1}\ge1\) for \(j\ge1\).

Write \(E=\sum_{j\ {\rm even}}\eta_j\), \(O=\sum_{j\ {\rm odd}}\eta_j\),
and let \(p_E,p_O\) count partial lists in each parity, with \(p=p_E+p_O\).
If \(f_E,f_O\) count full lists, then matching a full list to its preceding
nonempty list gives

\[
 f_E\le f_O+p_O+1,\qquad f_O\le f_E+p_E.
\]

Consequently
\[
             -p\le\delta:=E-O\le p+2.
\]

After sorting gap \(2\), the exact threshold Hamming is
\[
       H_t=|\delta-(t\bmod2)|.
\]
Since \(t\bmod2=p\bmod2\), this implies \(H_t\le p+2\): for even \(p\)
the displayed asymmetric bound applies directly; for odd \(p\), it gives
the sharper \(H_t\le p+1\). This parity correction is needed if \(\delta\)
means \(E-O\).

The exact reward maximum is \(R_{\max}=3k(k-1)\), attained by the
compatible descending-list score construction at target \(h=2\).
For an arbitrary compatible assignment put \(d=R_{\max}-R\).
Every pair of partial lists within the same parity has both lower tokens
before both upper tokens in rank order. Its cross-list inversion count is
therefore at most \(2\), whereas its unconstrained pair maximum is \(3\).
The pairwise list decomposition partitions the whole reward and has
nonnegative deficits. Hence, at every threshold,

\[
 d\ge\binom{p_E}{2}+\binom{p_O}{2}
 \ge\frac{(p-1)^2-1}{4}.
\]

Thus \(p\le1+\sqrt{4d+1}\), and footrule coarea yields

\[
 S:=F/2=\frac12\sum_{t=1}^{4k-1}H_t
 \le2k\left(3+\sqrt{4d+1}\right).
\]

For \(k\ge32\), if \(d<k^2/64\), then

\[
 \sqrt{4d+1}<\sqrt{k^2/16+1}\le3k/8-3,
\]

because the squared difference is
\((5k^2-144k+512)/64\ge0\), with positive right side before squaring.
Therefore \(S\le3k^2/4\).

The compatible rank word with parity labels \(O^kE^kO^kE^k\), taking all
first-layer tokens before all second-layer tokens and increasing physical
order within each block, has \(R=0\) and exact \(F=2k(k+1)\).
Thus \(S_{\max}\ge k(k+1)\).

For any \(\alpha\ge0\), the separate objective minus the joint value of
an arbitrary compatible assignment is
\[
 d+\alpha(S_{\max}-S).
\]
If \(d\ge k^2/64\), its first term pays; otherwise its second term pays
at least \(\alpha k^2/4\). Maximizing the joint value therefore still leaves

\[
 \max R+\alpha\max S-\max(R+\alpha S)
 \ge\min\{1/64,\alpha/4\}\,k^2.
\]

An independent inline audit checked 142,128 literal history ideals for
\(k\le6\), and 700 random topological extensions of the literal prefix
arcs for \(k=2,3,4,8,16,32,64\). It verified the partial-list inequalities,
parity-correct Hamming bound, reward deficits, terminal envelope, and exact
terminal witness. The symbolic argument above establishes the growing
claim; the finite diagnostics are corroboration.
