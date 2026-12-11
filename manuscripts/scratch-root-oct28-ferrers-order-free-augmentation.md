# Order-free Ferrers lower for a grid-augmented support

The frontier construction in `scratch-root-oct28-ferrers-frontier.md` can be
combined with the pointwise divisibility normal form in
`scratch-route-word-selection-divisibility.md` without changing the input.
This gives a slightly wider, fully order-independent lower-bound class.

Fix coprime (A,B\ge2), a Ferrers shape

\[
F=\{A^aB^b:0\le a<h_b\},\qquad h_0\ge h_1\ge\cdots,
\]

and m=max_b h_b, with periods (R=A^{\max h_b}), (P=B^{|\{b:h_b>0\}|}).  Consider any legal
word whose distinct support is

\[
F\ \cup\ E,
\qquad E\subseteq \langle R,P\rangle\cap[1,N),
\]

with every gap below (N), and which contains gap (1).  Repetitions can be
deleted pointwise.  By the divisibility compiler, the remaining word may be
assumed to be any linear extension of the proper-divisibility order: a
multiple precedes its divisor.  In particular, the cells of (F) may occur
in an arbitrary maximal-cell order, not only in decreasing numerical order.

Take the one finite ranked source from the Ferrers frontier theorem.  Every
gap in (E) is a positive additive combination of already held (R)- and
P-orders, so it is inert on that same history and contributes no successful
moves.  The frontier
identity therefore survives the arbitrary interleaving with (E), and the
same original pays every Ferrers cell:

\[
 W_N\ge
 \frac{N}{2R}\,|F|\,A^{m-1}\ell(A,B) = \frac{N|F|\ell(A,B)}{2A}
 \ge
 \frac{N|F|(B-1)\lfloor A^2/4\rfloor}{4A},
 \qquad 10RP\le N.                              \tag{FA1}
\]

The upper endpoint trims and the finite rank standardization are exactly the
ones in FR2; no fresh extremum is selected for different passes.  Thus this
is a single-input lower for arbitrary order, repetitions, and the whole
grid-augmented support class.  It still does not cover an arbitrary support:
an extra gap outside the period semigroup can be active and can alter the
frontier state, which is precisely the remaining non-Ferrers obstruction.

