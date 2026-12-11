# Uniform-input average (O(Nlog N)) for an input-independent fixed-word family

This note isolates the secondary direction from the unrestricted worst-case
problem.  It gives an all-(N) existence result for standard complete
insertion Shellsort when nonmonotone, input-independent words are legal.
The word is sampled before the input is seen; a second averaging step then
selects one deterministic word whose **uniform-input** expectation is
(O(Nlog N)).  This is not a worst-case bound for that selected word.

## Construction

Fix (H=2^{14}), (alpha=8191/8192), and
(h_0=lfloor(N-1)/2floor).  While (h_jge H), set

\[
 h_{j+1}=\lceil\alpha h_j\rceil,
 \qquad G_{h_j}=\{g\in[h_j,2h_j):g\text{ odd}\},
\]

and draw (g_j) independently and uniformly from (G_{h_j}).  Append the
final gap (1).  Every draw is made from a finite set before the input is
seen, and (2h_0le N-1), so all gaps are legal.  The final gap-one pass
sorts every input, regardless of the earlier word.

The contraction estimate proved in
`claude-independent-avg-nlogn-proof.md` is the only analytic input:

\[
 \mathbb E_{g\in G_h}Q(S_gx)
 \le (1-c)Q(x)+2^{40}Nh^2,
 \qquad c=1/1572. \tag{A}
\]

Here (Q(x)=\sum_i(x_i-i)^2), (S_g) is complete (g)-insertion, and
the expectation is over the one current odd gap.  The estimate is uniform in
the current permutation, so it remains valid after conditioning on the
entire preceding random word.

Set (A=2^{64}).  Since (h_{j+1}\ge\alpha h_j), the constants satisfy

\[
 (1-c)+2^{40}/A\le\alpha^2.
\]

The initial bound (Q(x)\le N(N-1)^2\le ANh_0^2), together with (A),
therefore gives by induction

\[
 \mathbb E Q(x_j)\le ANh_j^2                  \tag{B}
\]

for every random-prefix state (x_j), where the expectation is over the
gaps selected so far.

## Moves, comparisons, and scans

For a complete (g)-pass, the insertion moves equal the within-chain
inversion count.  The displacement/footrule inequality gives

\[
 W_g(x)\le {2\sqrt{NQ(x)}\over g}.
\]

Using (g\ge h_j), Jensen, and (B),

\[
 \mathbb E W_{g_j}(x_j)
 \le {2\over h_j}\sqrt{N\,\mathbb E Q(x_j)}
 \le 2\sqrt A,N=2^{33}N.                 \tag{C}
\]

The standard insertion implementation has

\[
 W_g\le C_g\le W_g+(N-g),
\]

and its deterministic scan bill is (B_g=N-g\).  Hence every sampled
nonfinal pass has

\[
 \mathbb E(W_g+C_g+B_g)
 \le 2^{34}N+2N.                            \tag{D}
\]

The recurrence loses at least a fixed fraction (1/2^{14}) of (h_j) while
(h_j\ge H) (use
(\lfloor h_j/8192\rfloor\ge h_j/16384) for (h_j\ge2^{14})).  Thus the
number of sampled passes is at most (2^{14}O(\log N)).  On crossing below
(H), (B) with the previous index gives (Q\le O(ANH^2)); the final gap-one
pass consequently costs (O(N)) with an absolute, very large constant:

\[
 \mathbb E W_1\le2\sqrt{N\,O(ANH^2)}=O(N).
\]

Summing (D) proves the pointwise random-word bound

\[
 \boxed{\sup_{x\in S_N}\mathbb E_{W\sim R_N}
       \operatorname{TOTAL}(W,x)=O(N\log N).}       \tag{E}
\]

The distinction between the two quantifiers is essential.  (E) does not say
that one word has (O(N\log N)) cost on every input.

## One deterministic word with uniform-input expectation

The support of (R_N) is finite.  Averaging (E) over the uniform random
permutation (X), and exchanging the two finite sums, gives

\[
 \mathbb E_{W\sim R_N}\mathbb E_{X\sim U(S_N)}
       \operatorname{TOTAL}(W,X)=O(N\log N).
\]

Therefore at least one word (Q_N) in the support satisfies

\[
 \boxed{\mathbb E_{X\sim U(S_N)}
       \operatorname{TOTAL}(Q_N,X)=O(N\log N).}      \tag{F}
\]

This is an existence statement; choosing the lexicographically first such
word is a valid deterministic definition depending only on (N), although
it is not intended as an efficient synthesis procedure.

The same family has a matching average lower bound from scans.  For every
word in the support, all stages with (h_j\le N/4) have
(g_j<N/2), hence (B_{g_j}=N-g_j\ge N/2).  Since the multiplicative
decrement is (1-Theta(1)) with an absolute reciprocal scale (2^{14}),
there are (Theta(\log N)) such stages for all sufficiently large (N).
Thus, pointwise in (X),

\[
 \operatorname{TOTAL}(Q_N,X)\ge \sum_{j:h_j\le N/4}B_{g_j}
 =\Omega(N\log N).                              \tag{G}
\]

Combining (F) and (G), the selected fixed word has

\[
 \mathbb E_X\operatorname{TOTAL}(Q_N,X)=\Theta(N\log N).
\]

This result concerns uniformly random **inputs** and a deterministic word.
It is separate from the random-word pointwise guarantee (E), and neither
statement supplies a worst-case (O(N\log N)) word.  The main unrestricted
worst-case problem remains between the universal

\[
 \Omega\!\left(N(\log N/\log\log N)^2\right)
\quad\text{comparison lower bound}
\]

and the explicit Pratt (O(N\log^2N)) upper bound; successful moves for
unrestricted pass counts remain a separate unresolved quantity.

The support geometry and the Ω(N\log N) scan tail were independently checked by
`verify_root_oct28_average_fixed_word.py`; the contraction estimate (A) is
checked separately by `verify_claude_independent_avg_nlogn.py`.


