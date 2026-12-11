# Last gcd drop and the product of suffix target conductors

2026-10-10. Independent scratch note; shared manuscript unchanged.

This is an arithmetic parent-chain theorem, together with an actual
worst-input gcd-barrier implication. It constrains schedule depth and
target conductors. It does not convert a large conductor into a Green
lower bound or an old-queue lower bound.

## Definitions

Consider a strictly descending complete gap word

\[
 D>h_0>h_1>\cdots>h_{s-1}=1,\qquad h_0>1.
\]

Let \(d_j=\gcd(h_0,\ldots,h_j)\). A gcd-changing pass has
\(d_j<d_{j-1}\). Such a pass exists because \(h_0>1\) and the word ends
at gap \(1\). Let \(a=h_\ell\) be the last gcd-changing gap, and write the
remaining suffix as

\[
          a>p_1>\cdots>p_r=1.
\]

If \(a=1\), this suffix is empty and \(r=0\).
The checkpoint semigroup
\(S_*=\langle h_0,\ldots,h_\ell\rangle\) has gcd \(1\): otherwise final
gap \(1\) would cause another drop.

For \(1\le j\le r\), put

\[
 S_j=\langle S_*,p_1,\ldots,p_{j-1}\rangle,\qquad
 T_j=\{k\ge0:kp_j\in S_j\},\qquad c_j=c(T_j).
\]

Every \(c_j\) is finite because the prefix gcd is \(1\). Moreover \(c_j\ge2\):
strict decrease gives \(p_j<\min(S_j\setminus\{0\})\), so \(1\notin T_j\).

## Product theorem

In fact each consecutive pair satisfies the local bound

\[
 c_jp_j\ge p_{j-1},\qquad
 c_j\ge\left\lceil\frac{p_{j-1}}{p_j}\right\rceil,
 \quad p_0=a.
 \tag{P0}
\]

This follows immediately from \(c_jp_j\in S_j\) and
\(\min(S_j\setminus\{0\})=p_{j-1}\). Multiplying (P0) telescopes:
\(\prod_jc_j\ge a/p_r=a\). This is the shortest proof of the product
bound, and it additionally controls every adjacent descent.

The relation-producing ancestry interpretation is also valid:

There is a strictly earlier parent chain starting at terminal gap \(1\),
ending at a checkpoint generator \(g\ge a\), and satisfying

\[
       a\le g\le\prod_{j\in\mathcal P}c_j
                     \le\prod_{j=1}^r c_j.
       \tag{P1}
\]

For a suffix target \(p_j\), membership \(c_jp_j\in S_j\) supplies a
nonempty positive representation by earlier selected gaps. Choose any
summand \(q\). Then

\[
                p_j<q\le c_jp_j.
\]

If \(q\) is another suffix target, repeat; if it belongs to the checkpoint,
stop. Earlier indices strictly decrease, so this reaches the checkpoint.
Multiplying the inequalities along the chain proves the first two
inequalities in (P1). Each suffix index occurs at most once, and all
unused \(c_j\ge2\), proving the last inequality. For \(r=0,a=1\), (P1)
uses the empty product \(1\).

Consequently, when \(r>0\),

\[
 \sum_{j=1}^r\log c_j\ge\log a,\qquad
 \max_j c_j\ge a^{1/r}.
 \tag{P2}
\]

Uniform \(c_j\le C\) gives
\(r\ge\lceil\log_Ca\rceil\), recovering the repaired checkpoint theorem.
This argument uses selected parent generators, not virtual closure
endpoints as additional passes.

## Quantitative worst-cost / depth / conductor trichotomy

Let \(W_D(Q)\) be the worst total actual moves of the complete word over
all distinct-key input permutations. At any gcd-changing gap \(h\),
Theorem 81.1 gives

\[
 W_D(Q)\ge\frac{D^2}{16h}-\frac D8.
\]

This is valid at every gcd-changing pass: choose an input fixed by its
whole prefix using residue coloring for that prefix gcd. There is no
same-input addition of separate pass witnesses here.

Thus \(W_D(Q)\le MD\) implies

\[
                 a\ge\frac{D}{16M+2}.
                 \tag{P3}
\]

Combining (P1)--(P3), for \(r>0\),

\[
 \prod_{j=1}^r c_j\ge\frac{D}{16M+2},
 \qquad
 \max_jc_j\ge\left(\frac{D}{16M+2}\right)^{1/r}.
 \tag{P4}
\]

In particular, given \(C\ge2\) and an integer suffix budget \(L\ge0\),
if

\[
                       D>(16M+2)C^L,
\]

then at least one of the following holds:

1. \(W_D(Q)>MD\);
2. the stable-gcd suffix after the last drop has more than \(L\) passes;
3. some target in that suffix has conductor greater than \(C\).

The third alternative is arithmetic conductor growth. Neither Theorem 94
nor Theorem 99 currently makes that alternative alone an actual moves
lower. The relation-free character theorem requires absence of the
specified short relations. The no-carry Green theorem additionally
requires its quotient-color and lower-half density hypotheses. Large
conductor by itself satisfies neither condition automatically.

## Scope relative to rolling birth cuts

For a canonical semigroup-birth input, Section 145 gives the exact
decomposition

\[
                M_{\rm canonical}=\sum_j(\Gamma_j+X_j+Y_j).
\]

A small value of \(X\), \(Y\), or even this entire fixed-input sum cannot
replace the worst-input hypothesis in (P3). The residue-color witness
used for a particular gcd drop can be a different input.

For example, for \(D\ge3\) use the descending two-pass word \((D-1,1)\).
Its canonical initial ranks are \((1,2,\ldots,D-1,0)\). The first pass costs
one and leaves \((0,2,3,\ldots,D-1,1)\); final gap \(1\) costs \(D-2\).
Both stages have \(X_j=Y_j=0\), so the entire canonical cost is \(D-1\).
Nevertheless the final gcd drop is gap \(1\), where Theorem 81.1 gives
another prefix-fixed input with quadratic cost. Thus the canonical rolling
certificate and the worst-input gcd barrier are complementary interfaces.
Any implication from a cheap rolling orbit to cheap worst-input behavior
needs an additional theorem.

No arbitrary-schedule lower beyond the displayed conditional trichotomy
is claimed, and no asymptotic lower for Pratt \(X\) or \(Y\) follows.
